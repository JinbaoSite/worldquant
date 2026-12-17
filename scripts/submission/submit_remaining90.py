"""Submit the ranked remaining shortlist until ten new ACTIVE confirmations."""
from worldquant.report_paths import write_report
import json
from datetime import datetime, timezone
import scripts.backtest.backtest_only as bt
from worldquant.brain_client import BrainClient
from scripts.research.research_round import eligible

MANIFEST=bt.ROOT/'private/remaining90_submission.json'

def save_manifest(m):
    temp=MANIFEST.with_suffix('.tmp');temp.write_text(json.dumps(m,ensure_ascii=False,indent=2));temp.replace(MANIFEST)

def outputs(state,m):
    bt.rc.save(state)
    for row in m['selected']: bt.rc.report(state[row['slug']])
    bt.index(state,100);bt.organize()
    lines=['# 剩余 90 个 Alpha 顺序提交结果','','排序规则：Sharpe 降序，同分按 Fitness 降序；仅使用本次冻结的 90 个候选；新增 10 个确认 ACTIVE 后停止。','', '| 排名 | ID | Alpha | Sharpe | Fitness | 提交结果 |','|---|---|---|---|---|---|']
    for r in m['selected']:
        e=state[r['slug']];path=bt.card_path(bt.ROOT,r['slug']).relative_to(bt.ROOT).as_posix()
        result=r.get('result','待处理')
        if r.get('error','').startswith('提交被平台拒绝：'):
            body=json.loads(r['error'].split('：',1)[1])
            failures=[c for c in (body.get('is') or {}).get('checks',[]) if c.get('result')=='FAIL']
            result+='：'+'；'.join(f"{c['name']}={c.get('value','—')}（阈值 {c.get('limit','—')}）" for c in failures)
        lines.append(f"| {r['rank']} | {r['id']} | [{e['candidate']['name']}]({path}) | {r['sharpe']} | {r['fitness']} | {result} |")
    write_report(bt.ROOT/'REMAINING90_SUBMISSION_RESULTS.md', '\n'.join(lines)+'\n')

def main():
    state=json.loads(bt.rc.STATE.read_text())
    if MANIFEST.exists(): m=json.loads(MANIFEST.read_text())
    else:
        winners=sorted(bt.passed(state),key=lambda e:(-e['alpha']['is']['sharpe'],-e['alpha']['is']['fitness'],e['alpha']['id']))
        assert len(winners)==90
        m={'created_at':datetime.now(timezone.utc).isoformat(),'ranking':'sharpe desc, fitness desc, id asc','selected':[dict(rank=i,id=e['alpha']['id'],slug=e['candidate']['slug'],sharpe=e['alpha']['is']['sharpe'],fitness=e['alpha']['is']['fitness']) for i,e in enumerate(winners,1)]};save_manifest(m)
    client=BrainClient(*bt.rc.credentials(),timeout=120,submission_allowlist=[r['id'] for r in m['selected']]);client.login()
    for r in m['selected']:
        active=sum(row.get('result')=='ACTIVE' for row in m['selected'])
        pending=sum(row.get('post_started',False) and not row.get('terminal',False) for row in m['selected'])
        if active>=10: break
        if active+pending>=10 and not r.get('post_started'): break
        e=state[r['slug']]
        if r.get('terminal'): continue
        a=client.get_alpha(r['id']);e['alpha']=a
        try:
            if a['status']=='ACTIVE': pass
            elif r.get('post_started'): a=client.wait_submission(r['id'])
            else:
                if not eligible(a):
                    r.update(result='最新回测检查未通过，未发出提交',terminal=True);e.update(stage='rejected_metrics',note=r['result']);save_manifest(m);outputs(state,m);continue
                r['post_started']=True;save_manifest(m)
                e.update(stage='submitting',note='顺序提交 已开始正式提交，结果待确认',submission_started=True);bt.rc.save(state);bt.rc.report(e)
                print('SUBMIT',r['rank'],r['id'],flush=True)
                a=client.submit(r['id'])
            assert a['status']=='ACTIVE'
            e.update(alpha=a,stage='active',note='顺序提交 正式提交成功，已确认 ACTIVE')
            r.update(result='ACTIVE',terminal=True)
        except Exception as exc:
            note=str(exc);rejected=note.startswith(('提交被平台拒绝：','提交未通过：','已有失败检查'))
            e.update(stage='submission_failed' if rejected else 'submission_pending',note=note if rejected else '顺序提交 提交结果待确认：'+note)
            r.update(result='平台拒绝' if rejected else '待确认',terminal=rejected,error=note)
            try: e['alpha']=client.get_alpha(r['id'])
            except Exception: pass
            if e['alpha'].get('status')=='ACTIVE':
                e.update(stage='active',note='顺序提交 复查确认 ACTIVE');r.update(result='ACTIVE',terminal=True)
        r['updated_at']=datetime.now(timezone.utc).isoformat();save_manifest(m);outputs(state,m)
        print('RESULT',r['rank'],r['id'],r['result'],flush=True)
    # Final independent read of every selected Alpha; preserve rejection details.
    for r in m['selected']:
        if not r.get('post_started') and not r.get('terminal'): continue
        e=state[r['slug']];e['alpha']=client.get_alpha(r['id'])
        if e['alpha']['status']=='ACTIVE': e.update(stage='active',note='顺序提交 最终查询确认 ACTIVE');r.update(result='ACTIVE',terminal=True)
    m['verified_at']=datetime.now(timezone.utc).isoformat();save_manifest(m);outputs(state,m)
    print('TOTAL', {v:sum(r.get('result')==v for r in m['selected']) for v in ('ACTIVE','平台拒绝','待确认')},flush=True)

if __name__=='__main__':main()
