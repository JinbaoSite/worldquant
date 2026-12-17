"""Backtest candidates and verify fresh PnL correlations; never submit."""
from worldquant.report_paths import write_report
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import scripts.research.research_campaign as rc
from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from worldquant.correlation_filter import fetch_json, pearson
from scripts.catalog.organize_alphas import card_path, main as organize
from scripts.research.research_round import eligible

ROOT = Path(__file__).resolve().parents[2]
rc.STATE = ROOT / 'private/research_one_20261106_state.json'
REPORT = ROOT / 'ONE_BACKTEST_20261106.md'
THRESHOLD = .7
MINIMUM = 100


def active_ids(client):
    result, offset = set(), 0
    while True:
        page = fetch_json(client, f'/users/self/alphas?status=ACTIVE&limit=100&offset={offset}')
        rows = page['results']
        if any(a.get('status') != 'ACTIVE' for a in rows):
            raise RuntimeError('ACTIVE 列表包含其他状态，无法确认比较范围')
        result.update(a['id'] for a in rows)
        offset += len(rows)
        if offset >= page['count']:
            if len(result) != page['count']:
                raise RuntimeError('ACTIVE 列表包含重复 ID 或分页不完整')
            return result
        if not rows:
            raise RuntimeError('ACTIVE 列表分页不完整')


def fresh_changes(client, aid):
    payload = fetch_json(client, f'/alphas/{quote(aid, safe="")}/recordsets/pnl')
    return dated_changes(payload)


def persist(state, entry):
    rc.save(state)
    rc.report(entry)
    organize()
    alpha = entry.get('alpha') or {}
    m = alpha.get('is') or {}
    card = card_path(ROOT, entry['candidate']['slug'])
    c = entry.get('correlation') or {}
    write_report(REPORT, '\n'.join([
        '# 单个 Alpha 回测及 ACTIVE 相关性研究', '',
        f"状态：{entry['stage']}；Alpha ID：{alpha.get('id', '尚未生成')}。",
        f"Sharpe：{m.get('sharpe', '—')}；Fitness：{m.get('fitness', '—')}。",
        f"ACTIVE 比较数量：{c.get('active_count', '—')}；最大绝对相关系数：{c.get('max_abs_correlation', '—')}。",
        f"说明：{entry.get('note', '等待回测')}", '',
        f"[候选详情]({card.relative_to(ROOT).as_posix()})", '',
        '仅回测和查询，未发起正式提交。相关性为同期日 PnL Pearson 系数；平台正式提交检查未验证。',
    ]) + '\n')


def main():
    import sys
    candidates = json.loads(Path(sys.argv[1]).read_text())
    state = json.loads(rc.STATE.read_text()) if rc.STATE.exists() else {}
    creds = rc.credentials()
    client = BrainClient(*creds, timeout=900)
    client.login()
    # Cached only during this process: all fetched directly from the API.
    active_changes = {}
    for candidate in candidates:
        slug = candidate['slug']
        if slug not in state:
            state[slug] = {'candidate': candidate, 'settings': {
                **DEFAULT_SETTINGS, 'decay': 4, 'truncation': .01,
                **candidate.get('settings', {})}, 'stage': 'queued'}
            persist(state, state[slug])
        entry = state[slug]
        if entry['stage'] == 'correlation_passed':
            print('ALREADY_FOUND', entry['alpha']['id'], flush=True)
            return
        if entry['stage'] in {'rejected_metrics', 'rejected_correlation', 'simulation_error'}:
            continue
        if not entry.get('alpha'):
            entry = rc.simulate(entry, state, client, creds)
        alpha = entry.get('alpha')
        if not alpha:
            persist(state, entry)
            continue
        alpha = client.get_alpha(alpha['id'])
        entry['alpha'] = alpha
        if alpha.get('status') != 'UNSUBMITTED':
            entry.update(stage='duplicate_existing', note='平台返回已有或已提交 Alpha，未计入本次研究')
            persist(state, entry)
            continue
        if not eligible(alpha):
            entry.update(stage='rejected_metrics', note='平台回测指标未全部通过，未提交')
            persist(state, entry)
            continue
        entry.update(stage='correlation_pending', note='回测通过，正在逐一核对 ACTIVE 日 PnL 相关性')
        persist(state, entry)
        candidate_changes = fresh_changes(client, alpha['id'])
        while True:
            ids = active_ids(client)
            for i, aid in enumerate(sorted(ids - active_changes.keys()), 1):
                active_changes[aid] = fresh_changes(client, aid)
                if i % 25 == 0:
                    print('ACTIVE_PNL_FETCHED', len(active_changes), '/', len(ids), flush=True)
            comparisons = []
            for aid in sorted(ids):
                comparison = pearson(candidate_changes, active_changes[aid], MINIMUM)
                comparisons.append({'id': aid, **comparison})
            if ids == active_ids(client):
                break
            print('ACTIVE_SET_CHANGED; refreshing comparisons', flush=True)
        worst = max(comparisons, key=lambda row: abs(row['correlation']))
        common = [x['intervals'] for x in comparisons]
        entry['correlation'] = {
            'checked_at': datetime.now(timezone.utc).isoformat(),
            'threshold': THRESHOLD, 'comparison': 'absolute Pearson correlation of daily cumulative-PnL changes',
            'minimum_intervals': MINIMUM, 'active_count': len(ids),
            'max_abs_correlation': abs(worst['correlation']), 'worst': worst,
            'min_common_intervals': min(common), 'comparisons': comparisons,
        }
        ok = abs(worst['correlation']) <= THRESHOLD
        entry.update(stage='correlation_passed' if ok else 'rejected_correlation',
                     note=('回测及全部 ACTIVE 日 PnL 相关性通过；未正式提交' if ok else
                           '与 ACTIVE 的日 PnL 绝对相关性超过 0.7；未提交'))
        persist(state, entry)
        print('CORRELATION', alpha['id'], entry['stage'], json.dumps(entry['correlation']['worst']), flush=True)
        if ok:
            return
    print('NO_PASSING_CANDIDATE', flush=True)


if __name__ == '__main__':
    main()
