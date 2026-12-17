"""Sharpe-first correlation selection and isolated API helpers."""
import concurrent.futures as cf
import json
import os
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urlencode
from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import BrainClient, BrainError
from worldquant.correlation_filter import fetch_json, pearson

ROOT=Path(__file__).resolve().parents[1]
BATCH=os.environ.get('WQ_RESEARCH_BATCH','20261118')
datetime.strptime(BATCH,'%Y%m%d')
WORK=ROOT/f'private/diverse50_{BATCH}'
WORK.mkdir(parents=True, exist_ok=True)

def now():return datetime.now(timezone.utc).isoformat()
def save(path,value):
    t=path.with_suffix('.tmp');t.write_text(json.dumps(value,ensure_ascii=False,indent=2));t.replace(path)

def listing(client,status,**filters):
    for attempt in range(3):
        rows = listing_snapshot(client, status, filters)
        if rows is not None:
            return rows
        print('RETRY_ACCOUNT_SNAPSHOT', status, attempt + 1, flush=True)
    raise RuntimeError(f'Incomplete or changing account pagination for {status}')

def listing_snapshot(client,status,filters,upper_count=None):
    def page(offset,limit=100):
        query=urlencode({'status':status,'limit':limit,'offset':offset,**filters})
        response=fetch_json(client,f'/users/self/alphas?{query}')
        if any(alpha['status']!=status for alpha in response['results']):
            raise RuntimeError('Unexpected account status')
        return response

    response=page(0)
    count=response['count']
    if upper_count is not None and count>=upper_count:
        return None
    if count>1000:
        sample=page(500,1)
        if sample['count']!=count or not sample['results']:
            return None
        midpoint=datetime.fromisoformat(sample['results'][0]['dateCreated']).astimezone(timezone.utc)
        # A one-second overlap prevents dropping rows exactly on a boundary.
        earlier={**filters,'dateCreated<':(midpoint+timedelta(seconds=1)).isoformat()}
        later={**filters,'dateCreated>':(midpoint-timedelta(seconds=1)).isoformat()}
        old=listing_snapshot(client,status,earlier,count)
        new=listing_snapshot(client,status,later,count)
        if old is None or new is None:
            return None
        union={**old,**new}
        return union if len(union)==count else None

    rows={};offset=0
    while True:
        values=response['results']
        rows.update({a['id']:a for a in values});offset+=len(values)
        if offset>=count:
            return rows if len(rows)==count else None
        if not values:
            return None
        response=page(offset)
        if response['count']!=count:
            return None

def get_pnl(client,aid):
    path = WORK/f'pnl_{aid}.json'
    try:
        payload=fetch_json(client,f'/alphas/{quote(aid,safe="")}/recordsets/pnl')
    except BrainError as exc:
        fallback_path = WORK/'pnl_fallbacks.json'
        if not str(exc).startswith('操作超时') or not fallback_path.exists() or not path.exists():
            raise
        snapshot = json.loads(fallback_path.read_text()).get(aid)
        if not snapshot:
            raise
        current = client.get_alpha(aid)
        if any(current.get(key) != value for key, value in snapshot.items()):
            raise
        print('VERIFIED_PNL_CACHE_FALLBACK',aid,flush=True)
        return cached(aid)
    series=dated_changes(payload)
    save(path,{'fetched_at':now(),'payload':payload})
    return series

def cached(aid):return dated_changes(json.loads((WORK/f'pnl_{aid}.json').read_text())['payload'])

def clients(master,creds):
    local=threading.local()
    def get():
        if not hasattr(local,'client'):
            c=BrainClient(*creds,timeout=900);c.session.cookies.update(master.session.cookies);c.session.headers.update(master.session.headers);local.client=c
        return local.client
    return get

def pull_all(master,creds,ids,label):
    out={};get=clients(master,creds)
    def pull(aid):return get_pnl(get(),aid)
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        jobs={pool.submit(pull,aid):aid for aid in ids}
        for future in cf.as_completed(jobs):
            aid=jobs[future];out[aid]=future.result()
            if len(out)%50==0:print(label,len(out),'/',len(ids),flush=True)
    return out

def compare_active(series,active_series):
    pairs=[{'id':aid,**pearson(series,s,100)} for aid,s in sorted(active_series.items())]
    if not pairs:raise RuntimeError('Empty ACTIVE scope')
    worst=max(pairs,key=lambda p:abs(p['correlation']))
    return {'checked_at':now(),'active_ids':sorted(active_series),'comparisons':pairs,
            'max_abs_correlation':abs(worst['correlation']),'worst':worst,
            'min_intervals':min(p['intervals'] for p in pairs)}

def sharpe_order(entry):
    a=entry['alpha'];m=a['is'];return (-m['sharpe'],-m['fitness'],a['id'])

def select_sharpe(entries,series,cache=None):
    """ACTIVE gate first; greedy Sharpe order, so rejected candidates cannot reject others."""
    cache={} if cache is None else cache
    retained=[];decisions={}
    for aid,e in sorted(entries.items(),key=lambda pair:sharpe_order(pair[1])):
        active=e['active_correlation']
        if active['max_abs_correlation']>=.7:
            decisions[aid]={'result':'rejected_active','conflicts':[p for p in active['comparisons'] if abs(p['correlation'])>=.7]};continue
        conflicts=[]
        for other in retained:
            key=tuple(sorted((aid,other)))
            if key not in cache:cache[key]=pearson(series[aid],series[other],100)
            p=cache[key]
            if abs(p['correlation'])>.7:conflicts.append({'id':other,**p,'winner_sharpe':entries[other]['alpha']['is']['sharpe']})
        if conflicts:decisions[aid]={'result':'rejected_pair','conflicts':conflicts}
        else:retained.append(aid);decisions[aid]={'result':'retained','conflicts':[]}
    return retained,decisions,cache
