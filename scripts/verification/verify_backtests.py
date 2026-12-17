"""Fresh read-only verification of all target backtest-only candidates."""
import argparse
import json
from datetime import datetime, timezone
import scripts.backtest.backtest_only as bt
from worldquant.brain_client import BrainClient
from scripts.research.research_round import eligible


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--target',type=int,default=100)
    args=parser.parse_args()
    state=json.loads(bt.rc.STATE.read_text())
    candidates=bt.passed(state)
    assert len(candidates)==args.target, f'Expected {args.target} passing candidates, found {len(candidates)}'
    old=json.loads((bt.ROOT/'private/campaign.json').read_text())
    prior={e['alpha']['id'] for e in old.values() if e.get('alpha')}
    client=BrainClient(*bt.rc.credentials(),timeout=120); client.login()
    ids=set(); definitions=set(); records=[]
    for e in candidates:
        a=client.get_alpha(e['alpha']['id']); aid=a['id']
        assert aid not in ids and aid not in prior, f'Not new/unique: {aid}'
        assert eligible(a), f'Checks no longer pass: {aid}'
        assert a['status']=='UNSUBMITTED', f'Unexpected status: {aid}: {a["status"]}'
        definition=(a['regular']['code'],json.dumps(a['settings'],sort_keys=True))
        assert definition not in definitions, f'Duplicate definition: {aid}'
        definitions.add(definition); ids.add(aid)
        assert a['regular']['code']==e['candidate']['expression']
        e['alpha']=a; bt.rc.report(e)
        card=bt.card_path(bt.ROOT, e['candidate']['slug']).read_text()
        for required in ['## Alpha','## Settings','## Result','## Preperties',aid]: assert required in card
        records.append({'id':aid,'status':a['status'],'slug':e['candidate']['slug'],'sharpe':a['is']['sharpe'],'fitness':a['is']['fitness']})
        print('VERIFIED',aid,flush=True)
    baseline_path=bt.ROOT/'private/backtest_baseline_50.json'
    baseline_ids=set()
    if args.target==100:
        baseline=json.loads(baseline_path.read_text())
        baseline_ids={r['id'] for r in baseline['records']}
        assert len(baseline_ids)==50 and baseline_ids <= ids
        assert len(ids-baseline_ids)==50, 'Expected exactly 50 additional passing IDs'
    bt.rc.save(state); bt.index(state, args.target); bt.organize()
    audit={'verified_at':datetime.now(timezone.utc).isoformat(),'count':len(records),'submission_mode':'disabled','records':records,'baseline_count':len(baseline_ids),'additional_count':len(ids-baseline_ids)}
    (bt.ROOT/'private/backtest_only_verification.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
    print(f'VERIFIED {args.target} unique new UNSUBMITTED passing Alphas',flush=True)

if __name__=='__main__': main()
