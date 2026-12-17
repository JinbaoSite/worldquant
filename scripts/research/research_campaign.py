"""Resumable research campaign. Bounded simulation workers; serialized submissions."""
import argparse
import concurrent.futures
import json
import math
import os
import shlex
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

from worldquant.brain_client import BrainClient, DEFAULT_SETTINGS
from scripts.research.research_round import ROOT, render, eligible

STATE = ROOT / 'private/campaign.json'
LOCK = threading.RLock()


def credentials():
    for line in (ROOT / '.env').read_text().splitlines():
        key, sep, value = line.partition('=')
        if sep and key.strip() in {'WQ_BRAIN_USERNAME', 'WQ_BRAIN_PASSWORD'}:
            os.environ.setdefault(key.strip(), shlex.split(value)[0])
    return os.environ['WQ_BRAIN_USERNAME'], os.environ['WQ_BRAIN_PASSWORD']


def save(state):
    with LOCK:
        temp = STATE.with_suffix('.tmp')
        temp.write_text(json.dumps(state, ensure_ascii=False, indent=2))
        temp.replace(STATE)


def report(entry):
    c = entry['candidate']
    alpha = entry.get('alpha')
    if not alpha and entry.get('stage') == 'not_run':
        alpha = {'status': 'NOT_RUN'}
    with LOCK:
        render((c['slug'], c['name'], c['category'], c['expression'], entry['settings']['decay'], c['hypothesis']),
               entry['settings'], alpha, entry.get('note', '等待回测'), entry.get('progress_url', ''))


def log(message, **kwargs):
    item = {'time': datetime.now(timezone.utc).isoformat(), 'event': message, **kwargs}
    with LOCK:
        with (ROOT / 'private/campaign_events.jsonl').open('a') as f:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    displayed = dict(item)
    detail = displayed.get('detail', '')
    if detail.startswith('提交被平台拒绝：'):
        try:
            body = json.loads(detail.split('：', 1)[1])
            displayed['detail'] = [c for c in (body.get('is') or {}).get('checks', []) if c.get('result') == 'FAIL']
        except ValueError:
            displayed['detail'] = detail[:600]
    print(json.dumps(displayed, ensure_ascii=False), flush=True)


def active_ids(state):
    ids = set()
    for filename in ['earnings_yield_trend_126', 'quality_intraday_reversal']:
        p = ROOT / 'private' / (filename + '.json')
        if p.exists():
            a = json.loads(p.read_text())
            if a.get('status') == 'ACTIVE':
                ids.add(a['id'])
    for entry in state.values():
        a = entry.get('alpha') or {}
        if a.get('status') == 'ACTIVE':
            ids.add(a['id'])
    return ids


def submission_cooldown_remaining():
    path = ROOT / 'private/submission_gate.json'
    if not path.exists():
        return 0
    return max(0, json.loads(path.read_text()).get('not_before', 0) - time.time())


def throttle_submissions(detail):
    path = ROOT / 'private/submission_gate.json'
    old = json.loads(path.read_text()) if path.exists() else {}
    failures = old.get('failures', 0) + 1
    delay = min(1800, 300 * 2 ** min(failures - 1, 3))
    path.write_text(json.dumps({'failures': failures, 'not_before': time.time() + delay,
                                'reason': detail, 'cooldown_seconds': delay}, ensure_ascii=False, indent=2))
    log('submission_cooldown', seconds=delay, detail=detail)


def pending_ids(state):
    return {e['alpha']['id'] for e in state.values()
            if e.get('stage') in {'submission_pending', 'submitting'}
            and e.get('alpha') and e['alpha'].get('status') != 'ACTIVE'}


def refresh_pending(state, client):
    for e in state.values():
        if e.get('stage') != 'submission_pending' or not e.get('alpha'):
            continue
        try:
            a = client.get_alpha(e['alpha']['id'])
            if a.get('status') == 'ACTIVE':
                e.update(alpha=a, stage='active', note='恢复查询确认 ACTIVE')
                report(e)
                log('ACTIVE_recovered', slug=e['candidate']['slug'], alpha_id=a['id'])
            else:
                client._request('GET', f"/alphas/{a['id']}/submit")
        except Exception as exc:
            if str(exc).startswith('提交被平台拒绝：'):
                e.update(stage='submission_failed', note=str(exc))
                report(e)
                log('submission_rejected_recovered', slug=e['candidate']['slug'], detail=str(exc))
    save(state)


def simulate(entry, state, master, creds):
    slug = entry['candidate']['slug']
    def event(record):
        if record.get('progress_url'):
            entry['progress_url'] = record['progress_url']
            entry['stage'] = 'simulating'
            save(state)
            report(entry)
            log('simulation_created', slug=slug, progress_url=record['progress_url'])
    c = BrainClient(*creds, timeout=900, event=event)
    c.session.cookies.update(master.session.cookies)
    c.session.headers.update(master.session.headers)
    try:
        if entry.get('alpha'):
            return entry
        if entry.get('progress_url'):
            a = c.wait_simulation(entry['progress_url'])
        else:
            entry['stage'] = 'creating'
            save(state)
            a = c.simulate(entry['candidate']['expression'], entry['settings'])
        entry.update(alpha=a, stage='simulated', note='回测完成，等待资格检查')
        m = a.get('is') or {}
        log('metrics', slug=slug, alpha_id=a.get('id'), sharpe=m.get('sharpe'), fitness=m.get('fitness'),
            turnover=m.get('turnover'), failures=[x['name'] for x in m.get('checks', []) if x.get('result')=='FAIL'])
    except Exception as exc:
        entry.update(stage='simulation_error', note=str(exc))
        log('simulation_error', slug=slug, detail=str(exc))
    save(state)
    report(entry)
    return entry


def finalize(entry, state, client, target):
    a = entry.get('alpha')
    if not a:
        return
    refresh_pending(state, client)
    if a.get('status') == 'ACTIVE':
        entry.update(stage='active', note='正式提交成功，已确认 ACTIVE')
    elif len(active_ids(state)) >= target:
        entry.update(stage='not_submitted', note='目标已完成，停止继续提交')
    elif len(active_ids(state)) + len(pending_ids(state)) >= target and entry['stage'] not in {'submitting', 'submission_pending'}:
        entry.update(stage='not_submitted', note='待确认提交已占用剩余目标名额，保留此候选等待核查')
    elif eligible(a) and submission_cooldown_remaining() > 0:
        entry.update(stage='awaiting_submission_capacity', note='提交接口限流冷却中，回测达标，等待恢复后正式提交')
    elif eligible(a):
        original_event = client.event
        def submission_event(record):
            if record.get('event') == 'submission_accepted':
                entry['submission_accepted'] = True
                save(state)
            original_event(record)
        client.event = submission_event
        try:
            # Submission must be serialized: self-correlation should see previous ACTIVEs.
            if entry.get('submission_started'):
                fresh = client.get_alpha(a['id'])
                if fresh.get('status') == 'ACTIVE':
                    a = fresh
                else:
                    a = client.wait_submission(a['id'])
            else:
                entry.update(stage='submitting', note='回测检查通过，正在正式提交', submission_started=True)
                save(state)
                report(entry)
                log('submit_started', slug=entry['candidate']['slug'], alpha_id=a['id'])
                a = client.submit(a['id'])
            entry.update(alpha=a, stage='active', note='正式提交成功，已确认 ACTIVE')
            (ROOT / 'private/submission_gate.json').unlink(missing_ok=True)
            log('ACTIVE', slug=entry['candidate']['slug'], alpha_id=a['id'], total=len(active_ids(state)))
        except Exception as exc:
            entry.update(stage='submission_failed', note=str(exc))
            if '超时' in str(exc) or '服务端是否接受未知' in str(exc) or str(exc).startswith('HTTP 5'):
                entry['stage'] = 'submission_pending'
            if str(exc).startswith('HTTP 429'):
                throttle_submissions(str(exc))
                if entry.get('submission_accepted'):
                    entry['stage'] = 'submission_pending'
                else:
                    entry['stage'] = 'awaiting_submission_capacity'
                    entry.pop('submission_started', None)
            try:
                entry['alpha'] = client.get_alpha(a['id'])
                if entry['alpha'].get('status') == 'ACTIVE':
                    entry.update(stage='active', note='复查确认 ACTIVE')
            except Exception:
                pass
            log('submission_failed', slug=entry['candidate']['slug'], detail=str(exc))
        finally:
            client.event = original_event
    else:
        entry.update(stage='rejected_metrics', note='回测未达到提交条件，未提交')
    save(state)
    report(entry)


def drain_ready(state, client, target):
    if submission_cooldown_remaining() > 0 or len(active_ids(state)) + len(pending_ids(state)) >= target:
        return False
    entry = next((e for e in state.values() if e.get('stage') == 'awaiting_submission_capacity'), None)
    if entry is None:
        return False
    finalize(entry, state, client, target)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('candidates', help='JSON list of candidate definitions')
    parser.add_argument('--target', type=int, default=15)
    parser.add_argument('--workers', type=int, choices=[1, 2, 3], default=2)
    parser.add_argument('--submission-timeout', type=float, default=120, help='等待提交检查的秒数；超时后保留请求状态供恢复')
    args = parser.parse_args()
    if not math.isfinite(args.submission_timeout) or args.submission_timeout <= 0:
        parser.error("--submission-timeout 必须为有限正数")
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'private').mkdir(exist_ok=True)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    creds = credentials()
    client = BrainClient(*creds, timeout=args.submission_timeout)
    client.login()
    log('login_ok', tracked_active=len(active_ids(state)))
    work = []
    for c in json.loads(Path(args.candidates).read_text()):
        slug = c['slug']
        if slug not in state:
            state[slug] = {'candidate': c, 'settings': {**DEFAULT_SETTINGS, 'decay': 4, 'truncation': 0.01, **c.get('settings', {})}, 'stage': 'queued'}
        e = state[slug]
        if e['stage'] in {'active', 'rejected_metrics', 'submission_failed', 'simulation_error', 'not_submitted', 'submission_pending'}:
            continue
        if e['stage'] == 'creating' and not e.get('progress_url'):
            e.update(stage='simulation_error', note='创建请求结果未知，须先在 BRAIN 核查，禁止自动重复创建')
            report(e)
            continue
        report(e)
        work.append(e)
    save(state)
    # Do not enqueue new work after target; submissions remain serialized.
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        pending = {}
        iterator = iter(work)
        def schedule():
            if len(active_ids(state)) >= args.target:
                return
            e = next(iterator, None)
            if e is not None:
                pending[pool.submit(simulate, e, state, client, creds)] = e
        for _ in range(args.workers):
            schedule()
        while pending:
            done, _ = concurrent.futures.wait(pending, timeout=25, return_when=concurrent.futures.FIRST_COMPLETED)
            if not done:
                log('waiting', tasks=[e['candidate']['slug'] for e in pending.values()], active=len(active_ids(state)))
            for future in done:
                pending.pop(future)
                finalize(future.result(), state, client, args.target)
                schedule()
                drain_ready(state, client, args.target)
    while drain_ready(state, client, args.target):
        pass
    log('batch_complete', active=len(active_ids(state)), target=args.target)


if __name__ == '__main__':
    main()
