from worldquant.report_paths import write_report
from scripts.catalog.organize_alphas import card_path
"""Recheck every tracked ACTIVE Alpha and produce a verified results index."""
import argparse
import json
import re
from datetime import datetime, timezone

from worldquant.brain_client import BrainClient
from scripts.research.research_campaign import ROOT, STATE, credentials, report, save
from scripts.research.research_round import CANDIDATES, render


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=int, default=15)
    parser.add_argument("--snapshot-only", action="store_true", help="仅更新已验证结果索引，不改写运行中的研究状态和候选卡片")
    args = parser.parse_args()
    client = BrainClient(*credentials(), timeout=120)
    client.login()
    state = json.loads(STATE.read_text())
    records = {}
    for c in CANDIDATES:
        path = ROOT / 'private' / (c[0] + '.json')
        if not path.exists():
            continue
        a = json.loads(path.read_text())
        if a.get('status') != 'ACTIVE':
            continue
        a = client.get_alpha(a['id'])
        if not args.snapshot_only:
            path.write_text(json.dumps(a, ensure_ascii=False, indent=2))
        card = card_path(ROOT, c[0])
        progress = ''
        if card.exists():
            for line in card.read_text().splitlines():
                if line.startswith('- Progress URL: '):
                    progress = line.removeprefix('- Progress URL: ')
        if not args.snapshot_only:
            render(c, a['settings'], a, '重新查询确认 ' + a['status'], progress)
        if a['status'] == 'ACTIVE':
            records[a['id']] = {'id': a['id'], 'name': c[1], 'file': card_path(ROOT, c[0]).relative_to(ROOT).as_posix(), 'settings': a['settings'], 'is': a.get('is'), 'status': a['status']}
    for slug, entry in state.items():
        match = re.fullmatch(r'diversified_sources_r(\d+)_(\d+)', slug)
        if match:
            entry['candidate']['name'] = f'多源风险分散组合 R{match[1]}-{match[2]}'
        a = entry.get('alpha') or {}
        if a.get('status') == 'ACTIVE':
            fresh = client.get_alpha(a['id'])
            entry['alpha'] = fresh
            entry['note'] = '重新查询确认 ' + fresh['status']
            entry['stage'] = 'active' if fresh['status'] == 'ACTIVE' else 'status_changed'
            if fresh['status'] == 'ACTIVE':
                records[fresh['id']] = {'id': fresh['id'], 'name': entry['candidate']['name'], 'file': card_path(ROOT, slug).relative_to(ROOT).as_posix(), 'settings': fresh['settings'], 'is': fresh.get('is'), 'status': fresh['status']}
        if not args.snapshot_only:
            report(entry)
    if len(records) >= args.target and not args.snapshot_only:
        for entry in state.values():
            if entry.get('stage') == 'queued' and not entry.get('alpha') and not entry.get('progress_url'):
                entry.update(stage='not_run', note=f'已达到{args.target}个成功目标，此候选未发起回测')
                report(entry)
    if not args.snapshot_only:
        save(state)
    checked = datetime.now(timezone.utc).isoformat()
    payload = {'verified_at': checked, 'target': args.target, 'active_count': len(records), 'alphas': list(records.values())}
    (ROOT / 'private/submission_verification.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    lines = ['# Alpha 正式提交结果', '', f'复查时间：{checked}', '', f'本次研究已确认 ACTIVE：**{len(records)} / {args.target}**。不包含账户原先已有的 Alpha。', '',
             '| Alpha | ID | 股票池 | Sharpe | Fitness | 状态 |', '| --- | --- | --- | --- | --- | --- |']
    for a in records.values():
        m = a['is'] or {}
        lines.append(f"| [{a['name']}]({a['file']}) | `{a['id']}` | {a['settings']['universe']} | {m.get('sharpe')} | {m.get('fitness')} | ACTIVE |")
    lines += ['', '所有数值为平台返回的样本内结果；ACTIVE 表示正式提交成功，不代表已验证样本外盈利。', '',
              '每个候选的表达式、实际设置、回测检查及提交结果均在 `data/` 中保存。原始响应和运行状态在 `private/`。', '']
    write_report(ROOT / 'ALPHA_RESULTS.md', '\n'.join(lines))
    print(json.dumps({'verified_active': len(records), 'ids': list(records), 'index': 'reports/submissions/summary/ALPHA_RESULTS.md'}, ensure_ascii=False), flush=True)
    return 0 if len(records) >= args.target else 2


if __name__ == '__main__':
    raise SystemExit(main())
