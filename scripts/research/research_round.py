"""Run a small research round and persist one Markdown file per candidate."""
import json
import os
import shlex
from pathlib import Path
from datetime import datetime, timezone

from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.catalog.organize_alphas import write_card

ROOT = Path(__file__).resolve().parents[2]
CANDIDATES = [
    ('profitability_trend_126', '盈利能力趋势', 'Fundamental',
     'group_rank(ts_rank(operating_income / equity, 126), subindustry)', 4,
     '比较企业盈利能力相对自身历史的改善幅度，再在细分行业内排序。'),
    ('earnings_yield_trend_126', '预期盈利收益率趋势', 'Analyst',
     'group_rank(ts_rank(est_eps / close, 126), subindustry)', 4,
     '分析师预期盈利相对股价的变化，作为估值与预期修正信号。'),
    ('quality_intraday_reversal', '盈利质量与日内反转混合', 'Hybrid',
     '0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))', 4,
     '用慢速盈利质量信号与日内反转混合，尝试降低纯反转的换手。'),
    ('reversal_5_decay30', '五日反转低换手', 'Price Volume',
     '-rank(ts_delta(close, 5))', 30,
     '针对先前反转因子的 Fitness 失败，提高衰减以检验换手下降后的效果。'),
]


def render(c, settings, alpha=None, note='等待回测', progress=''):
    slug, name, category, expression, decay, hypothesis = c
    a = alpha or {}
    s = a.get('settings') or settings
    m = a.get('is') or {}
    checks = list(m.get('checks') or [])
    # GET /alphas may omit the self-correlation rejection returned by /submit.
    # Preserve the authoritative submission checks in the Markdown table.
    if note.startswith('提交被平台拒绝：'):
        try:
            submission = json.loads(note.split('：', 1)[1])
            merged = {c['name']: c for c in checks}
            merged.update({c['name']: c for c in (submission.get('is') or {}).get('checks', [])})
            checks = list(merged.values())
        except (ValueError, TypeError):
            pass
    by_name = {x['name']: x for x in checks}
    rows = []
    for label, key, check in [('Sharpe', 'sharpe', 'LOW_SHARPE'), ('Fitness', 'fitness', 'LOW_FITNESS')]:
        item = by_name.get(check, {})
        rows.append(f"| {label} | {m.get(key, '—')} | ≥ {item.get('limit', '待平台返回')} | {item.get('result', 'PENDING')} |")
    for check in checks:
        if check['name'] in {'LOW_SHARPE', 'LOW_FITNESS'}:
            continue
        direction = '≤ ' if check['name'].startswith('HIGH_') else '≥ ' if check['name'].startswith('LOW_') else ''
        rows.append(f"| {check['name']} | {check.get('value', '—')} | {direction}{check.get('limit', '平台检查')} | {check.get('result', 'PENDING')} |")
    for label, key in [('Returns', 'returns'), ('Turnover', 'turnover'), ('Drawdown', 'drawdown')]:
        rows.append(f"| {label} | {m.get(key, '—')} | 见平台检查（如有） | — |")
    text = f'''# {name}

## Alpha

```
{expression}
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | {s['region']} / {s['universe']} |
| Delay | {s['delay']} |
| Neutralization | {s['neutralization'].title()} |
| Decay | {s['decay']} |
| Truncation | {s['truncation']} |
| Pasteurization | {s['pasteurization'].title()} |
| NaN Handling | {s['nanHandling'].title()} |
| Unit Handling | {s['unitHandling'].title()} |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
{chr(10).join(rows)}

## Preperties

- Aplah ID: {a.get('id', '尚未生成')}
- Name: {name}
- Category: {category}
- Tags: {slug}, {s['region']}, {s['universe']}, delay{s['delay']}
- Status: {a.get('status', 'PENDING')}
- Research hypothesis: {hypothesis}
- Submission: {note.replace(chr(10), ' ')}
- Progress URL: {progress or '—'}
- Updated: {datetime.now(timezone.utc).isoformat()}

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
'''
    local_path = ROOT / 'private/correlation_filter.json'
    if local_path.exists():
        decision = json.loads(local_path.read_text()).get(a.get('id'))
        if decision:
            text += '- Local correlation: ' + json.dumps(decision, ensure_ascii=False) + '\n'
    write_card(ROOT, slug, text)


def eligible(alpha):
    m = alpha.get('is') or {}
    checks = m.get('checks') or []
    required = {'LOW_SHARPE', 'LOW_FITNESS', 'LOW_TURNOVER', 'HIGH_TURNOVER', 'CONCENTRATED_WEIGHT', 'LOW_SUB_UNIVERSE_SHARPE'}
    passed = {c['name'] for c in checks if c.get('result') == 'PASS'}
    return (required <= passed and (m.get('sharpe') or 0) >= 1.25
            and (m.get('fitness') or 0) >= 1.0
            and all(c.get('result') not in {'FAIL', 'ERROR'} for c in checks)
            and all(c.get('result') != 'PENDING' or c['name'] == 'SELF_CORRELATION' for c in checks))


def main():
    for line in (ROOT / '.env').read_text().splitlines():
        key, sep, value = line.partition('=')
        if sep and key.strip() in {'WQ_BRAIN_USERNAME', 'WQ_BRAIN_PASSWORD'}:
            os.environ.setdefault(key.strip(), shlex.split(value)[0])
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'private').mkdir(exist_ok=True)
    state = {}
    current = [None, None]

    def event(record):
        with (ROOT / 'private' / 'research_events.jsonl').open('a') as f:
            f.write(json.dumps({'time': datetime.now(timezone.utc).isoformat(), **record}, ensure_ascii=False) + '\n')
        if record.get('progress_url'):
            state['progress'] = record['progress_url']
            render(*current, progress=state['progress'])
        print(json.dumps({k: v for k, v in record.items() if k not in {'alpha', 'payload'}}, ensure_ascii=False), flush=True)

    client = BrainClient(os.environ['WQ_BRAIN_USERNAME'], os.environ['WQ_BRAIN_PASSWORD'], event=event, timeout=600)
    client.login()
    print('LOGIN OK', flush=True)
    for c in CANDIDATES:
        settings = {**DEFAULT_SETTINGS, 'decay': c[4], 'truncation': 0.01}
        current[:] = [c, settings]
        state.clear()
        alpha = None
        raw = ROOT / 'private' / f'{c[0]}.json'
        if raw.exists():
            print('SKIP existing result', c[0], flush=True)
            continue
        render(c, settings)
        print('START', c[0], flush=True)
        note = '未达回测提交条件，未提交'
        try:
            alpha = client.simulate(c[3], settings)
            raw.write_text(json.dumps(alpha, ensure_ascii=False, indent=2))
            render(c, settings, alpha, note, state.get('progress', ''))
            print('METRICS', c[0], json.dumps(alpha.get('is'), ensure_ascii=False), flush=True)
            if eligible(alpha):
                note = '回测通过，开始正式提交'
                render(c, settings, alpha, note, state.get('progress', ''))
                alpha = client.submit(alpha['id'])
                note = '正式提交成功，已确认 ACTIVE'
        except Exception as exc:
            note = str(exc)
            print('ERROR', c[0], note, flush=True)
            if alpha:
                try:
                    alpha = client.get_alpha(alpha['id'])
                except Exception:
                    pass
        finally:
            render(c, settings, alpha, note, state.get('progress', ''))
            if alpha:
                raw.write_text(json.dumps(alpha, ensure_ascii=False, indent=2))
    print('ROUND COMPLETE', flush=True)


if __name__ == '__main__':
    main()
