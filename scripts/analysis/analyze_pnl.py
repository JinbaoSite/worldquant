"""Cache dated cumulative PnL and compare daily changes, never cumulative curves."""
import json
import time
from pathlib import Path

import numpy as np

from worldquant.brain_client import BrainClient, retry_seconds
from scripts.research.research_campaign import credentials, ROOT


def load_alphas():
    alphas = {}
    for p in [ROOT/'private/profitability_trend_126.json', ROOT/'private/earnings_yield_trend_126.json', ROOT/'private/quality_intraday_reversal.json']:
        a = json.loads(p.read_text())
        alphas[a['id']] = (p.stem, a)
    state = json.loads((ROOT/'private/campaign.json').read_text())
    for slug, entry in state.items():
        a = entry.get('alpha')
        if a:
            alphas[a['id']] = (slug, a)
    for filename in ['backtest_only_state.json'] + [p.name for p in sorted((ROOT/'private').glob('research_five*state.json'))]:
        path=ROOT/'private'/filename
        if path.exists():
            for slug, entry in json.loads(path.read_text()).items():
                a=entry.get('alpha')
                if a: alphas[a['id']]=(slug,a)
    snapshot = json.loads((ROOT/'private/active_snapshot.json').read_text())
    for a in snapshot.get('results', []):
        if a['id'] not in alphas:
            alphas[a['id']] = (a['id'], a)
    return alphas


def dated_changes(data):
    props = data['schema']['properties']
    if isinstance(props, list):
        indexes = {p['name'].lower(): i for i, p in enumerate(props)}
    else:
        indexes = {k.lower(): v['index'] for k, v in props.items()}
    date_index = indexes['date']
    pnl_index = indexes['pnl']  # BRAIN's cumulative PnL recordset.
    rows = []
    for row in data['records']:
        if len(row) == 1 and isinstance(row[0], list):
            row = row[0]
        if row[pnl_index] is not None:
            rows.append((row[date_index], float(row[pnl_index])))
    rows.sort()
    # Use the full interval as the key: missing dates cannot shift alignment.
    return {(rows[i-1][0], rows[i][0]): rows[i][1] - rows[i-1][1] for i in range(1, len(rows))}


def main():
    cache = ROOT/'private/pnl'
    cache.mkdir(exist_ok=True)
    client = BrainClient(*credentials(), timeout=90)
    client.login()
    alphas = load_alphas()
    changes = {}
    for aid, (slug, alpha) in alphas.items():
        p = cache/(aid+'.json')
        try:
            if not p.exists():
                deadline = time.monotonic()+90
                while True:
                    r = client._request('GET', f'/alphas/{aid}/recordsets/pnl', deadline=deadline)
                    if retry_seconds(r.headers.get('Retry-After'), 0) > 0:
                        client._pause(retry_seconds(r.headers['Retry-After']), deadline)
                        continue
                    data = r.json()
                    dated_changes(data)
                    p.write_text(json.dumps(data))
                    break
            changes[aid] = dated_changes(json.loads(p.read_text()))
        except Exception as exc:
            print('PNL unavailable', slug, str(exc), flush=True)
    active = [aid for aid, (_, a) in alphas.items() if a.get('status')=='ACTIVE' and aid in changes]
    table = []
    for aid, series in changes.items():
        corr = []
        for old in active:
            if old == aid:
                continue
            dates = sorted(series.keys() & changes[old].keys())
            if len(dates)<100:
                continue
            x=np.array([series[d] for d in dates]); y=np.array([changes[old][d] for d in dates])
            if x.std()==0 or y.std()==0:
                continue
            value=float(np.corrcoef(x,y)[0,1])
            corr.append({'id':old,'name':alphas[old][0],'correlation':value,'intervals':len(dates)})
        corr.sort(key=lambda x:abs(x['correlation']),reverse=True)
        table.append({'id':aid,'name':alphas[aid][0],'sharpe':(alphas[aid][1].get('is') or {}).get('sharpe'),'active_correlations':corr})
    (ROOT/'private/pnl_correlations.json').write_text(json.dumps(table,ensure_ascii=False,indent=2))
    for x in table:
        print(x['name'], x['sharpe'], [(c['name'],round(c['correlation'],3)) for c in x['active_correlations'][:3]],flush=True)


if __name__=='__main__':
    main()
