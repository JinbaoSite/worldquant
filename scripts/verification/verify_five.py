import argparse,json
from datetime import datetime,timezone
import scripts.research.research_five as f
from worldquant.brain_client import BrainClient
from scripts.catalog.organize_alphas import card_path

parser=argparse.ArgumentParser();parser.add_argument('--state',default='private/research_five_state.json');parser.add_argument('--report',default='FIVE_SUBMISSION_RESULTS.md');parser.add_argument('--target',type=int,default=5);args=parser.parse_args()
if args.target<1:parser.error('--target must be positive')
f.TARGET=args.target
f.rc.STATE=f.rc.ROOT/args.state;f.REPORT=f.rc.ROOT/args.report
s=json.loads(f.rc.STATE.read_text()); c=BrainClient(*f.rc.credentials(),timeout=60);c.login()
prior=set()
for filename in ['campaign.json','backtest_only_state.json']+[p.name for p in (f.rc.ROOT/'private').glob('research_five*state.json') if p!=f.rc.STATE]:
 for e in json.loads((f.rc.ROOT/'private'/filename).read_text()).values():
  if e.get('alpha'):prior.add(e['alpha']['id'])
records=[];pending=[]
for e in s.values():
 if e.get('stage')=='active':
  a=c.get_alpha(e['alpha']['id']);assert a['status']=='ACTIVE';assert a['id'] not in prior
  assert a['regular']['code']==e['candidate']['expression']
  e.update(alpha=a,note='本轮新增正式提交成功；最终重新查询确认 ACTIVE')
  f.rc.report(e);p=card_path(f.rc.ROOT,e['candidate']['slug']);assert p.parent.name=='已提交'
  records.append({'id':a['id'],'name':e['candidate']['name'],'sharpe':a['is']['sharpe'],'fitness':a['is']['fitness'],'status':a['status']})
 elif e.get('stage')=='submission_pending':
  a=c.get_alpha(e['alpha']['id']);e['alpha']=a
  if a['status']=='ACTIVE':
   e.update(stage='active',note='此前未决请求最终查询确认 ACTIVE');records.append({'id':a['id'],'status':'ACTIVE'})
  else:
   try:c._request('GET',f"/alphas/{a['id']}/submit")
   except Exception as exc:
    if str(exc).startswith('提交被平台拒绝：'):e.update(stage='submission_failed',note=str(exc))
   if e['stage']=='submission_pending':pending.append(a['id'])
  f.rc.report(e)
 elif e['stage']=='queued':
  e.update(stage='not_run',note=f'本轮新增{f.TARGET}个ACTIVE目标已达成，未启动此候选回测');f.rc.report(e)
unique_records = {}
for record in records:
 unique_records.setdefault(record['id'], record)
records = list(unique_records.values())
assert len(records)==f.TARGET
f.outputs(s)
audit={'verified_at':datetime.now(timezone.utc).isoformat(),'confirmed_new_active':records,'pending_excluded':pending,'new_submissions_stopped':True}
f.rc.STATE.with_name(f.rc.STATE.name.replace('_state.json','_verification.json')).write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print(json.dumps(audit,ensure_ascii=False),flush=True)
