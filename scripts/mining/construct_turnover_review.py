"""Test modest smoothing of high-turnover candidates rejected on fitness."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    state = json.loads((ROOT / 'private/research_five_20261028_ten_state.json').read_text())
    rows = []
    for slug in ['diversified_sources_r180_01', 'diversified_sources_r181_03',
                 'diversified_sources_r182_01']:
        entry = state[slug]
        alpha = entry['alpha']
        assert entry['stage'] == 'rejected_metrics'
        assert alpha['is']['turnover'] > .25
        assert alpha['is']['fitness'] < 1
        rows.append({
            **entry['candidate'],
            'slug': f'turnover_review_r185_{len(rows)+1:02d}',
            'name': f'高换手组合平滑检验 R185-{len(rows)+1:02d}',
            'settings': {**entry['candidate'].get('settings', {}), 'decay': 4},
            'hypothesis': f'来源 {alpha["id"]} 的真实回测换手较高且 Fitness 不足；'
                          '检验四日线性衰减能否降低换手成本及提升 Fitness，同时观察收益衰减。'
                          '保留原表达式，独立回测并通过平台全部正式检查后才提交。',
        })
    output = ROOT / 'private/candidates_round185.json'
    if output.exists():
        assert json.loads(output.read_text()) == rows
    else:
        output.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    print(f'Generated {len(rows)} turnover research candidates')


if __name__ == '__main__':
    main()
