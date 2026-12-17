"""Simulate a frozen SuperAlpha plan. Usage: python super_alpha_simulate.py PLAN [--dynamic]."""
import argparse
import fcntl
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode
from zoneinfo import ZoneInfo

from worldquant.brain_client import BrainClient, BrainError
from worldquant.correlation_filter import fetch_json
from worldquant.diverse50_common import save
from scripts.research.research_campaign import ROOT, credentials

ARCHIVE = ROOT / 'private/super_alpha_daily'


def actual_components(client, payload):
    settings = payload['settings']
    params = {key: settings[key] for key in ('instrumentType', 'region', 'delay',
                                             'selectionLimit', 'selectionHandling')}
    params.update(selection=payload['selection'], limit=100)
    path = '/simulations/super-selection?' + urlencode(params)
    ids = []
    while path:
        page = fetch_json(client, path)
        for alpha in page['results']:
            if (alpha['type'], alpha['status']) != ('REGULAR', 'ACTIVE'):
                raise ValueError('Selection returned an ineligible component')
            ids.append(alpha['id'])
        path = page.get('next')
    if len(ids) != page['count'] or len(ids) != len(set(ids)):
        raise ValueError('Incomplete or duplicate selection results')
    return sorted(ids)


def run(client, folder, plan, dynamic):
    ids = sorted(plan['component_ids'])
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Plan must contain distinct component IDs')
    payload = {'type': 'SUPER', 'settings': plan['settings'], 'selection': plan['selection'],
               'combo': plan['dynamic_combo'] if dynamic else '1'}
    if actual_components(client, payload) != ids:
        raise ValueError('Platform selection differs from the planned roster')

    filename = 'dynamic.json' if dynamic else 'equal_weight.json'
    path = folder / filename
    # Discover the original request, even when resuming after midnight.
    for prior in sorted(ARCHIVE.glob('*/' + filename)):
        state = json.loads(prior.read_text())
        saved = state['payload']
        if (sorted(state['component_ids']) == ids and saved['combo'] == payload['combo']
                and saved['settings'] == payload['settings']):
            path = prior
            break
    else:
        if path.exists():
            raise ValueError(f'A different plan already occupies {path}')
        state = {'component_ids': ids, 'payload': payload, 'stage': 'creating'}
        save(path, state)
        response = client.session.post(client._url('/simulations'), json=payload,
                                       timeout=(10, 45), allow_redirects=False)
        state['http_status'] = response.status_code
        if response.status_code == 201 and response.headers.get('Location'):
            state.update(progress_url=client._url(response.headers['Location']), stage='started')
        else:
            state.update(stage='rejected' if 400 <= response.status_code < 500 else 'unknown',
                         detail=response.text[:2000])
        save(path, state)

    if state['stage'] == 'started':
        try:
            alpha = client.wait_simulation(state['progress_url'])
        except BrainError as error:
            if str(error).startswith('回测失败'):
                state.update(stage='failed', detail=str(error))
                save(path, state)
            raise
        if alpha['type'] != 'SUPER' or not alpha.get('id'):
            raise ValueError('Unexpected simulation result')
        state.update(stage='complete', alpha=alpha)
        save(path, state)
    if state['stage'] != 'complete':
        raise RuntimeError(f"{state['stage']}: inspect {path} before another request")
    return path, state['alpha']['id']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('--dynamic', action='store_true')
    args = parser.parse_args()
    day = datetime.now(ZoneInfo('Asia/Shanghai')).date().isoformat()
    folder = ARCHIVE / day
    folder.mkdir(parents=True, exist_ok=True)
    plan = json.loads(args.plan.read_text())
    with (ARCHIVE / '.simulate.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        client = BrainClient(*credentials(), timeout=1800)
        client.login()
        if args.dynamic:
            run(client, folder, plan, False)
        path, aid = run(client, folder, plan, args.dynamic)
        print(aid, path)


if __name__ == '__main__':
    main()
