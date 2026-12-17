"""Backtest batches, verify fresh candidate PnL, and fill the remaining ACTIVE slots."""
from worldquant.report_paths import write_report
import argparse
import concurrent.futures
import copy
import fcntl
import json
from collections import Counter
from pathlib import Path

import scripts.research.research_campaign as rc
import scripts.submission.submit_until_ten as ranked
from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.mining.construct_low_correlation import inventory
from worldquant.correlation_filter import fetch_json, pearson
from scripts.catalog.organize_alphas import card_path, main as organize
from scripts.research.research_round import eligible

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / 'private/completion_research_20261117_state.json'
REPORT = ROOT / 'RESEARCH_COMPLETION_20261117.md'
rc.STATE = STATE


def active_set(client):
    values, offset = {}, 0
    while True:
        page = fetch_json(client, f'/users/self/alphas?status=ACTIVE&limit=100&offset={offset}')
        for alpha in page['results']:
            assert alpha['status'] == 'ACTIVE'
            values[alpha['id']] = alpha
        offset += len(page['results'])
        if offset >= page['count']:
            assert len(values) == page['count']
            return values
        if not page['results']:
            raise RuntimeError('ACTIVE 分页不完整')


def changes(client, aid):
    path = ROOT / 'private/pnl' / f'{aid}.json'
    if not path.exists():
        payload = fetch_json(client, f'/alphas/{aid}/recordsets/pnl')
        dated_changes(payload)
        ranked.save(path, payload)
    return dated_changes(json.loads(path.read_text()))


def outputs(state, manifest):
    rc.save(state)
    rows = ['# 补足 10 个成功 Alpha 的新增研究', '',
            f'累计确认 ACTIVE：{len(ranked.successful(manifest))} / 10；其中已有成功 5 个。', '',
            '每批完成实际回测后按 Sharpe 降序递补。新候选先与当时全部 ACTIVE 比较日 PnL；最大绝对相关系数须 ≤ 0.7，再进行平台提交检查。样本内研究未作样本外验证。', '',
            '| Alpha | ID | Sharpe | Fitness | 最大绝对相关系数 | 状态 |',
            '|---|---|---|---|---|---|']
    for entry in state.values():
        alpha, c = entry.get('alpha') or {}, entry['candidate']
        metrics = alpha.get('is') or {}
        path = card_path(ROOT, c['slug']).relative_to(ROOT).as_posix()
        rows.append(f"| [{c['name']}]({path}) | {alpha.get('id', '—')} | {metrics.get('sharpe', '—')} | {metrics.get('fitness', '—')} | {(entry.get('correlation') or {}).get('max_abs_correlation', '—')} | {entry['stage']} |")
    write_report(REPORT, '\n'.join(rows) + '\n')
    ranked.checkpoint(manifest)


def check_correlation(client, entry):
    aid = entry['alpha']['id']
    # A new candidate is always fetched directly, even if a prior cache exists.
    payload = fetch_json(client, f'/alphas/{aid}/recordsets/pnl')
    ranked.save(ROOT / 'private/pnl' / f'{aid}.json', payload)
    candidate = dated_changes(payload)
    while True:
        active = active_set(client)
        comparisons = [{'id': old, **pearson(candidate, changes(client, old))}
                       for old in sorted(active)]
        if set(active_set(client)) == set(active):
            break
    worst = max(comparisons, key=lambda c: abs(c['correlation']))
    conflicts = [c for c in comparisons if abs(c['correlation']) > .7]
    decision = {'result': 'FAIL' if conflicts else 'PASS', 'threshold': .7,
                'comparison': 'absolute Pearson of aligned daily PnL changes',
                'checked_at': ranked.now(), 'active_ids': sorted(active), 'active_count': len(active),
                'minimum_intervals': 100, 'max_abs_correlation': abs(worst['correlation']),
                'worst': worst, 'comparisons': comparisons, 'conflicts': conflicts}
    entry['correlation'] = decision
    path = ROOT / 'private/correlation_filter.json'
    decisions = json.loads(path.read_text()) if path.exists() else {}
    decisions[aid] = decision
    ranked.save(path, decisions)
    print('CORRELATION', aid, decision['result'], round(abs(worst['correlation']), 4),
          'ACTIVE_COMPARED', len(active), flush=True)
    return not conflicts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('candidates')
    args = parser.parse_args()
    with (ROOT / 'private/ranked_until10_20261117.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = json.loads(ranked.MANIFEST.read_text())
        manifest.setdefault('research_authorized_at', ranked.now())
        manifest.pop('stop_reason', None)
        manifest.pop('final_inventory', None)
        state = json.loads(STATE.read_text()) if STATE.exists() else {}
        creds = rc.credentials()
        client = BrainClient(*creds, timeout=120, event=ranked.event)
        client.login()
        # Independently refresh baseline successes before reserving further slots.
        for row in manifest['selected']:
            if row.get('result') == 'ACTIVE':
                alpha = client.get_alpha(row['id'])
                assert alpha['status'] == 'ACTIVE'
                row['entry']['alpha'] = alpha
        existing, _ = inventory()
        known_ids = set(existing) | {r['id'] for r in manifest['selected']}
        batch = []
        for c in json.loads(Path(args.candidates).read_text()):
            slug = c['slug']
            if slug not in state:
                state[slug] = {'candidate': c, 'settings': {**DEFAULT_SETTINGS,
                    'decay': 0, 'truncation': .01, **c.get('settings', {})}, 'stage': 'queued'}
            batch.append(state[slug])
        outputs(state, manifest)
        work = [e for e in batch if e['stage'] in {'queued', 'simulating'}]
        if len(ranked.successful(manifest)) < 10 and work:
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                jobs = {pool.submit(rc.simulate, e, state, client, creds): e for e in work}
                for future in concurrent.futures.as_completed(jobs):
                    entry = future.result()
                    alpha = entry.get('alpha')
                    if alpha:
                        if alpha['id'] in known_ids or alpha.get('status') != 'UNSUBMITTED':
                            entry.update(stage='duplicate_existing', note='平台返回已有 Alpha，未重复提交，不计新增')
                        elif eligible(alpha):
                            entry.update(stage='backtest_passed', note='新增回测通过，等待本批结束后按实际 Sharpe 排序')
                        else:
                            entry.update(stage='rejected_metrics', note='新增回测指标未通过，未提交')
                        known_ids.add(alpha['id'])
                        rc.report(entry)
                    rc.save(state)
                    print('BACKTEST', entry['candidate']['slug'], entry['stage'],
                          (alpha or {}).get('id'), (alpha or {}).get('is', {}).get('sharpe'), flush=True)
            outputs(state, manifest)
        # Existing pending writes must be resolved before creating more submissions.
        pending = [r for r in manifest['selected'] if r.get('post_started') and not r.get('terminal')]
        for row in pending:
            ranked.process(client, manifest, row)
            state[row['slug']] = row['entry']
            if not row.get('terminal'):
                outputs(state, manifest)
                raise RuntimeError('提交结果仍待确认；未继续发送新提交')
        candidates = sorted([e for e in batch if e['stage'] == 'backtest_passed'],
                            key=lambda e: (-e['alpha']['is']['sharpe'],
                                           -e['alpha']['is']['fitness'], e['alpha']['id']))
        for entry in candidates:
            if len(ranked.successful(manifest)) >= 10:
                break
            alpha = client.get_alpha(entry['alpha']['id'])
            entry['alpha'] = alpha
            if not eligible(alpha) or alpha['status'] != 'UNSUBMITTED':
                entry.update(stage='rejected_metrics', note='提交前最新资格复查未通过')
                rc.report(entry)
                outputs(state, manifest)
                continue
            if not check_correlation(client, entry):
                entry.update(stage='rejected_correlation', note='新增候选实际日 PnL 与 ACTIVE 的绝对相关系数超过 0.7，未提交')
                rc.report(entry)
                outputs(state, manifest)
                continue
            row = {'rank': len(manifest['selected']) + 1, 'id': alpha['id'],
                   'slug': entry['candidate']['slug'], 'sharpe': alpha['is']['sharpe'],
                   'fitness': alpha['is']['fitness'], 'entry': entry,
                   'sources': [{'file': str(STATE.relative_to(ROOT)), 'key': entry['candidate']['slug']}],
                   'pool_round': 'new_research'}
            assert row['id'] not in {r['id'] for r in manifest['selected']}
            manifest['selected'].append(row)
            manifest['candidate_count'] = len(manifest['selected'])
            ranked.checkpoint(manifest)
            ranked.process(client, manifest, row)
            state[row['slug']] = row['entry']
            outputs(state, manifest)
            if not row.get('terminal'):
                raise RuntimeError('提交结果待确认，已停止新增提交')
        for row in manifest['selected']:
            if row.get('result') == 'ACTIVE':
                alpha = client.get_alpha(row['id'])
                assert alpha['status'] == 'ACTIVE'
                row.update(final_status='ACTIVE', verified_at=ranked.now())
                row['entry']['alpha'] = alpha
        manifest['verified_at'] = ranked.now()
        if len(ranked.successful(manifest)) == 10:
            manifest['stop_reason'] = '累计 10 个不同 Alpha ID 已独立查询确认 ACTIVE，已停止新增研究及提交'
        outputs(state, manifest)
        ranked.reconcile_all(manifest)
        organize()
        print('BATCH_DONE', dict(Counter(e['stage'] for e in batch)),
              'TOTAL_ACTIVE', len(ranked.successful(manifest)), '/', 10, flush=True)


if __name__ == '__main__':
    main()
