"""Mine 50 new, platform-verified backtests; never submit. Resume safely."""
from worldquant.report_paths import output_path, write_report
import concurrent.futures
import json
import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
import scripts.research.research_campaign as rc
from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.research.research_round import eligible
from scripts.catalog.organize_alphas import card_path, main as organize

ROOT = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--batch', default='20261112', help='研究批次 YYYYMMDD')
args = parser.parse_args()
BATCH = args.batch
if len(BATCH) != 8 or not BATCH.isdigit():
    parser.error('batch must be YYYYMMDD')
rc.STATE = ROOT/f'private/mining50_{BATCH}_state.json'
REPORT = ROOT/f'FIFTY_BACKTEST_{BATCH}.md'
TARGET = 50

def winners(state):
    return {e['alpha']['id']: e for e in state.values() if e.get('stage') == 'backtest_passed'}

def report(state):
    rows = list(winners(state).values())
    lines = ['# 本次新增 50 个 Alpha 回测研究', '', f'实际通过：{len(rows)} / {TARGET}。', '',
             '通过标准：平台六项基础检查全部 PASS，Sharpe ≥ 1.25、Fitness ≥ 1，其他检查无 FAIL/ERROR；仅允许 SELF_CORRELATION 待定。仅计本次新建且仍为 UNSUBMITTED 的不同 Alpha ID。未正式提交，未验证样本外及候选间相关性。', '',
             '| Alpha | ID | Sharpe | Fitness | Returns | Turnover | Drawdown |', '|---|---|---|---|---|---|---|']
    for e in rows:
        a=e['alpha']; m=a['is']; c=e['candidate']
        link=card_path(ROOT,c['slug']).relative_to(ROOT).as_posix()
        lines.append(f"| [{c['name']}]({link}) | {a['id']} | {m['sharpe']} | {m['fitness']} | {m['returns']} | {m['turnover']} | {m['drawdown']} |")
    write_report(REPORT, '\n'.join(lines)+'\n')

def export(state):
    rows = list(winners(state).values())
    fields = ['alpha_id', 'name', 'expression', 'settings', 'sharpe', 'fitness', 'returns', 'turnover', 'drawdown', 'status', 'checks']
    csv_path = output_path(ROOT / f'FIFTY_BACKTEST_{BATCH}.csv')
    with csv_path.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for e in rows:
            a, c = e['alpha'], e['candidate']
            writer.writerow({'alpha_id': a['id'], 'name': c['name'], 'expression': c['expression'],
                             'settings': json.dumps(a['settings'], ensure_ascii=False),
                             **{k: a['is'][k] for k in fields[4:9]}, 'status': a['status'],
                             'checks': json.dumps(a['is']['checks'], ensure_ascii=False)})
    verification = {'verified_at': datetime.now(timezone.utc).isoformat(), 'count': len(rows),
                    'alphas': [e['alpha'] for e in rows]}
    (ROOT/f'private/mining50_{BATCH}_verification.json').write_text(json.dumps(verification, ensure_ascii=False, indent=2))
    write_report(REPORT, f'\n最终重新查询核验：{len(rows)} 个；包含已有研究信号的平滑变体，不代表相互独立的策略。\n\n[完整 CSV：表达式、参数及检查结果]({csv_path.name})\n', append=True)


def main():
    import fcntl
    lock = (ROOT/'private/mining50.lock').open('w')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    state=json.loads(rc.STATE.read_text()) if rc.STATE.exists() else {}
    candidates=json.loads((ROOT/f'private/mining50_{BATCH}_candidates.json').read_text())
    creds=rc.credentials(); client=BrainClient(*creds,timeout=900); client.login()
    for c in candidates:
        if c['slug'] not in state:
            state[c['slug']]={'candidate':c,'settings':{**DEFAULT_SETTINGS,'decay':4,'truncation':.01,**c.get('settings',{})},'stage':'queued'}
    rc.save(state); report(state)
    work=iter(e for e in state.values() if e['stage'] in {'queued','simulating'})
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        jobs={}
        def schedule():
            if len(winners(state))+len(jobs)>=TARGET: return
            e=next(work,None)
            if e: jobs[pool.submit(rc.simulate,e,state,client,creds)]=e
        for _ in range(3): schedule()
        while jobs:
            done,_=concurrent.futures.wait(jobs,timeout=25,return_when=concurrent.futures.FIRST_COMPLETED)
            for f in done:
                e=jobs.pop(f); f.result()
                if e.get('alpha'):
                    a=client.get_alpha(e['alpha']['id']); e['alpha']=a
                    ok=eligible(a) and a.get('status')=='UNSUBMITTED' and a['id'] not in historical_ids
                    e.update(stage='backtest_passed' if ok else 'rejected_metrics',note='本次新增回测通过；未提交，提交相关性及样本外未验证' if ok else '未满足本次新增且回测通过要求')
                    rc.report(e)
                rc.save(state); report(state)
                print('PROGRESS',len(winners(state)), '/',TARGET,flush=True)
            for _ in range(3-len(jobs)): schedule()
    # Independently refresh every winner before declaring completion.
    for e in list(winners(state).values()):
        a=client.get_alpha(e['alpha']['id']); e['alpha']=a
        if not eligible(a) or a.get('status')!='UNSUBMITTED': e['stage']='verification_failed'
        rc.report(e)
    rc.save(state); report(state); organize(); export(state)
    print('FINAL_VERIFIED',len(winners(state)),flush=True)

historical_ids=set()
for path in (ROOT/'private').glob('*.json'):
    if path == rc.STATE: continue
    try: data=json.loads(path.read_text())
    except (ValueError,OSError): continue
    if isinstance(data,dict):
        if data.get('id'): historical_ids.add(data['id'])
        for entry in data.values():
            if isinstance(entry,dict) and isinstance(entry.get('alpha'),dict): historical_ids.add(entry['alpha'].get('id'))
if __name__=='__main__': main()
