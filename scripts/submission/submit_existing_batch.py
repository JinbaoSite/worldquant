"""Submit a dated, account-verified existing-alpha queue to a requested count of new ACTIVE IDs."""
import argparse
import copy
import fcntl
import json
from datetime import datetime
from pathlib import Path

import scripts.submission.submit_until_ten as ranked
from worldquant.brain_client import BrainClient
from scripts.catalog.organize_alphas import field
from scripts.research.research_campaign import credentials

ROOT = Path(__file__).resolve().parents[2]


def prepare(work):
    if ranked.MANIFEST.exists():
        return json.loads(ranked.MANIFEST.read_text())
    discovery = json.loads((work / 'discovery.json').read_text())
    snapshot = json.loads((work / 'account_snapshot.json').read_text())
    cards = {field(p.read_text(), 'Aplah ID'): p.stem for p in (ROOT / 'data').rglob('*.md')}
    entries, rows = {}, []
    state_path = work / 'state.json'
    baseline = set(snapshot['ACTIVE'])
    for alpha in discovery['candidates']:
        aid = alpha['id']
        assert aid not in baseline
        assert aid not in set(discovery['rejected_ids']) | set(discovery['pending_ids'])
        original_sources = discovery['sources'].get(aid, [])
        chosen = next((s for s in original_sources
                       if s['entry'].get('candidate', {}).get('slug') == cards.get(aid)), None)
        if chosen is None:
            chosen = next((s for s in original_sources if s['entry'].get('candidate')), None)
        entry = copy.deepcopy(chosen['entry']) if chosen else {}
        slug = cards.get(aid) or entry.get('candidate', {}).get('slug') or ('existing_' + aid)
        regular = alpha.get('regular') or {}
        expression = regular.get('code', '') if isinstance(regular, dict) else regular
        assert expression
        candidate = entry.setdefault('candidate', {})
        candidate.update(slug=slug, expression=expression)
        candidate.setdefault('name', alpha.get('name') or aid)
        candidate.setdefault('category', 'Hybrid')
        candidate.setdefault('hypothesis', '本轮开始前已有的回测结果；重新核验基础检查后按 Sharpe 顺序正式提交。')
        entry.update(alpha=alpha, settings=alpha['settings'], stage='backtest_passed',
                     note='现有基础回测检查通过，等待本轮按 Sharpe 排序提交')
        assert not entry.get('submission_started'), f'Historical write marker: {aid}'
        entries[slug] = entry
        sources = [{'file': str(state_path.relative_to(ROOT)), 'key': slug}]
        for source in original_sources:
            reference = {'file': source['file'], 'key': source['key']}
            if reference not in sources:
                sources.append(reference)
        rows.append({'rank': len(rows) + 1, 'id': aid, 'slug': slug,
                     'sharpe': alpha['is']['sharpe'], 'fitness': alpha['is']['fitness'],
                     'entry': entry, 'sources': sources})
    assert len(rows) == len({r['id'] for r in rows})
    assert rows == sorted(rows, key=lambda r: (-r['sharpe'], -r['fitness'], r['id']))
    ranked.save(state_path, entries)
    manifest = {'created_at': ranked.now(), 'target': ranked.TARGET, 'batch': work.name,
                'ranking': 'sharpe desc, fitness desc, id asc', 'candidate_count': len(rows),
                'baseline_active_ids': sorted(baseline),
                'excluded_known_rejection_count': len(set(discovery['rejected_ids']) & set(snapshot['UNSUBMITTED'])),
                'excluded_historical_pending_ids': discovery['pending_ids'], 'selected': rows}
    ranked.checkpoint(manifest)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', required=True)
    parser.add_argument('--target', type=int, default=10)
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    datetime.strptime(args.batch, '%Y%m%d')
    if args.target < 1:
        parser.error('--target must be positive')
    ranked.TARGET = args.target
    work = ROOT / f'private/submission_{args.batch}'
    work.mkdir(exist_ok=True)
    ranked.MANIFEST = work / 'manifest.json'
    ranked.REPORT = ROOT / f'RANKED_UNTIL{ranked.TARGET}_{args.batch}.md'
    ranked.EVENTS = work / 'events.jsonl'
    # Shares the submission lock with the older runner to avoid parallel writers.
    with (ROOT / 'private/ranked_until10_20261117.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = prepare(work)
        if manifest['target'] != ranked.TARGET:
            raise ValueError('目标与该批次已保存的提交清单不一致')
        print('EXISTING_CANDIDATES', len(manifest['selected']),
              'ALREADY_SUCCESSFUL_THIS_BATCH', len(ranked.successful(manifest)), flush=True)
        if args.prepare_only:
            return
        client = BrainClient(*credentials(), timeout=120, event=ranked.event)
        client.login()
        ranked.run(client, manifest)


if __name__ == '__main__':
    main()
