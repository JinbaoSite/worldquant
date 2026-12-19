"""Reconcile identified research results, excluding correlation references and pending jobs."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

METRICS = ('sharpe', 'fitness', 'returns', 'turnover', 'drawdown')
LABELS = {'DATA_USAGE:SINGLE_DATA_SET': 'ATOM', 'POWER_POOL:POWER_POOL_ELIGIBLE': 'Power Pool'}
ID = re.compile(r'[A-Za-z0-9]{8}')
BASIC = {'LOW_SHARPE', 'LOW_FITNESS', 'LOW_RETURNS', 'LOW_TURNOVER', 'HIGH_TURNOVER',
         'CONCENTRATED_WEIGHT', 'LOW_SUB_UNIVERSE_SHARPE', 'IS_LADDER_SHARPE'}


RUN_PATTERNS = ('*/original_backtests/*.json', 'cac50_d1/results/*.json',
                'asi_pp_mining_*/results/*.json', 'glb_cluster_*/alpha_*.json',
                'asi_power_pool_*/alpha_*.json', '*_topics_*/result_*.json',
                'usa_d1_atom_*/result_*.json', '*_submit_*/active_*.json',
                'usa_d1_atom_*/ACTIVE.json')


def utc(value):
    if not value:
        return ''
    return datetime.fromisoformat(value).astimezone(timezone.utc).isoformat()


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)


def text(value):
    return '' if value is None else str(value)


def export_run_snapshots(root):
    """Extract only catalog metadata. The resulting CSV is sufficient for a public rebuild."""
    evidence = root/'data/research_snapshots.csv'
    best = {r['alpha_id']: r for r in read_rows(evidence)} if evidence.exists() else {}
    for pattern in RUN_PATTERNS:
        for path in sorted((root/'private').glob(pattern)):
            payload = json.loads(path.read_text())
            records = payload.values() if path.name == 'ACTIVE.json' else [payload.get('alpha', payload)]
            for alpha in records:
                if not isinstance(alpha, dict) or not ID.fullmatch(str(alpha.get('id',''))):
                    continue
                settings = alpha.get('settings') or {}
                metrics = alpha.get('is') or {}
                if not settings.get('region') or metrics.get('sharpe') is None:
                    continue
                aid = alpha['id']
                updated = utc(alpha.get('dateModified') or alpha.get('dateCreated'))
                active = alpha.get('status') == 'ACTIVE'
                old = best.get(aid)
                if old and (old['status']=='已提交', old['updated']) >= (active, updated):
                    continue
                failed = sorted({c['name'] for c in metrics.get('checks',[])
                                 if c.get('result')=='FAIL' and c.get('name') in BASIC})
                codes = {c['id'] for c in alpha.get('classifications') or []}
                best[aid] = dict(alpha_id=aid, region=settings['region'], universe=settings.get('universe',''),
                                 delay=text(settings.get('delay')), updated=updated,
                                 status='已提交' if active else ('已归档' if failed else '已回测'),
                                 fail_reason=', '.join(failed) if not active else '',
                                 platform_labels='、'.join(v for k,v in LABELS.items() if k in codes)
                                 or ('无此两类标识' if isinstance(alpha.get('classifications'),list) else '未核验'),
                                 batch=path.relative_to(root/'private').parts[0],
                                 **{k:text(metrics.get(k)) for k in METRICS})
    if best:
        with evidence.open('w',encoding='utf-8-sig',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(next(iter(best.values()))))
            writer.writeheader()
            writer.writerows(best[k] for k in sorted(best))


def merge_research(root, rows):
    # Historical research sometimes saved the same platform ID under two local slugs.
    by_id = {r['alpha_id']:r for r in sorted(rows, key=lambda r:r['updated']) if r['alpha_id']}
    rows[:] = [r for r in rows if not r['alpha_id'] or by_id[r['alpha_id']] is r]
    legacy = set(by_id)
    keys = list(rows[0])
    origins = {}
    def add(aid, values, source):
        if not ID.fullmatch(aid or ''):
            return
        if aid not in by_id:
            rec = dict.fromkeys(keys,'')
            rec.update(alpha_id=aid, local_id=aid, name=aid, detail=f'research.html?id={aid}',
                       status='已回测', platform_labels='未核验')
            by_id[aid]=rec
            rows.append(rec)
        rec=by_id[aid]
        origins.setdefault(aid, set()).add(source)
        for key,value in values.items():
            if value is None or value=='':
                continue
            if key=='updated':
                rec[key]=max(rec[key], value)
            elif key=='status':
                if value=='已提交' or (aid not in legacy and rec[key]!='已提交'):
                    rec[key]=value
            elif aid not in legacy or not rec.get(key) or rec[key]=='未核验':
                rec[key]=text(value)

    for path in sorted([*root.glob('*.csv'), *(root/'reports').rglob('*.csv')], key=lambda p:p.name):
        for r in read_rows(path):
            if not r.get('expression'):
                continue
            aid=r.get('alpha_id') or r.get('id','')
            if not ID.fullmatch(aid):
                continue
            settings=json.loads(r.get('settings') or '{}')
            region=settings.get('region') or r.get('region') or path.name.split('_')[0]
            if not re.fullmatch('[A-Z]{3}',region):
                continue
            date=re.search(r'(20\d{6})',path.name)
            values={k:r.get(k) for k in METRICS}
            values.update(region=region, delay=settings.get('delay',r.get('delay')),
                          universe=settings.get('universe') or r.get('universe'),
                          expression=r['expression'], settings=r.get('settings'), name=r.get('name'),
                          category=r.get('data_category') or r.get('topic') or (r.get('theme') if not path.name.startswith('ASI_') else ''),
                          hypothesis=r.get('research_hypothesis'),
                          updated=datetime.strptime(date[1],'%Y%m%d').date().isoformat() if date else '')
            if values['delay'] is None:
                match=re.search(r'_D(\d+)_',path.name)
                if match: values['delay']=match[1]
            if r.get('atom')=='True' or r.get('single_dataset')=='True':
                values['platform_labels']='ATOM'
            if r.get('status')=='ACTIVE' or r.get('current_status')=='ACTIVE':
                values['status']='已提交'
            add(aid,values,path.name)

    evidence=root/'data/research_snapshots.csv'
    if evidence.exists():
        for r in read_rows(evidence):
            aid=r.pop('alpha_id')
            batch=r.pop('batch')
            if batch.startswith('Super Alpha / '):
                r['name'] = f"{r['region']} · Super Alpha"
            add(aid,r,'平台快照 / '+batch)

    for path in sorted([*root.glob('SUPER_ALPHA*.json'), *(root/'reports/super').rglob('SUPER_ALPHA*.json')], key=lambda p:p.name):
        doc=json.loads(path.read_text())
        verified=doc.get('final_verification') or {}
        if not isinstance(verified,dict) or verified.get('status')!='ACTIVE': continue
        config=doc.get('settings') or {}
        metrics=(doc.get('metrics') or {}).get('is') or {}
        add(verified.get('id',''),dict(region=config.get('region'),delay=config.get('delay'),
            universe=config.get('universe'),category='Super Alpha',status='已提交',
            updated=utc(verified.get('dateSubmitted')), **{k:metrics.get(k) for k in METRICS}),path.name)

    # Retain the normalized submission facts when a daily report lives only locally.
    daily_path = root/'data/research_submissions.csv'
    daily = {r['alpha_id']:r for r in read_rows(daily_path)} if daily_path.exists() else {}
    for path in sorted([*(root/'reports/consultant').rglob('CONSULTANT_ALPHA_DAILY_*.md'), *root.glob('CONSULTANT_ALPHA_DAILY_*.md')], key=lambda p: p.name):
        header=[]
        for line in path.read_text().splitlines():
            if not line.startswith('|'): continue
            cells=[v.strip() for v in line.strip('|').split('|')]
            if cells[0]=='Alpha ID':
                header=cells
                continue
            r=dict(zip(header,cells))
            if not ID.fullmatch(cells[0]) or r.get('结果','ACTIVE')!='ACTIVE': continue
            region=r.get('地区','')
            delay=r.get('Delay','')
            if '地区 / Delay' in r:
                region,_,delay=r['地区 / Delay'].partition(' / ')
            if not re.fullmatch('[A-Z]{3}',region): continue
            daily[cells[0]] = dict(alpha_id=cells[0],region=region,delay=delay,sharpe=r.get('Sharpe'),
                                   fitness=r.get('Fitness'),updated=path.stem[-10:],source=path.name)
    if daily:
        with daily_path.open('w',encoding='utf-8-sig',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(next(iter(daily.values()))))
            writer.writeheader()
            writer.writerows(daily[k] for k in sorted(daily))
    for aid, submission in daily.items():
        values={k:submission[k] for k in ('region','delay','sharpe','fitness','updated')}
        add(aid, values | {'status':'已提交'}, submission['source'])

    shards={}
    for aid,sources in origins.items():
        r=by_id[aid]
        if aid in legacy: continue
        if r['name']==aid: r['name']=f"{r['region']} · {r['category'] or 'Alpha'}"
        if r['expression']:
            r['expression_hash']=hashlib.sha256(r['expression'].encode()).hexdigest()
        if r['status']=='已提交': r['fail_reason']=''
        shards.setdefault(aid[0].lower(),{})[aid]={k:r[k] for k in (
            'expression','settings','hypothesis','fail_reason')} | {'sources':sorted(sources)}
    target=root/'assets/research'
    target.mkdir(parents=True,exist_ok=True)
    for key,entries in shards.items():
        (target/f'{key}.json').write_text(json.dumps(entries,ensure_ascii=False,separators=(',',':')))


if __name__ == '__main__':
    export_run_snapshots(Path(__file__).resolve().parents[2])
