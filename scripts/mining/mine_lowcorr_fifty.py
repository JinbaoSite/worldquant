"""Backtest and screen 50 candidates against every current ACTIVE; never submit."""
from worldquant.report_paths import output_path, write_report
import argparse
import concurrent.futures as cf
import csv
import fcntl
import json
from pathlib import Path
import scripts.research.research_campaign as rc
from scripts.analysis.analyze_pnl import dated_changes
from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.research.research_round import eligible
from scripts.mining.survey_lowcorr50 import WORK, active_set, compare, now, pnl, save

ROOT=Path(__file__).resolve().parents[2]
STATE=WORK/'state.json'
REPORT=ROOT/'FIFTY_LOWCORR_20261117.md'
CSV=output_path(ROOT / 'FIFTY_LOWCORR_20261117.csv')
TARGET=50

def qualified(state):
    return {e['alpha']['id']:e for e in state.values() if e.get('stage')=='qualified'}

def changes(aid):
    return dated_changes(json.loads((WORK/f'pnl_{aid}.json').read_text())['payload'])

def outputs(state, active, verified=False):
    rc.save(state)
    rows=list(qualified(state).values())
    lines=['# 50 个回测通过且与全部 ACTIVE 低相关的 Alpha','',
           f'实际双重通过：{len(rows)} / {TARGET}；ACTIVE 比较数量：{len(active)}；最终复核：{"完成" if verified else "进行中"}。','',
           '口径：累计 PnL 的日变化，按完整共同日期区间计算 Pearson，逐对至少 100 个区间；与每个 ACTIVE 的绝对相关系数严格 < 0.7（等于 0.7 也淘汰）。基础回测须满足平台六项检查全部 PASS、Sharpe ≥ 1.25、Fitness ≥ 1，无其他 FAIL/ERROR，仅允许提交自相关待定。', '',
           '已成功提交以平台 ACTIVE 状态为准，分页读取完整集合，并在最终核验前后复查集合一致。仅回测和查询，未正式提交；本地 Pearson 不替代平台提交检查；未作样本外验证，候选之间未施加相关性限制。', '',
           '[完整 CSV：表达式、参数、指标、最大绝对相关系数](FIFTY_LOWCORR_20261117.csv)','',
           '| 名称 | Alpha ID | Sharpe | Fitness | 最大绝对相关系数 | 最相关 ACTIVE | 最少共同区间 | 来源 |',
           '|---|---|---|---|---|---|---|---|']
    fields=['alpha_id','name','expression','settings','sharpe','fitness','returns','turnover','drawdown','max_abs_correlation','worst_active','active_count','min_intervals','checked_at','origin']
    with CSV.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for e in rows:
            a,c=e['alpha'],e['candidate'];co=e['correlation'];m=a['is']
            lines.append(f"| {c['name']} | {a['id']} | {m['sharpe']} | {m['fitness']} | {co['max_abs_correlation']:.8f} | {co['worst']['id']} | {co['min_intervals']} | {e['origin']} |")
            writer.writerow({'alpha_id':a['id'],'name':c['name'],'expression':c['expression'],'settings':json.dumps(a['settings'],ensure_ascii=False),**{k:m[k] for k in fields[4:9]},'max_abs_correlation':co['max_abs_correlation'],'worst_active':co['worst']['id'],'active_count':co['active_count'],'min_intervals':co['min_intervals'],'checked_at':co['checked_at'],'origin':e['origin']})
    write_report(REPORT, '\n'.join(lines)+'\n')
    if verified:
        save(WORK/'verification.json',{'verified_at':now(),'count':len(rows),'active_ids':sorted(active),'rule':'all abs(Pearson) < 0.7, minimum 100 shared daily intervals','entries':rows})

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('candidates',nargs='*');args=parser.parse_args()
    lock=(WORK/'mining.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    rc.STATE=STATE
    # Keep all output isolated from concurrent submission workflows.
    rc.report=lambda entry: None
    state=json.loads(STATE.read_text()) if STATE.exists() else {}
    creds=rc.credentials();client=BrainClient(*creds,timeout=900);client.login()
    active=active_set(client)
    active_changes={aid:changes(aid) if (WORK/f'pnl_{aid}.json').exists() else pnl(client,aid) for aid in active}
    survey=json.loads((WORK/'survey.json').read_text())
    for aid,e in survey['entries'].items():
        if e['stage']!='passed' or aid in active or any((v.get('alpha') or {}).get('id')==aid for v in state.values()):continue
        a=client.get_alpha(aid)
        if a.get('status')!='UNSUBMITTED' or not eligible(a):continue
        co=compare(changes(aid),active_changes)
        code=a['regular']['code'] if isinstance(a['regular'],dict) else a['regular']
        slug=f'lowcorr50_existing_{aid}'
        state[slug]={'candidate':{'slug':slug,'name':e['slug'],'expression':code,'category':'Hybrid','hypothesis':'已有实际回测候选，重新查询并逐一比较当前全部 ACTIVE 日 PnL。'},'settings':a['settings'],'alpha':a,'correlation':co,'origin':'existing_reverified','stage':'qualified' if co['max_abs_correlation']<.7 else 'rejected_correlation'}
        if len(qualified(state))>=TARGET:break
    for filename in args.candidates:
        for c in json.loads(Path(filename).read_text()):
            if c['slug'] not in state:
                state[c['slug']]={'candidate':c,'settings':{**DEFAULT_SETTINGS,'decay':0,'truncation':.01,**c.get('settings',{})},'stage':'queued','origin':'new_simulation'}
    outputs(state,active)
    print('START','qualified',len(qualified(state)),'ACTIVE',len(active),flush=True)
    work=iter(sorted((e for e in state.values() if e['stage'] in {'queued','simulating'}), key=lambda e: (0 if e['stage']=='simulating' else 1 if e['candidate']['slug'].startswith('lowcorr_r221_') else 2)))
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        jobs={}
        def schedule():
            if len(qualified(state))+len(jobs)>=TARGET:return
            e=next(work,None)
            if e is not None:jobs[pool.submit(rc.simulate,e,state,client,creds)]=e
        for _ in range(3):schedule()
        while jobs:
            done,_=cf.wait(jobs,timeout=25,return_when=cf.FIRST_COMPLETED)
            for future in done:
                e=jobs.pop(future);future.result()
                if e.get('alpha'):
                    a=client.get_alpha(e['alpha']['id']);e['alpha']=a
                    if a.get('status')!='UNSUBMITTED' or not eligible(a):e['stage']='rejected_metrics'
                    else:
                        e['stage']='correlation_pending';rc.save(state)
                        co=compare(pnl(client,a['id']),active_changes);e['correlation']=co
                        e['stage']='qualified' if co['max_abs_correlation']<.7 else 'rejected_correlation'
                        print('CORRELATION',a['id'],e['stage'],co['max_abs_correlation'],flush=True)
                outputs(state,active)
                print('PROGRESS',len(qualified(state)),'/',TARGET,flush=True)
            # Account ACTIVE can change due to other concurrent authorized tasks.
            fresh=active_set(client)
            if set(fresh)!=set(active):
                active=fresh
                active_changes={aid:active_changes.get(aid) if aid in active_changes else pnl(client,aid) for aid in active}
                for e in list(qualified(state).values()):
                    if e['alpha']['id'] in active:e['stage']='became_active';continue
                    e['correlation']=compare(changes(e['alpha']['id']),active_changes)
                    if e['correlation']['max_abs_correlation']>=.7:e['stage']='rejected_correlation'
                outputs(state,active);print('ACTIVE_CHANGED',len(active),flush=True)
            for _ in range(3-len(jobs)):schedule()
    # Fresh end-of-run PnL and metrics; do not call a cached screen final verification.
    while True:
        active=active_set(client)
        print('FINAL_REFRESH_ACTIVE',len(active),flush=True)
        active_changes={}
        import threading
        final_local=threading.local()
        def final_pull(aid):
            if not hasattr(final_local,'client'):
                c=BrainClient(*creds,timeout=900)
                c.session.cookies.update(client.session.cookies)
                c.session.headers.update(client.session.headers)
                final_local.client=c
            return pnl(final_local.client,aid)
        with cf.ThreadPoolExecutor(max_workers=3) as final_pool:
            final_jobs={final_pool.submit(final_pull,aid):aid for aid in sorted(active)}
            for future in cf.as_completed(final_jobs):
                active_changes[final_jobs[future]]=future.result()
                if len(active_changes)%50==0:print('FINAL_ACTIVE_PNL',len(active_changes),flush=True)
        for e in list(qualified(state).values()):
            a=client.get_alpha(e['alpha']['id']);e['alpha']=a
            if a['id'] in active or a.get('status')!='UNSUBMITTED' or not eligible(a):e['stage']='verification_failed';continue
            co=compare(pnl(client,a['id']),active_changes);e['correlation']=co
            if co['max_abs_correlation']>=.7:e['stage']='rejected_correlation'
        if set(active)==set(active_set(client)):break
        print('FINAL_ACTIVE_CHANGED; repeat',flush=True)
    outputs(state,active,verified=True)
    print('FINAL_VERIFIED',len(qualified(state)),'ACTIVE',len(active),flush=True)

if __name__=='__main__':main()
