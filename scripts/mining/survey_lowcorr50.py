"""Read-only fresh correlation survey, isolated from other research state."""
import concurrent.futures as cf
import json
import threading
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import BrainClient
from scripts.mining.construct_low_correlation import inventory
from worldquant.correlation_filter import fetch_json, pearson
from scripts.research.research_campaign import credentials
from scripts.research.research_round import eligible

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT/'private/lowcorr50_20261117'
WORK.mkdir(exist_ok=True)
STATE = WORK/'survey.json'

def now(): return datetime.now(timezone.utc).isoformat()
def save(path, obj):
    tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2));tmp.replace(path)

def active_set(client):
    values, offset={},0
    while True:
        p=fetch_json(client,f'/users/self/alphas?status=ACTIVE&limit=100&offset={offset}')
        rows=p['results']
        if any(a['status']!='ACTIVE' for a in rows): raise RuntimeError('non-ACTIVE in list')
        values.update({a['id']:a for a in rows});offset+=len(rows)
        if offset>=p['count']:
            if len(values)!=p['count']: raise RuntimeError('incomplete ACTIVE list')
            return values
        if not rows: raise RuntimeError('incomplete ACTIVE pagination')

def pnl(client, aid):
    payload=fetch_json(client,f'/alphas/{quote(aid,safe="")}/recordsets/pnl')
    changes=dated_changes(payload)
    save(WORK/f'pnl_{aid}.json',{'fetched_at':now(),'payload':payload})
    return changes

def compare(changes, active_changes):
    comparisons=[{'id':aid,**pearson(changes,other,100)} for aid,other in sorted(active_changes.items())]
    if not comparisons: raise RuntimeError('empty ACTIVE set')
    worst=max(comparisons,key=lambda x:abs(x['correlation']))
    return {'checked_at':now(),'threshold':.7,'rule':'absolute Pearson < 0.7; aligned daily cumulative-PnL changes',
            'active_count':len(active_changes),'active_ids':sorted(active_changes),'max_abs_correlation':abs(worst['correlation']),
            'min_intervals':min(x['intervals'] for x in comparisons),'worst':worst,'comparisons':comparisons}

def main():
    import fcntl
    lock=(WORK/'survey.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    creds=credentials();master=BrainClient(*creds,timeout=900);master.login()
    local=threading.local()
    def client():
        if not hasattr(local,'client'):
            c=BrainClient(*creds,timeout=900);c.session.cookies.update(master.session.cookies);c.session.headers.update(master.session.headers);local.client=c
        return local.client
    active=active_set(master);save(WORK/'active_initial.json',list(active.values()))
    print('ACTIVE',len(active),flush=True)
    achanges={}
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        def pull(aid): return pnl(client(),aid)
        jobs={pool.submit(pull,aid):aid for aid in active}
        for future in cf.as_completed(jobs):
            aid=jobs[future];achanges[aid]=future.result()
            if len(achanges)%25==0: print('ACTIVE_PNL',len(achanges),'/',len(active),flush=True)
    values,_=inventory(); candidates={aid:(slug,a) for aid,(slug,a) in values.items() if aid not in active and eligible(a)}
    # Freeze the candidate set; parallel tasks only query APIs and write isolated PnL files.
    state={'started_at':now(),'active_ids':sorted(active),'entries':{},'candidate_count':len(candidates)}
    save(STATE,state)
    def screen(aid,slug,old):
        a=client().get_alpha(aid)
        e={'slug':slug,'alpha':a,'origin':'existing_backtest'}
        if a.get('status')!='UNSUBMITTED' or not eligible(a):
            return {**e,'stage':'ineligible'}
        correlation=compare(pnl(client(),aid),achanges)
        return {**e,'correlation':correlation,'stage':'passed' if correlation['max_abs_correlation']<.7 else 'rejected_correlation'}
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        jobs={pool.submit(screen,aid,slug,a):aid for aid,(slug,a) in candidates.items()}
        for future in cf.as_completed(jobs):
            aid=jobs[future]
            try: entry=future.result()
            except Exception as exc: entry={'stage':'query_error','error':str(exc),'slug':candidates[aid][0]}
            state['entries'][aid]=entry
            save(STATE,state)
            done=len(state['entries']);passed=sum(e['stage']=='passed' for e in state['entries'].values())
            if entry['stage']=='passed' or done%20==0:
                print('SURVEY',done,'/',len(candidates),'PASS',passed,'LAST',aid,entry['stage'],(entry.get('correlation') or {}).get('max_abs_correlation'),flush=True)
    current=active_set(master)
    state['active_set_stable']=set(current)==set(active);state['completed_at']=now();save(STATE,state)
    print('SURVEY_COMPLETE','passed',sum(e['stage']=='passed' for e in state['entries'].values()),'active_stable',state['active_set_stable'],flush=True)

if __name__=='__main__':main()
