"""Resume simulations only; never submit. Target is fresh passing candidates."""
from worldquant.report_paths import write_report
import argparse
import concurrent.futures
import json
from pathlib import Path
import scripts.research.research_campaign as rc
from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.research.research_round import eligible
from scripts.catalog.organize_alphas import card_path, main as organize
from worldquant.correlation_filter import run as filter_correlations, decisions

ROOT = Path(__file__).resolve().parents[2]
rc.STATE = ROOT / 'private/backtest_only_state.json'

def passed(state):
    local = decisions(ROOT)
    return [e for e in state.values() if e.get('stage') == 'backtest_passed'
            and local.get((e.get('alpha') or {}).get('id'), {}).get('result') != 'FAIL']

def index(state, target=100):
    winners = passed(state)
    lines = ['# 回测通过且未提交的 Alpha', '', '本表仅列当前回测通过且未提交的候选；已提交或提交检查失败者移出本表，详情见 alpha.md。SELF_CORRELATION 等提交检查尚未验证，样本内筛选不代表样本外表现。', '', f'当前回测通过且未提交：{len(winners)}；历史挖掘目标：{target}。', '', '| Alpha | ID | Sharpe | Fitness |', '|---|---|---|---|']
    for e in winners:
        c,a=e['candidate'],e['alpha']; m=a['is']
        lines.append(f"| [{c['name']}]({card_path(ROOT, c['slug']).relative_to(ROOT).as_posix()}) | {a['id']} | {m['sharpe']} | {m['fitness']} |")
    write_report(ROOT/'BACKTEST_RESULTS.md', '\n'.join(lines)+'\n')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--target',type=int,default=100)
    parser.add_argument('--correlation-filter', action='store_true', help='强制通过本地 PnL Pearson 筛选后才计入未提交候选')
    parser.add_argument('--correlation-threshold', type=float, default=.7)
    parser.add_argument('--correlation-min-intervals', type=int, default=100)
    parser.add_argument('--filter-only', action='store_true', help='只筛选现有候选，不创建新回测（需 --correlation-filter）')
    args=parser.parse_args()
    if args.target < 1: parser.error('target must be positive')
    if not 0 <= args.correlation_threshold <= 1: parser.error('correlation threshold must be in [0, 1]')
    if args.correlation_min_intervals < 2: parser.error('minimum intervals must be >= 2')
    if args.filter_only and not args.correlation_filter: parser.error('--filter-only requires --correlation-filter')
    state=json.loads(rc.STATE.read_text()) if rc.STATE.exists() else {}
    candidates=[] if args.filter_only else json.loads((ROOT/'private/backtest_only_candidates.json').read_text())
    for c in candidates:
        if c['slug'] not in state:
            state[c['slug']]={'candidate':c,'settings':{**DEFAULT_SETTINGS,'decay':4,'truncation':.01,**c.get('settings',{})},'stage':'queued'}
    rc.save(state)
    creds=rc.credentials(); client=BrainClient(*creds,timeout=900); client.login()
    def screen():
        try:
            filter_correlations(ROOT, client, state, args.correlation_threshold, args.correlation_min_intervals)
        except Exception:
            for entry in state.values():
                if entry.get('stage') in {'backtest_passed', 'correlation_pending'}:
                    entry.update(stage='correlation_pending', note='本地相关性筛选待确认；查询失败或样本不足，未计入通过数量')
                    rc.report(entry)
            rc.save(state)
            index(state, args.target)
            organize()
            raise
        for entry in state.values():
            if entry.get('stage') in {'backtest_passed', 'rejected_correlation', 'active'}:
                rc.report(entry)
        rc.save(state)
        index(state, args.target)
        organize()
    if args.correlation_filter:
        screen()
    if args.filter_only:
        return
    work=iter(sorted((e for e in state.values() if e['stage'] in {'queued','simulating'}), key=lambda e: (0 if e['stage']=='simulating' else 1 if e['candidate']['slug'].startswith('bt20_economic_') else 2 if e['candidate']['slug'].startswith('bt50_four_sources_') else 3 if e['candidate']['slug'].startswith('bt100_') else 4)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        jobs={}
        def schedule():
            if len(passed(state))+len(jobs)>=args.target: return
            e=next(work,None)
            if e is not None: jobs[pool.submit(rc.simulate,e,state,client,creds)]=e
        for _ in range(3): schedule()
        while jobs:
            done,_=concurrent.futures.wait(jobs,timeout=25,return_when=concurrent.futures.FIRST_COMPLETED)
            if not done: rc.log('backtest_wait',passed=len(passed(state)),running=len(jobs))
            for f in done:
                jobs.pop(f); e=f.result()
                if e.get('alpha'):
                    ok=eligible(e['alpha'])
                    e.update(stage='backtest_passed' if ok else 'rejected_metrics',note='回测检查通过；按用户要求暂不正式提交，自相关提交检查未验证' if ok else '回测检查未通过；未正式提交')
                    rc.report(e)
                    if ok and args.correlation_filter:
                        screen()
                rc.save(state); index(state, args.target); organize()
                rc.log('backtest_count',passed=len(passed(state)),target=args.target)
            for _ in range(3-len(jobs)): schedule()
    index(state, args.target)

if __name__=='__main__': main()
