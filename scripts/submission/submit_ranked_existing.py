"""Submit a frozen shortlist of existing backtests, with durable POST tracking."""
from worldquant.report_paths import write_report
import argparse
import copy
import json
from datetime import datetime, timezone
from pathlib import Path

from worldquant.brain_client import BrainClient
from scripts.catalog.organize_alphas import card_path, main as organize
from scripts.research.research_campaign import credentials, report
from scripts.research.research_round import eligible

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'private/top10_submission_20261117.json'
REPORT = ROOT / 'TEN_SUBMISSION_20261117.md'


def now():
    return datetime.now(timezone.utc).isoformat()


def save(path, value):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2))
    temp.replace(path)


def event(record):
    with (ROOT / 'private/top10_submission_20261117_events.jsonl').open('a') as f:
        f.write(json.dumps({'time': now(), **record}, ensure_ascii=False) + '\n')


def failures(row):
    return [c for c in row.get('submission_checks', []) if c.get('result') in {'FAIL', 'ERROR'}]


def outputs(manifest):
    for row in manifest['selected']:
        if 'entry' not in row:
            continue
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
    lines = ['# Sharpe 最高的 10 个已有 Alpha 提交结果', '',
             '候选范围：本轮开始时本地回测通过且未提交的不同 Alpha ID。按 Sharpe 降序，同分按 Fitness 降序、ID 升序。仅提交所选 10 个，不自动递补。', '',
             f"候选快照：{manifest['created_at']}；复核时间：{manifest.get('verified_at', '尚未完成最终复核')}。", '',
             '| 排名 | Alpha ID | Alpha | Sharpe | Fitness | 提交结果 |',
             '|---|---|---|---|---|---|']
    for row in manifest['selected']:
        entry = row.get('entry', {})
        path = card_path(ROOT, row['slug']).relative_to(ROOT).as_posix()
        name = entry.get('candidate', {}).get('name', row['slug'])
        detail = '；'.join(f"{c['name']}={c.get('value', '—')}（阈值 {c.get('limit', '—')}）" for c in failures(row))
        result = row.get('result', '待提交') + (('：' + detail) if detail else '')
        lines.append(f"| {row['rank']} | {row['id']} | [{name}]({path}) | {row['sharpe']} | {row['fitness']} | {result} |")
    counts = {result: sum(row.get('result') == result for row in manifest['selected'])
              for result in ('ACTIVE', '平台拒绝', '待确认', '最新检查未通过')}
    lines += ['', '结果统计：' + '；'.join(f'{key} {value}' for key, value in counts.items()) + '。', '']
    write_report(REPORT, '\n'.join(lines))


def prepare(client):
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text())
    candidates = json.loads((ROOT / 'private/top10_20261117_candidates.json').read_text())
    selected = []
    for candidate in candidates:
        alpha = client.get_alpha(candidate['id'])
        if alpha.get('status') != 'UNSUBMITTED' or not eligible(alpha):
            event({'event': 'preflight_excluded', 'alpha': alpha})
            continue
        metrics = alpha['is']
        if (metrics['sharpe'], metrics['fitness']) != (candidate['sharpe'], candidate['fitness']):
            raise RuntimeError('平台指标与候选排序快照不符，需重新排序后再提交')
        row = copy.deepcopy(candidate)
        source = row['sources'][0]
        entry = json.loads((ROOT / source['file']).read_text())[source['key']]
        row.update(rank=len(selected) + 1, entry=copy.deepcopy(entry), preflight_at=now())
        row['entry']['alpha'] = alpha
        selected.append(row)
        if len(selected) == 10:
            break
    if len(selected) != 10:
        raise RuntimeError('不足 10 个平台复核通过的现有候选')
    manifest = {'created_at': now(), 'candidate_count': len(candidates),
                'ranking': 'sharpe desc, fitness desc, id asc', 'selected': selected}
    save(MANIFEST, manifest)
    outputs(manifest)
    return manifest


def run(client, manifest):
    client.submission_allowlist = frozenset(row['id'] for row in manifest['selected'])
    for row in manifest['selected']:
        if row.get('terminal'):
            continue
        entry = row['entry']
        try:
            alpha = client.get_alpha(row['id'])
            entry['alpha'] = alpha
            if alpha.get('status') == 'ACTIVE':
                row.update(result='此前已 ACTIVE，未新增提交', terminal=True)
                if not row.get('post_started'):
                    continue
            elif row.get('post_started'):
                alpha = client.wait_submission(row['id'])
            elif not eligible(alpha):
                row.update(result='最新检查未通过', terminal=True)
                entry.update(stage='rejected_metrics', note='最新检查未通过，未发送本轮正式提交')
                continue
            else:
                row['post_started'] = now()
                entry.update(stage='submitting', submission_started=True, note='本轮 Sharpe 前十正式提交已开始，结果待确认')
                save(MANIFEST, manifest)
                outputs(manifest)
                print('SUBMIT', row['rank'], row['id'], row['sharpe'], flush=True)
                alpha = client.submit(row['id'])
            assert alpha['status'] == 'ACTIVE'
            entry.update(alpha=alpha, stage='active', note='本轮 Sharpe 前十正式提交成功，已确认 ACTIVE')
            row.update(result='ACTIVE', terminal=True)
        except Exception as exc:
            detail = str(exc)
            rejected = detail.startswith(('提交被平台拒绝：', '提交未通过：', '已有失败检查'))
            row.update(result='平台拒绝' if rejected else '待确认', terminal=rejected, error=detail)
            if detail.startswith('提交被平台拒绝：'):
                try:
                    body = json.loads(detail.split('：', 1)[1])
                    row['submission_response'] = body
                    row['submission_checks'] = (body.get('is') or {}).get('checks', []) + (body.get('checks') or [])
                except ValueError:
                    pass
            entry.update(stage='submission_failed' if rejected else 'submission_pending',
                         note=detail if rejected else '本轮提交结果待确认：' + detail)
            try:
                entry['alpha'] = client.get_alpha(row['id'])
                if entry['alpha'].get('status') == 'ACTIVE':
                    entry.update(stage='active', note='本轮 Sharpe 前十提交复查确认 ACTIVE')
                    row.update(result='ACTIVE', terminal=True)
            except Exception:
                pass
        finally:
            row['updated_at'] = now()
            save(MANIFEST, manifest)
            outputs(manifest)
            print('RESULT', row['rank'], row['id'], row.get('result'), failures(row), flush=True)
    for row in manifest['selected']:
        alpha = client.get_alpha(row['id'])
        row['entry']['alpha'] = alpha
        row['final_status'] = alpha['status']
        if alpha['status'] == 'ACTIVE' and row.get('post_started'):
            row['entry'].update(stage='active', note='本轮 Sharpe 前十最终独立查询确认 ACTIVE')
            row.update(result='ACTIVE', terminal=True)
    manifest['verified_at'] = now()
    save(MANIFEST, manifest)
    outputs(manifest)
    organize()
    print('FINAL', {r: sum(row.get('result') == r for row in manifest['selected'])
                    for r in {row.get('result') for row in manifest['selected']}}, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    client = BrainClient(*credentials(), timeout=120, event=event)
    client.login()
    manifest = prepare(client)
    print('SHORTLIST', [(row['id'], row['sharpe']) for row in manifest['selected']], flush=True)
    if not args.prepare_only:
        run(client, manifest)
