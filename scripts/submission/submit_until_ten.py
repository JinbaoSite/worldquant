"""Submit existing passing backtests in Sharpe order until ten new ACTIVE IDs."""
from worldquant.report_paths import write_report
import argparse
import copy
import fcntl
import json
from collections import Counter
from pathlib import Path

from worldquant.brain_client import BrainClient
from scripts.catalog.organize_alphas import card_path, field, main as organize
from scripts.research.research_campaign import credentials, report
from scripts.research.research_round import eligible
from scripts.submission.submit_ranked_existing import now, save

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'private/ranked_until10_20261117.json'
REPORT = ROOT / 'RANKED_UNTIL10_20261117.md'
EVENTS = ROOT / 'private/ranked_until10_20261117_events.jsonl'
TARGET = 10


def event(record):
    with EVENTS.open('a') as f:
        f.write(json.dumps({'time': now(), **record}, ensure_ascii=False) + '\n')


def discover():
    cards = {field(p.read_text(), 'Aplah ID'): p.stem
             for p in (ROOT / 'data/未提交').glob('*.md')}
    found = {}
    for path in (ROOT / 'private').glob('*.json'):
        try:
            data = json.loads(path.read_text())
        except (ValueError, OSError):
            continue
        if not isinstance(data, dict):
            continue
        for key, entry in data.items():
            if not isinstance(entry, dict):
                continue
            alpha = entry.get('alpha') or {}
            aid = alpha.get('id')
            if aid not in cards or alpha.get('status') != 'UNSUBMITTED' or not eligible(alpha):
                continue
            row = found.setdefault(aid, {
                'id': aid, 'slug': cards[aid], 'sharpe': alpha['is']['sharpe'],
                'fitness': alpha['is']['fitness'], 'entry': copy.deepcopy(entry), 'sources': []})
            row['sources'].append({'file': str(path.relative_to(ROOT)), 'key': key})
    rows = sorted(found.values(), key=lambda r: (-r['sharpe'], -r['fitness'], r['id']))
    for rank, row in enumerate(rows, 1):
        row['rank'] = rank
    return {'created_at': now(), 'target': TARGET, 'ranking': 'sharpe desc, fitness desc, id asc',
            'candidate_count': len(rows), 'selected': rows}


def successful(manifest):
    return {r['id'] for r in manifest['selected'] if r.get('result') == 'ACTIVE'
            and r.get('post_started')}


def refresh_existing(client, manifest):
    """Include completed backtests and platform records missed by local cards."""
    known = {r['id'] for r in manifest['selected']}
    cards = {field(p.read_text(), 'Aplah ID') for p in (ROOT / 'data').rglob('*.md')}
    account_path = ROOT / 'private/unsubmitted_account_20261117.json'
    imported_path = ROOT / 'private/account_discovered_20261117_state.json'
    imported = json.loads(imported_path.read_text()) if imported_path.exists() else {}
    if account_path.exists():
        for old in json.loads(account_path.read_text()).get('extra_eligible', []):
            if old['id'] in known or old['id'] in cards:
                continue
            alpha = client.get_alpha(old['id'])
            if alpha.get('status') != 'UNSUBMITTED' or not eligible(alpha):
                continue
            slug = 'account_existing_' + alpha['id']
            regular = alpha.get('regular') or {}
            expression = regular.get('code', '') if isinstance(regular, dict) else regular
            if not expression:
                raise RuntimeError('平台已有候选缺少表达式：' + alpha['id'])
            entry = {'candidate': {'slug': slug, 'name': alpha.get('name') or '平台已有 Alpha ' + alpha['id'],
                                  'category': 'Hybrid', 'expression': expression,
                                  'hypothesis': '来自账户已有回测；平台查询确认六项基础检查通过，未新建回测。'},
                     'settings': alpha['settings'], 'alpha': alpha, 'stage': 'backtest_passed',
                     'note': '账户已有回测通过，纳入本轮按 Sharpe 顺序提交'}
            imported[slug] = entry
            save(imported_path, imported)
            report(entry)
    added = [r for r in discover()['selected'] if r['id'] not in known]
    for row in added:
        row['rank'] = len(manifest['selected']) + 1
        row['pool_round'] = len(manifest.get('refreshes', [])) + 2
        manifest['selected'].append(row)
    manifest['candidate_count'] = len(manifest['selected'])
    manifest.setdefault('refreshes', []).append({'time': now(), 'added': len(added)})
    manifest.pop('verified_at', None)
    manifest.pop('stop_reason', None)
    checkpoint(manifest)
    print('ADDED_EXISTING', len(added), 'TOTAL', manifest['candidate_count'], flush=True)


def sync_row(row):
    entry = row['entry']
    for source in row['sources']:
        path = ROOT / source['file']
        state = json.loads(path.read_text())
        original = state[source['key']]
        assert original['alpha']['id'] == row['id']
        for key in ('alpha', 'stage', 'note', 'submission_started'):
            if key in entry:
                original[key] = entry[key]
        save(path, state)
    report(entry)


def outputs(manifest):
    counts = Counter(r.get('result', '未处理') for r in manifest['selected'])
    lines = [f'# 按 Sharpe 顺序提交，目标新增 {TARGET} 个 ACTIVE', '',
             f"确认成功：{len(successful(manifest))} / {TARGET}；候选总数：{manifest['candidate_count']}。", '',
             (f'已有回测候选耗尽后，用户已授权新增低相关研究及回测。每批实际回测完成后，按 Sharpe 降序、Fitness 降序、ID 升序提交通过检查的候选。累计新增 {TARGET} 个不同 ID 确认 ACTIVE 后停止；历史已有 ACTIVE 不计入，未确认请求只恢复查询。'
              if manifest.get('research_authorized_at') else
              f'本轮使用已通过回测的候选，跳过此前被平台拒绝或提交结果待确认的记录。按 Sharpe 降序提交，同分按 Fitness 降序、ID 升序排列。平台确认新增 {TARGET} 个 ACTIVE 后停止。'), '',
             f"候选快照：{manifest['created_at']}；最新记录：{now()}；最终核验：{manifest.get('verified_at', '尚未完成')}。", '',
             '结果统计：' + '；'.join(f'{k} {v}' for k, v in sorted(counts.items())) + '。', '',
             '| 顺序 | Alpha ID | Alpha | Sharpe | Fitness | 结果 |',
             '|---|---|---|---|---|---|']
    accepted = sorted([r for r in manifest['selected'] if r.get('result') == 'ACTIVE'],
                      key=lambda r: (-r['sharpe'], -r['fitness'], r['id']))
    if accepted:
        at = len(lines) - 2
        summary = ['已确认 ACTIVE：', '', '| Alpha ID | Sharpe | Fitness |', '|---|---|---|']
        summary += [f"| [{r['id']}]({card_path(ROOT, r['slug']).relative_to(ROOT).as_posix()}) | {r['sharpe']} | {r['fitness']} |" for r in accepted]
        summary += ['', '全部尝试记录：', '']
        lines[at:at] = summary
    if manifest.get('final_inventory'):
        inventory = manifest['final_inventory']
        lines.insert(5, f"最终账户清单核查：{inventory['account_unsubmitted_count']} 个 UNSUBMITTED；本地未提交合格卡片 {inventory['local_unsubmitted_count']} 个。另有历史待确认 ID {', '.join(inventory['historical_pending_ids'])}，均未重复 POST，未计入本轮成功；其提交查询接口返回 404，Alpha 仍为 UNSUBMITTED。")
        lines.insert(6, '')
    for row in manifest['selected']:
        if not row.get('result') and not row.get('post_started'):
            continue
        entry = row['entry']
        path = card_path(ROOT, row['slug']).relative_to(ROOT).as_posix()
        failed = [c for c in row.get('submission_checks', []) if c.get('result') in {'FAIL', 'ERROR'}]
        detail = '；'.join(f"{c['name']}={c.get('value', '—')}（阈值 {c.get('limit', '—')}）" for c in failed)
        result = row.get('result', '处理中') + (('：' + detail) if detail else '')
        lines.append(f"| {row['rank']} | {row['id']} | [{entry['candidate']['name']}]({path}) | {row['sharpe']} | {row['fitness']} | {result} |")
    if manifest.get('stop_reason'):
        lines += ['', '停止原因：' + manifest['stop_reason']]
    write_report(REPORT, '\n'.join(lines) + '\n')


def checkpoint(manifest, row=None):
    save(MANIFEST, manifest)
    if row is not None:
        sync_row(row)
    outputs(manifest)


def reconcile_all(manifest):
    """Restore authoritative submission results after concurrent backtest writers."""
    states = {}
    for row in manifest['selected']:
        if not row.get('terminal'):
            continue
        for source in row['sources']:
            path = ROOT / source['file']
            if path not in states:
                states[path] = json.loads(path.read_text())
            original = states[path][source['key']]
            assert original['alpha']['id'] == row['id']
            for key in ('alpha', 'stage', 'note', 'submission_started'):
                if key in row['entry']:
                    original[key] = row['entry'][key]
    for path, state in states.items():
        save(path, state)
    for row in manifest['selected']:
        if row.get('terminal'):
            report(row['entry'])
    manifest['reconciled_at'] = now()
    checkpoint(manifest)


def process(client, manifest, row):
    entry = row['entry']
    try:
        alpha = client.get_alpha(row['id'])
        entry['alpha'] = alpha
        if alpha.get('status') == 'ACTIVE':
            if not row.get('post_started'):
                row.update(result='此前已 ACTIVE，不计新增', terminal=True)
                entry.update(stage='active', note='本轮查询时已 ACTIVE，未发出本轮提交，不计新增成功')
                return
        elif row.get('post_started'):
            alpha = client.wait_submission(row['id'])
        else:
            if alpha.get('status') != 'UNSUBMITTED' or not eligible(alpha):
                row.update(result='最新检查未通过', terminal=True)
                entry.update(stage='rejected_metrics', note='顺序提交前最新检查未通过，未发出提交')
                return
            if (alpha['is']['sharpe'], alpha['is']['fitness']) != (row['sharpe'], row['fitness']):
                raise RuntimeError('平台指标变化，需重新排序')
            row['post_started'] = now()
            row['result'] = '待确认'
            entry.update(stage='submitting', submission_started=True, note='按 Sharpe 顺序正式提交已开始，结果待确认')
            checkpoint(manifest, row)
            client.submission_allowlist = frozenset([row['id']])
            print('SUBMIT', row['rank'], row['id'], row['sharpe'], flush=True)
            alpha = client.submit(row['id'])
        assert alpha['status'] == 'ACTIVE'
        entry.update(alpha=alpha, stage='active', note='按 Sharpe 顺序正式提交成功，已确认 ACTIVE')
        row.update(result='ACTIVE', terminal=True)
    except Exception as exc:
        detail = str(exc)
        row['error'] = detail
        checks = []
        if detail.startswith('提交被平台拒绝：'):
            try:
                body = json.loads(detail.split('：', 1)[1])
                row['submission_response'] = body
                checks = (body.get('is') or {}).get('checks', []) + (body.get('checks') or [])
            except ValueError:
                pass
        row['submission_checks'] = checks
        rejected = any(c.get('result') in {'FAIL', 'ERROR'} for c in checks) or detail.startswith(('提交未通过：', '已有失败检查'))
        if rejected:
            row.update(result='平台拒绝', terminal=True)
            entry.update(stage='submission_failed', note=detail)
        else:
            row.update(result='待确认' if row.get('post_started') else '查询异常', terminal=False)
            entry.update(stage='submission_pending' if row.get('post_started') else entry.get('stage'),
                         note='顺序提交结果待确认：' + detail)
        if row.get('post_started'):
            try:
                entry['alpha'] = client.get_alpha(row['id'])
                if entry['alpha'].get('status') == 'ACTIVE':
                    row.update(result='ACTIVE', terminal=True)
                    entry.update(stage='active', note='按 Sharpe 顺序提交复查确认 ACTIVE')
            except Exception:
                pass
    finally:
        row['updated_at'] = now()
        checkpoint(manifest, row)
        print('RESULT', row['rank'], row['id'], row.get('result'),
              'ACTIVE', len(successful(manifest)), '/', TARGET,
              [c for c in row.get('submission_checks', []) if c.get('result') == 'FAIL'], flush=True)


def run(client, manifest):
    manifest.pop('stop_reason', None)
    for row in manifest['selected']:
        if len(successful(manifest)) >= TARGET:
            break
        if row.get('terminal'):
            continue
        process(client, manifest, row)
        if not row.get('terminal'):
            manifest['stop_reason'] = '存在待确认或查询异常；先解决此项，再继续下一候选'
            checkpoint(manifest)
            return
    # Independently verify successes; do not count historical ACTIVE IDs.
    for row in manifest['selected']:
        if row.get('result') != 'ACTIVE':
            continue
        alpha = client.get_alpha(row['id'])
        row['entry']['alpha'] = alpha
        row['final_status'] = alpha['status']
        row['verified_at'] = now()
        if alpha['status'] != 'ACTIVE':
            raise RuntimeError(f"最终核验未确认 ACTIVE：{row['id']}")
        sync_row(row)
    manifest['verified_at'] = now()
    manifest['stop_reason'] = (f'已确认新增 {TARGET} 个不同 Alpha ID 均为 ACTIVE'
                              if len(successful(manifest)) == TARGET else f'本轮已有合格候选已全部处理，未能达到 {TARGET} 个 ACTIVE')
    reconcile_all(manifest)
    checkpoint(manifest)
    organize()
    print('FINAL', dict(Counter(r.get('result', '未处理') for r in manifest['selected'])), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--refresh-existing', action='store_true')
    args = parser.parse_args()
    with (ROOT / 'private/ranked_until10_20261117.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else discover()
        checkpoint(manifest)
        print('CANDIDATES', len(manifest['selected']), 'TARGET', TARGET, flush=True)
        if args.prepare_only:
            return
        client = BrainClient(*credentials(), timeout=120, event=event)
        client.login()
        if args.refresh_existing and len(successful(manifest)) < TARGET:
            if any(not r.get('terminal') for r in manifest['selected']):
                raise RuntimeError('现有队列仍未处理完，暂不追加新清单')
            refresh_existing(client, manifest)
        run(client, manifest)


if __name__ == '__main__':
    main()
