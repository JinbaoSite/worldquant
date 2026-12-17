"""Independently audit the final scope, Sharpe selection, and every delivered pair."""
from worldquant.report_paths import output_path, report_path, rebase_links
import csv
from collections import Counter
from itertools import combinations
from worldquant.diverse50_common import *
from scripts.research.research_campaign import credentials
from scripts.research.research_round import eligible
from scripts.mining.mine_diverse_fifty import select_candidates, expression_key, code

v=json.loads((WORK/'verification.json').read_text())
p=json.loads((WORK/'progress.json').read_text())
selected=v['selected'];active=set(v['active_ids']);scope=v['scope_alphas'];pool=p['pool']
assert p['final_verified'] and len(selected)==len(set(selected))==50
assert selected==[aid for aid in v['retained'] if not v.get('new_only') or pool[aid]['origin']=='new_simulation'][:50] and set(v['passing_scope_ids'])==set(scope)
assert not set(selected)&active
assert all(eligible(e['alpha']) and e['alpha']['status']=='UNSUBMITTED' for e in v['entries'].values())
new_only=v.get('new_only',False)
new_ids=set(v.get('new_ids',[]))
series={aid:cached(aid) for aid in (set(scope) if new_only else set(pool))|active}
retained,decisions,pair_cache=select_candidates(pool,scope,series,{},new_only,{},new_ids)
if new_only:
    baseline=json.loads((WORK/'baseline_expressions.json').read_text())
    expressions={expression_key(code(scope[aid])) for aid in selected}
    assert set(selected)<=new_ids and not set(selected)&baseline.keys()
    assert len(expressions)==50 and not expressions&set(baseline.values())
assert retained==v['retained']
for aid,d in decisions.items():
    assert d['result']==v['decisions'][aid]['result']
    if d['result']=='rejected_pair':
        assert d['conflicts']
        for conflict in d['conflicts']:
            winner=conflict['id']
            assert winner in retained and abs(conflict['correlation'])>.7
            assert pool[winner]['alpha']['is']['sharpe']>=pool[aid]['alpha']['is']['sharpe']
client=BrainClient(*credentials(),timeout=120);client.login()
assert set(listing(client,'ACTIVE'))==active
fresh={aid:a for aid,a in listing(client,'UNSUBMITTED',**{'is.sharpe>':'1.24999','is.fitness>':'0.99999'}).items() if eligible(a)}
assert set(fresh)==set(scope)
assert all((fresh[k]['is']['sharpe'],fresh[k]['is']['fitness'])==(scope[k]['is']['sharpe'],scope[k]['is']['fitness']) for k in scope)

names={}
for path in list((ROOT/'private').glob('**/*state.json'))+[WORK/'trials.json']:
    try: obj=json.loads(path.read_text())
    except (OSError,ValueError):continue
    if not isinstance(obj,dict):continue
    for e in obj.values():
        if isinstance(e,dict) and isinstance(e.get('alpha'),dict) and e.get('candidate'):
            names[e['alpha']['id']]=e['candidate'].get('name',e['alpha']['id'])
rows=[];max_active=0.;max_peer=0.;minimum=10**9
for aid in selected:
    e=v['entries'][aid];co=e['active_correlation'];expected={x['id']:x for x in co['comparisons']}
    assert set(expected)==active
    for other in sorted(active):
        check=pearson(series[aid],series[other],100)
        assert abs(check['correlation'])<.7 and abs(check['correlation']-expected[other]['correlation'])<1e-12
        max_active=max(max_active,abs(check['correlation']));minimum=min(minimum,check['intervals'])
        rows.append({'kind':'ACTIVE','left_id':aid,'right_id':other,'correlation':check['correlation'],'abs_correlation':abs(check['correlation']),'shared_intervals':check['intervals']})
for left,right in combinations(selected,2):
    check=pearson(series[left],series[right],100)
    assert abs(check['correlation'])<=.7
    max_peer=max(max_peer,abs(check['correlation']));minimum=min(minimum,check['intervals'])
    rows.append({'kind':'PEER','left_id':left,'right_id':right,'correlation':check['correlation'],'abs_correlation':abs(check['correlation']),'shared_intervals':check['intervals']})
assert sum(r['kind']=='PEER' for r in rows)==1225
existing_count=0
existing_high_correlation_count=0
if new_only:
    for aid in selected:
        for other in sorted(set(scope)-new_ids):
            check=pearson(series[aid],series[other],100)
            correlation=abs(check['correlation'])
            assert correlation<=.7 or scope[aid]['is']['sharpe']>=scope[other]['is']['sharpe']
            minimum=min(minimum,check['intervals'])
            rows.append({'kind':'EXISTING','left_id':aid,'right_id':other,'correlation':check['correlation'],'abs_correlation':correlation,'shared_intervals':check['intervals']})
            existing_count+=1
            existing_high_correlation_count+=correlation>.7
with (output_path(ROOT / f'FIFTY_DIVERSE_{BATCH}_PAIRWISE.csv')).open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['kind','left_id','right_id','correlation','abs_correlation','shared_intervals']);writer.writeheader();writer.writerows(rows)
with (output_path(ROOT / f'FIFTY_DIVERSE_{BATCH}_DECISIONS.csv')).open('w',encoding='utf-8-sig',newline='') as f:
    fields=['alpha_id','sharpe','fitness','decision','winner_id','winner_sharpe','correlation','abs_correlation','max_abs_active_correlation']
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
    for aid,a in scope.items():
        d=v['decisions'][aid];base={'alpha_id':aid,'sharpe':a['is']['sharpe'],'fitness':a['is']['fitness'],'decision':'selected' if aid in selected else 'retained_extra' if d['result']=='retained' else d['result']}
        if d['result'] in {'rejected_pair','rejected_existing'}:
            for c in d['conflicts']:writer.writerow({**base,'winner_id':c['id'],'winner_sharpe':c['winner_sharpe'],'correlation':c['correlation'],'abs_correlation':abs(c['correlation'])})
        else:writer.writerow({**base,'max_abs_active_correlation':d.get('max_abs_correlation',pool.get(aid,{}).get('active_correlation',{}).get('max_abs_correlation',''))})
file=output_path(ROOT / f'FIFTY_DIVERSE_{BATCH}.csv')
with file.open(encoding='utf-8-sig') as f:csv_rows=list(csv.DictReader(f));fields=list(csv_rows[0])
assert len(csv_rows)==50 and {r['alpha_id'] for r in csv_rows}==set(selected)
for row in csv_rows:row['name']=names.get(row['alpha_id'],row['name'])
with file.open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(csv_rows)
summary={'verified_at':v['verified_at'],'audited_at':now(),'count':50,'active_count':len(active),'passing_scope_count':len(scope),
         'existing_pair_count':existing_count,'existing_high_correlation_count':existing_high_correlation_count,'active_pair_count':50*len(active),'peer_pair_count':1225,'max_abs_active_correlation':max_active,
         'max_abs_peer_correlation':max_peer,'minimum_shared_intervals':minimum,
         'origins':dict(Counter(v['entries'][aid]['origin'] for aid in selected)),
         'ranges':{key:[min(scope[aid]['is'][key] for aid in selected),max(scope[aid]['is'][key] for aid in selected)] for key in ['sharpe','fitness']},
         'decisions':dict(Counter(d['result'] for d in v['decisions'].values()))}
trials=json.loads((WORK/'trials.json').read_text()) if (WORK/'trials.json').exists() else {}
summary['new_backtests_completed']=sum(bool(e.get('alpha')) for e in trials.values())
summary['new_trial_stages']=dict(Counter(e.get('stage','unknown') for e in trials.values() if e.get('stage')!='queued'))
v['audit_summary']=summary
(output_path(ROOT / f'FIFTY_DIVERSE_{BATCH}_VERIFICATION.json')).write_text(json.dumps(v,ensure_ascii=False,indent=2));save(WORK/'summary.json',summary)
report=ROOT/f'FIFTY_DIVERSE_{BATCH}.md'
report=report_path(report)
text=report.read_text()
for aid in selected:text=text.replace(f'| {aid} | {aid} |',f'| {names.get(aid,aid)} | {aid} |')
text+=rebase_links(f"\n最终核验时间（UTC）：{v['verified_at']}。独立审计已重新计算全部交付配对，并确认 ACTIVE 集合、当前回测通过候选集合及 Sharpe 排序均未变化。\n\n最终范围：{len(active)} 个 ACTIVE、{len(scope)} 个当前回测通过候选。本轮完成 {summary['new_backtests_completed']} 个新回测。交付 50 个中，{summary['origins'].get('new_simulation',0)} 个为本次新回测、{summary['origins'].get('existing_reverified',0)} 个为已有候选复核。\n\n与 ACTIVE 共 {summary['active_pair_count']} 组配对，最大绝对相关系数 {max_active:.10f} < 0.7；候选内部 1,225 组配对，最大绝对相关系数 {max_peer:.10f} ≤ 0.7。每对至少 {minimum} 个共同日区间。\n\nSharpe：{summary['ranges']['sharpe'][0]}–{summary['ranges']['sharpe'][1]}；Fitness：{summary['ranges']['fitness'][0]}–{summary['ranges']['fitness'][1]}。\n\n[全部交付配对 CSV](FIFTY_DIVERSE_{BATCH}_PAIRWISE.csv) · [全池淘汰与保留决策 CSV](FIFTY_DIVERSE_{BATCH}_DECISIONS.csv) · [完整核验证据 JSON](FIFTY_DIVERSE_{BATCH}_VERIFICATION.json)\n", ROOT, report.parent)
if new_only:
    text += (f"\n最终名单与本轮之前的回测通过候选共比较 {existing_count:,} 对。"
             f"其中 {existing_high_correlation_count:,} 对的绝对相关性超过 0.7，"
             "入选 Alpha 的 Sharpe 均不低于对应已有候选。\n")
report.write_text(text)
print(json.dumps(summary,ensure_ascii=False),flush=True)
