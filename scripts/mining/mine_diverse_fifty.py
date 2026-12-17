"""Mine 50 ACTIVE-low-correlated alphas; Sharpe-first dedup across all passing candidates."""
from worldquant.report_paths import output_path, write_report
import argparse
import csv
import fcntl
import re
import time
import scripts.research.research_campaign as rc
from scripts.research.research_round import eligible
from worldquant.brain_client import DEFAULT_SETTINGS
from worldquant.diverse50_common import *

TRIALS=WORK/'trials.json'
PROGRESS=WORK/'progress.json'
REPORT=ROOT/f'FIFTY_DIVERSE_{BATCH}.md'
CSV=output_path(ROOT / f'FIFTY_DIVERSE_{BATCH}.csv')
TARGET=50

def code(a):return a['regular']['code'] if isinstance(a['regular'],dict) else a['regular']

def deliverable_ids(pool, retained, new_only):
    return [aid for aid in retained if not new_only or pool[aid]['origin']=='new_simulation']

def select_candidates(pool, scope, series, pairs, new_only, existing_checks, new_ids):
    if not new_only:
        return select_sharpe(pool, series, pairs)

    existing = {aid: alpha for aid, alpha in scope.items()
                if aid not in new_ids}
    allowed = dict(pool)
    rejected = {}
    for aid, entry in pool.items():
        if entry['origin'] != 'new_simulation':
            continue
        sharpe = entry['alpha']['is']['sharpe']
        conflicts = []
        for other, alpha in existing.items():
            other_sharpe = alpha['is']['sharpe']
            if other == aid or other_sharpe <= sharpe:
                continue
            key = (aid, other)
            if key not in existing_checks:
                existing_checks[key] = pearson(series[aid], series[other], 100)
            check = existing_checks[key]
            if abs(check['correlation']) > .7:
                conflicts.append({'id': other, **check, 'winner_sharpe': other_sharpe})
        if conflicts:
            rejected[aid] = {'result': 'rejected_existing', 'conflicts': conflicts}
            del allowed[aid]
    retained, decisions, pairs = select_sharpe(allowed, series, pairs)
    decisions.update(rejected)
    return retained, decisions, pairs

def expression_key(expression):
    return re.sub(r'\s+', '', expression)

def export(pool,retained,decisions,pairs,active,scope,verified=False,new_only=False,new_ids=()):
    selected=deliverable_ids(pool,retained,new_only)[:TARGET]
    save(PROGRESS,{'updated_at':now(),'active_ids':sorted(active),'current_passing_ids':sorted(scope),
         'retained':retained,'selected':selected,'pool':pool,'decisions':decisions,'final_verified':verified})
    lines=['# 回测通过、与全部 ACTIVE 低相关且按 Sharpe 去重的 50 个 Alpha','',
        f'全池去重后可保留：{len(retained)}；本表交付：{len(selected)} / {TARGET}；ACTIVE：{len(active)}；本轮比较的当前回测通过未提交候选：{len(scope)}；最终核验：{"完成" if verified else "进行中"}。','',
        '口径：同期累计 PnL 的日变化，完整共同区间 Pearson 绝对相关系数，每对至少 100 个区间。与全部 ACTIVE 必须严格 < 0.7；保留候选之间必须 ≤ 0.7。', '',
        '先排除 ACTIVE 相关性不达标者，再将已有和新回测通过者合并，按 Sharpe 降序择优；相关性 > 0.7 的冲突者保留 Sharpe 更高者。Sharpe 相同按 Fitness 高、Alpha ID 小排序。已淘汰者不再淘汰其他候选，避免相关链过度删除。', '',
        '基础回测要求平台六项基础检查 PASS、Sharpe ≥ 1.25、Fitness ≥ 1，无其他 FAIL/ERROR，仅允许提交自相关待定。仅回测与查询，未正式提交；本地相关性不替代平台提交检查，未作样本外验证。','',
        f'[完整候选 CSV](FIFTY_DIVERSE_{BATCH}.csv)','',
        '| 名称 | Alpha ID | Sharpe | Fitness | 最大 ACTIVE 绝对相关 | 最大保留候选绝对相关 | 来源 |',
        '|---|---|---|---|---|---|---|']
    if new_only:
        lines[0] = '# 本轮新挖掘的低相关 Alpha'
        lines[5] += ' 每个新候选还须通过已有候选检查：与任何 Sharpe 更高的已有回测通过候选相关性 > 0.7 时淘汰。'
    fields=['alpha_id','name','expression','settings','sharpe','fitness','returns','turnover','drawdown','max_abs_active_correlation','worst_active','max_abs_peer_correlation','worst_peer','origin']
    with CSV.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for aid in selected:
            e=pool[aid];a=e['alpha'];m=a['is'];co=e['active_correlation']
            pp=[(other,pairs[tuple(sorted((aid,other)))]) for other in selected if other!=aid]
            worst=max(pp,key=lambda p:abs(p[1]['correlation'])) if pp else ('',{'correlation':0})
            name=e.get('name',aid)
            lines.append(f"| {name} | {aid} | {m['sharpe']} | {m['fitness']} | {co['max_abs_correlation']:.8f} | {abs(worst[1]['correlation']):.8f} | {e['origin']} |")
            writer.writerow({'alpha_id':aid,'name':name,'expression':code(a),'settings':json.dumps(a['settings'],ensure_ascii=False),**{k:m[k] for k in fields[4:9]},'max_abs_active_correlation':co['max_abs_correlation'],'worst_active':co['worst']['id'],'max_abs_peer_correlation':abs(worst[1]['correlation']),'worst_peer':worst[0],'origin':e['origin']})
    write_report(REPORT, '\n'.join(lines)+'\n')
    if verified:
        save(WORK/'verification.json',{'verified_at':now(),'active_ids':sorted(active),'passing_scope_ids':sorted(scope),
            'selected':selected,'retained':retained,'new_only':new_only,'new_ids':sorted(new_ids),'entries':{aid:pool[aid] for aid in selected},'decisions':decisions,
            'peer_pairs':[{'left':l,'right':r,**p} for (l,r),p in pairs.items()],
            'scope_alphas':scope,'rule':'ACTIVE abs Pearson < .7; peers abs Pearson <= .7; greedy descending Sharpe, Fitness, ID'})

def pnl_fingerprint(alpha):
    metrics = alpha.get('is') or {}
    return alpha.get('regular'), alpha.get('settings'), {
        key: value for key, value in metrics.items() if key != 'checks'
    }

def final_scope(client,creds,origins,new_only=False,pnl_sources=None):
    while True:
        active=listing(client,'ACTIVE');all_unsub=listing(client,'UNSUBMITTED',**{'is.sharpe>':'1.24999','is.fitness>':'0.99999'})
        scope={aid:a for aid,a in all_unsub.items() if eligible(a)}
        print('FINAL_SCOPE',len(active),'ACTIVE',len(scope),'PASSING',flush=True)
        current = {**scope, **active}
        all_series = {}
        if pnl_sources is not None:
            for aid, alpha in current.items():
                if (aid in pnl_sources and pnl_sources[aid] == pnl_fingerprint(alpha)
                        and (WORK/f'pnl_{aid}.json').exists()):
                    all_series[aid] = cached(aid)
        missing = sorted(set(current) - all_series.keys())
        print('FINAL_PNL_CACHE', len(all_series), 'FETCH', len(missing), flush=True)
        all_series.update(pull_all(client,creds,missing,'FINAL_PNL'))
        if pnl_sources is not None:
            pnl_sources.update({aid: pnl_fingerprint(alpha) for aid, alpha in current.items()})
        a_series={aid:all_series[aid] for aid in active};pool={};active_rejects={}
        for i,(aid,a) in enumerate(scope.items(),1):
            co=compare_active(all_series[aid],a_series)
            if co['max_abs_correlation']<.7:
                pool[aid]={'alpha':a,'active_correlation':co,'origin':origins.get(aid,'existing_reverified'),'name':a.get('name') or aid}
            else:active_rejects[aid]={'result':'rejected_active','max_abs_correlation':co['max_abs_correlation']}
            if i%100==0:print('FINAL_ACTIVE_COMPARED',i,flush=True)
        retained,decisions,pairs=select_candidates(pool,scope,all_series,None,new_only,{},origins)
        decisions.update(active_rejects)
        fresh_active=listing(client,'ACTIVE');fresh_unsub=listing(client,'UNSUBMITTED',**{'is.sharpe>':'1.24999','is.fitness>':'0.99999'})
        fresh_scope={aid:a for aid,a in fresh_unsub.items() if eligible(a)}
        # Metric changes also alter the Sharpe ordering, so repeat rather than use stale ranks.
        stable=(set(fresh_active)==set(active) and set(fresh_scope)==set(scope)
            and all((fresh_scope[k]['is']['sharpe'],fresh_scope[k]['is']['fitness'])==(scope[k]['is']['sharpe'],scope[k]['is']['fitness']) for k in scope))
        if stable:return pool,retained,decisions,pairs,active,scope,all_series
        print('FINAL_SCOPE_CHANGED; refreshing',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('candidates',nargs='*');parser.add_argument('--min-new',type=int,default=0,help='至少完成指定数量的新回测，再择优保留50个');parser.add_argument('--new-only',action='store_true',help='交付名单仅包含本轮首次回测的保留候选');parser.add_argument('--reuse-pnl',action='store_true',default=(WORK/'reuse_pnl').exists());args=parser.parse_args()
    if args.min_new<0:parser.error('min-new must be nonnegative')
    lock=(WORK/'mining.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    rc.STATE=TRIALS;rc.report=lambda e:None
    trials=json.loads(TRIALS.read_text()) if TRIALS.exists() else {}
    for e in trials.values():
        if (e['stage']=='simulation_error' and not e.get('progress_url')
                and e.get('note','').startswith('HTTP 429：')):
            e['stage']='queued'
    survey=json.loads((WORK/'survey.json').read_text())
    creds=rc.credentials();client=BrainClient(*creds,timeout=900);client.login()
    active=listing(client,'ACTIVE');a_series={aid:cached(aid) if (WORK/f'pnl_{aid}.json').exists() else get_pnl(client,aid) for aid in active}
    baseline_path = WORK/'baseline_expressions.json'
    if args.new_only and not baseline_path.exists():
        baseline = {**listing(client,'UNSUBMITTED'), **active}
        save(baseline_path, {aid: expression_key(code(alpha)) for aid, alpha in baseline.items()
                             if alpha.get('regular')})
    baseline = json.loads(baseline_path.read_text()) if args.new_only else {}
    baseline_codes = set(baseline.values())
    pnl_sources = ({a['id']: pnl_fingerprint(a)
                    for name in ('active_initial.json', 'candidates_initial.json')
                    for a in json.loads((WORK/name).read_text())} if args.reuse_pnl else None)
    pool={};scope={};series={};origins={};pairs={}
    existing_checks = {}
    for aid,e in survey['entries'].items():
        a=e['alpha'];scope[aid]=a;series[aid]=cached(aid)
        co=e['active_correlation'] if set(e['active_correlation']['active_ids'])==set(active) else compare_active(series[aid],a_series)
        if co['max_abs_correlation']<.7:pool[aid]={**e,'active_correlation':co,'name':a.get('name') or aid}
    for filename in args.candidates:
        for c in json.loads(Path(filename).read_text()):
            if args.new_only and expression_key(c['expression']) in baseline_codes:
                continue
            if c['slug'] not in trials:trials[c['slug']]={'candidate':c,'settings':{**DEFAULT_SETTINGS,'decay':0,'truncation':.01,**c.get('settings',{})},'origin':'new_simulation','stage':'queued'}
    # Recover completed trials without creating them again.
    for e in trials.values():
        if e.get('alpha'):
            a=e['alpha'];aid=a['id']
            if aid not in baseline and expression_key(code(a)) not in baseline_codes:
                origins[aid]='new_simulation'
            if eligible(a) and a.get('status')=='UNSUBMITTED':
                scope[aid]=a
                if not (WORK/f'pnl_{aid}.json').exists():series[aid]=get_pnl(client,aid)
                else:series[aid]=cached(aid)
                if pnl_sources is not None:pnl_sources[aid]=pnl_fingerprint(a)
                co=compare_active(series[aid],a_series)
                if co['max_abs_correlation']<.7:pool[aid]={'alpha':a,'origin':origins.get(aid,'existing_reverified'),'name':e['candidate']['name'],'active_correlation':co}
    def delivery_count():return len(deliverable_ids(pool,retained,args.new_only))
    rate_limited = 0
    def tested_count():return sum(bool(e.get('alpha')) for e in trials.values())
    while True:
        retained,decisions,pairs=select_candidates(pool,scope,series,pairs,args.new_only,existing_checks,origins)
        export(pool,retained,decisions,pairs,active,scope,new_only=args.new_only,new_ids=origins)
        print('START_RETAINED',len(retained),'ACTIVE_ELIGIBLE_POOL',len(pool),flush=True)
        work=iter(e for e in trials.values() if e['stage'] in {'queued','simulating'})
        with cf.ThreadPoolExecutor(max_workers=3) as executor:
            jobs={}
            def schedule():
                if delivery_count()+len(jobs)>=TARGET and tested_count()+len(jobs)>=args.min_new:return
                e=next(work,None)
                if e is not None:jobs[executor.submit(rc.simulate,e,trials,client,creds)]=e
            for _ in range(3):schedule()
            while jobs:
                done,_=cf.wait(jobs,timeout=25,return_when=cf.FIRST_COMPLETED)
                for future in done:
                    e=jobs.pop(future);future.result()
                    if (e['stage']=='simulation_error' and not e.get('progress_url')
                            and e.get('note','').startswith('HTTP 429：')):
                        e['stage']='queued'
                        rate_limited += 1
                    elif e.get('alpha'):
                        rate_limited = 0
                    if e.get('alpha'):
                        a=client.get_alpha(e['alpha']['id']);e['alpha']=a;aid=a['id']
                        if aid not in baseline and expression_key(code(a)) not in baseline_codes:
                            origins[aid]='new_simulation'
                        if a.get('status')!='UNSUBMITTED' or not eligible(a):e['stage']='rejected_metrics'
                        else:
                            scope[aid]=a;series[aid]=get_pnl(client,aid);co=compare_active(series[aid],a_series);e['active_correlation']=co
                            if pnl_sources is not None:pnl_sources[aid]=pnl_fingerprint(a)
                            if co['max_abs_correlation']>=.7:e['stage']='rejected_active'
                            else:
                                e['stage']='screened';pool[aid]={'alpha':a,'origin':origins.get(aid,'existing_reverified'),'name':e['candidate']['name'],'active_correlation':co}
                    retained,decisions,pairs=select_candidates(pool,scope,series,pairs,args.new_only,existing_checks,origins)
                    rc.save(trials);export(pool,retained,decisions,pairs,active,scope,new_only=args.new_only,new_ids=origins)
                    print('PROGRESS',delivery_count(),'/',TARGET,'NEW_BACKTESTS',tested_count(),'POOL',len(pool),'LAST',e['candidate']['slug'],e['stage'],(e.get('active_correlation') or {}).get('max_abs_correlation'),flush=True)
                current=listing(client,'ACTIVE')
                if set(current)!=set(active):
                    active=current;a_series={aid:cached(aid) if aid in a_series else get_pnl(client,aid) for aid in active}
                    for aid in list(pool):
                        if aid in active:del pool[aid];continue
                        pool[aid]['active_correlation']=compare_active(series[aid],a_series)
                    retained,decisions,pairs=select_candidates(pool,scope,series,pairs,args.new_only,existing_checks,origins)
                if rate_limited and not jobs:
                    print('BACKTEST_RATE_LIMIT_COOLDOWN',rate_limited,flush=True)
                    if rate_limited >= 9:
                        rc.save(trials)
                        raise RuntimeError('Platform backtest rate limit persists after cooldowns')
                    time.sleep(45)
                    work=iter(e for e in trials.values() if e['stage'] in {'queued','simulating'})
                for _ in range(3-len(jobs)):schedule()
        pool,retained,decisions,pairs,active,scope,series=final_scope(client,creds,origins,args.new_only,pnl_sources)
        a_series={aid:series[aid] for aid in active}
        existing_checks.clear()
        if delivery_count()>=TARGET and tested_count()>=args.min_new:
            export(pool,retained,decisions,pairs,active,scope,verified=True,new_only=args.new_only,new_ids=origins)
            print('FINAL_VERIFIED',TARGET,'TOTAL_RETAINED',len(retained),'SCOPE',len(scope),'ACTIVE',len(active),flush=True);return
        export(pool,retained,decisions,pairs,active,scope,new_only=args.new_only,new_ids=origins)
        if not any(e['stage'] in {'queued','simulating'} for e in trials.values()):
            print('NEED_MORE_CANDIDATES',delivery_count(),flush=True);return
        print('REPLENISH_AFTER_FINAL_CHECK',len(retained),flush=True)

if __name__=='__main__':main()
