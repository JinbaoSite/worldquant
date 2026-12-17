"""Read-only BRAIN PnL screening; local decisions never change platform status."""
import json
import math
import time
from datetime import datetime, timezone
from urllib.parse import quote

import numpy as np

from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import retry_seconds
from scripts.catalog.organize_alphas import category, field, write_card
from scripts.research.research_round import eligible


def decisions(root):
    path = root / 'private/correlation_filter.json'
    return json.loads(path.read_text()) if path.exists() else {}


def quality(alpha):
    metrics = alpha.get('is') or {}
    def value(key, lower=False):
        number = metrics.get(key)
        if not isinstance(number, (int, float)) or not math.isfinite(number):
            return -math.inf
        return -number if lower else number
    return tuple(value(k, lower) for k, lower in [
        ('fitness', False), ('sharpe', False), ('returns', False),
        ('drawdown', True), ('turnover', True)])


def pearson(a, b, minimum=100):
    dates = sorted(a.keys() & b.keys())
    if len(dates) < minimum:
        raise ValueError(f'共同区间不足：{len(dates)} < {minimum}')
    x, y = np.array([a[d] for d in dates]), np.array([b[d] for d in dates])
    if not np.isfinite(x).all() or not np.isfinite(y).all() or x.std() == 0 or y.std() == 0:
        raise ValueError('PnL 非有限值或方差为零')
    value = float(np.corrcoef(x, y)[0, 1])
    if not math.isfinite(value):
        raise ValueError('相关系数非有限值')
    return {'correlation': value, 'intervals': len(dates)}


def select(candidates, active, changes, threshold=.7, minimum=100):
    """Best-first greedy selection: a rejected candidate cannot eliminate others."""
    result, retained, pair_cache = {}, [], {}
    for aid in sorted(candidates, key=lambda aid: (tuple(-v for v in quality(candidates[aid])), aid)):
        comparisons = []
        for other in sorted(active):
            if other != aid:
                comparisons.append({'id': other, 'group': 'ACTIVE', **pearson(changes[aid], changes[other], minimum)})
        conflicts = [x for x in comparisons if x['correlation'] > threshold]
        if not conflicts:
            for other in sorted(candidates):
                if other == aid:
                    continue
                pair = tuple(sorted((aid, other)))
                if pair not in pair_cache:
                    pair_cache[pair] = pearson(changes[aid], changes[other], minimum)
                comparisons.append({'id': other, 'group': 'UNSUBMITTED', **pair_cache[pair]})
            conflicts = [x for x in comparisons if x['id'] in retained and x['correlation'] > threshold]
        result[aid] = {'result': 'FAIL' if conflicts else 'PASS', 'threshold': threshold,
                       'minimum_intervals': minimum, 'comparisons': comparisons,
                       'conflicts': conflicts,
                       'quality': [v if math.isfinite(v) else None for v in quality(candidates[aid])]}
        if not conflicts:
            retained.append(aid)
    return result


def fetch_json(client, path):
    deadline = time.monotonic() + 120
    while True:
        response = client._request('GET', path, deadline=deadline)
        delay = retry_seconds(response.headers.get('Retry-After'), 0)
        if delay:
            client._pause(delay, deadline)
            continue
        return response.json()


def run(root, client, state, threshold=.7, minimum=100):
    if not 0 <= threshold <= 1 or minimum < 2:
        raise ValueError('threshold must be in [0, 1]; minimum must be >= 2')
    active, offset = {}, 0
    while True:
        page = fetch_json(client, f'/users/self/alphas?status=ACTIVE&limit=100&offset={offset}')
        rows = page['results']
        for alpha in rows:
            if alpha['status'] != 'ACTIVE':
                raise ValueError('ACTIVE 查询返回了其他状态，停止筛选')
            active[alpha['id']] = alpha
        offset += len(rows)
        if offset >= page['count']:
            break
        if not rows:
            raise ValueError('ACTIVE 列表分页不完整')
    candidates, cards = {}, {}
    for path in (root / 'data').rglob('*.md'):
        text = path.read_text()
        if category(text) == '未提交':
            aid = field(text, 'Aplah ID')
            cards.setdefault(aid, []).append((path.stem, text))
    ids = set(cards)
    ids.update(e['alpha']['id'] for e in state.values()
               if e.get('stage') in {'backtest_passed', 'correlation_pending'} and e.get('alpha'))
    old = decisions(root)
    for aid in sorted(ids - active.keys()):
        if old.get(aid, {}).get('result') == 'FAIL':
            continue
        alpha = client.get_alpha(aid)
        if alpha.get('status') == 'ACTIVE':
            raise ValueError('筛选期间 ACTIVE 集合发生变化，请重新运行')
        if alpha.get('status') != 'UNSUBMITTED' or not eligible(alpha):
            raise ValueError(f'{aid} 已不是回测通过的未提交 Alpha，请先同步状态')
        candidates[aid] = alpha
    cache = root / 'private/pnl'
    cache.mkdir(parents=True, exist_ok=True)
    changes = {}
    for aid in sorted(set(candidates) | set(active)):
        path = cache / f'{aid}.json'
        payload = json.loads(path.read_text()) if path.exists() else fetch_json(client, f'/alphas/{quote(aid, safe="")}/recordsets/pnl')
        changes[aid] = dated_changes(payload)
        if not path.exists():
            path.write_text(json.dumps(payload))
    # Compute everything before committing any classification changes.
    results = select(candidates, active, changes, threshold, minimum)
    for aid, result in results.items():
        result['checked_at'] = datetime.now(timezone.utc).isoformat()
        result['active_ids'] = sorted(active)
    old.update(results)
    path = root / 'private/correlation_filter.json'
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(old, ensure_ascii=False, indent=2))
    temp.replace(path)
    for aid, result in results.items():
        for slug, text in cards.get(aid, []):
            text = '\n'.join(line for line in text.splitlines() if not line.startswith('- Local correlation:')) + '\n'
            write_card(root, slug, text + '- Local correlation: ' + json.dumps(result, ensure_ascii=False) + '\n')
    for entry in state.values():
        aid = (entry.get('alpha') or {}).get('id')
        if aid in active and entry.get('stage') in {'backtest_passed', 'correlation_pending'}:
            entry.update(alpha=active[aid], stage='active', note='筛选前查询确认 ACTIVE')
        elif aid in old and old[aid]['result'] == 'FAIL' and aid not in active:
            entry.update(stage='rejected_correlation', note='本地 PnL Pearson 相关性筛选失败；详情见 Local correlation')
        elif aid in results and results[aid]['result'] == 'PASS':
            entry.update(stage='backtest_passed', note='回测及本地 PnL Pearson 筛选通过；平台提交检查未验证')
    return results
