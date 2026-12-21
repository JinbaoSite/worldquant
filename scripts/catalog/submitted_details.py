"""Import only public research fields from an ID-keyed BRAIN ACTIVE snapshot."""
import argparse
import json
from pathlib import Path

from scripts.catalog.research_inventory import ID, METRICS

PARAMETERS = ('region', 'universe', 'instrumentType', 'delay', 'decay', 'neutralization',
              'truncation', 'pasteurization', 'unitHandling', 'nanHandling', 'maxTrade',
              'maxPosition', 'language', 'simulationMode', 'visualization', 'startDate',
              'endDate', 'testPeriod', 'selectionLimit', 'selectionHandling', 'componentActivation')
RESULTS = (*METRICS, 'margin', 'longCount', 'shortCount', 'pnl', 'bookSize',
           'selfCorrelation', 'prodCorrelation', 'startDate')


def validate(aid, detail):
    keys = {'REGULAR': {'regular'}, 'SUPER': {'selection', 'combo'}}
    code = detail.get('code', {})
    if not (ID.fullmatch(aid) and detail.get('submitted') and detail.get('description', '').strip()
            and set(code) == keys.get(detail.get('type')) and all(v.strip() for v in code.values())
            and all(detail.get('settings', {}).get(k) is not None
                    for k in ('region', 'universe', 'delay', 'decay', 'neutralization', 'truncation'))
            and all(detail.get('results', {}).get(k) is not None for k in METRICS)):
        raise ValueError(f'{aid} 缺少完整的提交记录，请先更新 data/submitted_details.json')


def extract(alpha, description):
    aid = alpha['id']
    if alpha['status'] != 'ACTIVE':
        raise ValueError(f'{aid} 未确认提交成功')
    parts = ('regular',) if alpha['type'] == 'REGULAR' else ('selection', 'combo')
    metrics = alpha['is']
    detail = dict(
        type=alpha['type'], submitted=alpha['dateSubmitted'], description=description,
        original={k: alpha[k]['description'] for k in parts if alpha[k].get('description')},
        code={k: alpha[k]['code'] for k in parts},
        labels=[c['name'] for c in alpha.get('classifications') or []] + (alpha.get('tags') or []),
        settings={k: alpha['settings'][k] for k in PARAMETERS if k in alpha['settings']},
        results={k: metrics[k] for k in RESULTS if k in metrics},
        checks=[{k: c[k] for k in ('name', 'result', 'value', 'limit')
                 if isinstance(c.get(k), (int, float, str))} for c in metrics.get('checks', [])],
    )
    validate(aid, detail)
    return detail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path, help='本地 ACTIVE 快照，按 Alpha ID 索引')
    parser.add_argument('descriptions', type=Path, help='按 Alpha ID 索引的中文说明 JSON')
    args = parser.parse_args()
    target = Path(__file__).resolve().parents[2]/'data/submitted_details.json'
    records = json.loads(target.read_text()) if target.exists() else {}
    notes = json.loads(args.descriptions.read_text())
    for aid, alpha in json.loads(args.snapshot.read_text()).items():
        if alpha['id'] != aid:
            raise ValueError(aid)
        records[aid] = extract(alpha, notes[aid])
    lines = [f'"{aid}":' + json.dumps(records[aid], ensure_ascii=False, separators=(',', ':'))
             for aid in sorted(records)]
    target.write_text('{\n' + ',\n'.join(lines) + '\n}\n')


if __name__ == '__main__':
    main()
