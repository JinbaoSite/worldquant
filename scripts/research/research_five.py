"""Research campaign: stop at a configured number of new ACTIVE Alphas."""
from worldquant.report_paths import write_report
import argparse,concurrent.futures,json
from datetime import datetime,timezone
import scripts.research.research_campaign as rc
from scripts.research.research_round import eligible
from worldquant.brain_client import BrainClient,DEFAULT_SETTINGS
from scripts.catalog.organize_alphas import main as organize,card_path

rc.STATE=rc.ROOT/'private/research_five_state.json'
REPORT=rc.ROOT/'FIVE_SUBMISSION_RESULTS.md'
TARGET=5
def active(state):return {e['alpha']['id'] for e in state.values() if (e.get('alpha') or {}).get('status')=='ACTIVE'}
def pending(state):return [e for e in state.values() if e.get('stage')=='submission_pending']
def outputs(state):
 with rc.LOCK:
  rc.save(state);organize()
 lines=[f'# 新增 {TARGET} 个正式提交研究','',f'目标：本轮新增 {TARGET} 个确认 ACTIVE，不包含此前成功提交。','',f'当前确认：{len(active(state))} / {TARGET}','','| Alpha | ID | Sharpe | Fitness | 状态 |','|---|---|---|---|---|']
 for e in state.values():
  a=e.get('alpha') or {};m=a.get('is') or {};c=e['candidate'];p=card_path(rc.ROOT,c['slug'])
  if p.exists():lines.append(f"| [{c['name']}]({p.relative_to(rc.ROOT).as_posix()}) | {a.get('id','—')} | {m.get('sharpe','—')} | {m.get('fitness','—')} | {e['stage']} |")
 write_report(REPORT, '\n'.join(lines)+'\n')
def finalize(e,state,client):
 a=e.get('alpha')
 if not a:return
 if a.get('status')=='ACTIVE': e['stage']='active'
 elif not eligible(a):e.update(stage='rejected_metrics',note='回测检查失败，未正式提交')
 elif len(active(state))>=TARGET:e.update(stage='backtest_passed',note=f'本轮{TARGET}个ACTIVE目标完成，保留回测通过结果，未正式提交')
 else:
  try:
   client.submission_allowlist=frozenset([a['id']])
   if e.get('submission_started'):a=client.wait_submission(a['id'])
   else:
    e.update(stage='submitting',submission_started=True,note='已开始正式提交，结果待确认');rc.save(state);rc.report(e)
    a=client.submit(a['id'])
   e.update(alpha=a,stage='active',note='本轮新增正式提交成功，已确认 ACTIVE')
  except Exception as exc:
   note=str(exc);rejected=note.startswith(('提交被平台拒绝：','提交未通过：','已有失败检查'))
   e.update(stage='submission_failed' if rejected else 'submission_pending',note=note if rejected else '提交结果待确认：'+note)
   try:e['alpha']=client.get_alpha(a['id'])
   except Exception:pass
   if e['alpha'].get('status')=='ACTIVE':e.update(stage='active',note='本轮复查确认 ACTIVE')
   rc.log('submit_result_detail',slug=e['candidate']['slug'],detail=note)
 rc.report(e);outputs(state);rc.log('five_progress',active=len(active(state)),slug=e['candidate']['slug'],stage=e['stage'])
def main():
 global REPORT,TARGET
 p=argparse.ArgumentParser();p.add_argument('candidates');p.add_argument('--state',default='private/research_five_state.json');p.add_argument('--report',default='FIVE_SUBMISSION_RESULTS.md');p.add_argument('--target',type=int,default=5);p.add_argument('--workers',type=int,default=3);args=p.parse_args()
 if args.target<1:p.error('--target must be positive')
 if not 1<=args.workers<=3:p.error('--workers must be between 1 and 3')
 TARGET=args.target
 rc.STATE=rc.ROOT/args.state;REPORT=rc.ROOT/args.report
 state=json.loads(rc.STATE.read_text()) if rc.STATE.exists() else {}
 creds=rc.credentials();client=BrainClient(*creds,timeout=120);client.login()
 for e in list(pending(state)):
  try:
   a=client.get_alpha(e['alpha']['id']);e['alpha']=a
   if a['status']=='ACTIVE':e.update(stage='active',note='查询确认 ACTIVE')
   else:client._request('GET',f"/alphas/{a['id']}/submit")
  except Exception as exc:
   if str(exc).startswith('提交被平台拒绝：'):e.update(stage='submission_failed',note=str(exc))
  rc.report(e)

 for c in json.loads(open(args.candidates).read()):
  if c['slug'] not in state:state[c['slug']]={'candidate':c,'settings':{**DEFAULT_SETTINGS,'decay':4,'truncation':.01,**c.get('settings',{})},'stage':'queued'}
 for e in state.values():
  if e.get('stage')=='simulation_error' and str(e.get('note','')).startswith('HTTP 429') and not e.get('progress_url') and not e.get('alpha'):
   e.update(stage='queued',note='此前创建请求被明确限流；降低并发后恢复')
 rc.save(state)
 work=iter(e for e in state.values() if e['stage'] in {'queued','simulating','simulated','backtest_passed'})
 with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
  jobs={}
  def schedule():
   if len(active(state))+len(jobs)+len(pending(state))>=TARGET:return
   e=next(work,None)
   if e is not None:jobs[pool.submit(rc.simulate,e,state,client,creds)]=e
  for _ in range(args.workers):schedule()
  while jobs:
   done,_=concurrent.futures.wait(jobs,timeout=25,return_when=concurrent.futures.FIRST_COMPLETED)
   if not done:rc.log('five_wait',active=len(active(state)),running=len(jobs))
   for f in done:jobs.pop(f);finalize(f.result(),state,client)
   for _ in range(args.workers-len(jobs)):schedule()
 outputs(state);rc.log('five_batch_done',active=len(active(state)),pending=len(pending(state)))
if __name__=='__main__':main()
