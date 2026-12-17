"""Propose transparent factor combinations using IS PnL; never substitutes for simulation."""
import argparse
import itertools
import json
import re
from pathlib import Path
import numpy as np
from scripts.analysis.analyze_pnl import load_alphas, dated_changes
from scripts.research.research_campaign import ROOT


def combination_signature(components):
    """Ignore a common positive scale factor when comparing source allocations."""
    total = sum(abs(c['risk_weight']) for c in components)
    return tuple(sorted((c['source_id'], round(c['risk_weight']/total, 7))
                        for c in components if c['risk_weight']))


def executed_signatures():
    executed = set()
    for path in (ROOT/'private').glob('*.json'):
        content = json.loads(path.read_text())
        if isinstance(content, dict):
            for entry in content.values():
                if isinstance(entry, dict) and (entry.get('alpha') or entry.get('progress_url')):
                    executed.add(entry.get('candidate', {}).get('slug'))
    return {combination_signature(c['components'])
            for path in (ROOT/'private').glob('combination_screening_r*.json')
            for c in json.loads(path.read_text()).get('candidates', [])
            if c['slug'] in executed}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--round-id', type=int, default=23)
    parser.add_argument('--min-estimated-sharpe', type=float, default=2.0)
    parser.add_argument('--extended-sources', action='store_true',
                        help='Include additional horizon, profitability and risk signals')
    parser.add_argument('--alternative-sources', action='store_true',
                        help='Rotate in additional quality, leverage and horizon signals')
    parser.add_argument('--quality-sources', action='store_true',
                        help='Rotate in quality horizons, balance-sheet and option interactions')
    args = parser.parse_args()
    if args.round_id <= 0:
        parser.error('--round-id must be positive')
    state_path = ROOT/'private/campaign.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if any(slug.startswith(f'diversified_sources_r{args.round_id}_') for slug in state):
        raise RuntimeError('This research round already has recorded candidates; choose a new --round-id')
    all_a = load_alphas()
    existing_signatures = executed_signatures()
    existing_expressions={a.get('regular',{}).get('code','') for _,a in all_a.values() if isinstance(a.get('regular'),dict)}
    byname = {name: (aid, a) for aid, (name, a) in all_a.items()}
    names = ['quality_global_rank', 'earnings_yield_trend_126', 'leverage_crosssection',
             'option_call_put_spread', 'cashflow_enterprise_value', 'cashflow_equity_trend',
             'intraday_reversal10', 'vwap_close_reversal', 'YPxGkLzv', 'asset_turnover_intraday_r11',
             'cash_enterprise_zscore_r21', 'cash_market_zscore_r21', 'forecast_cash_zscore_r21',
             'short_squeeze_quality_r17', 'put_position_risk_intraday_r17',
             'analyst_cashflow_yield', 'range_normalized_intraday',
             'bt20_book_cap_change_r25', 'profitability_trend_126',
             'analyst_fcf_yield', 'bt20_operating_cap_change_r25',
             'profit_assets_trend', 'bt20_ebitda_enterprise_change_r25',
             'put_flow_intraday_r18', 'innovation_intraday_r18',
             'goodwill_intraday_r18', 'volume_shock_daily_reversal',
             'relative_5d_volume_reversal', 'put_flow_quality_r18']
    if args.extended_sources:
        names += ['horizon_efficiency_fundamental_r16',
                  'horizon_cash_fundamental_r16', 'horizon_option_fundamental_r16',
                  'net_intraday_diversification_r16', 'quality_earnings_annual',
                  'leverage_quality_vol_group_r19']
    if args.alternative_sources:
        names = [n for n in names if n not in {
            'goodwill_intraday_r18', 'innovation_intraday_r18',
            'volume_shock_daily_reversal', 'put_flow_quality_r18',
            'bt20_ebitda_enterprise_change_r25', 'profit_assets_trend'}]
        names += ['quality_zscore_intraday_r19', 'quality_63_intraday_r19',
                  'leverage_liquidity_neutral_r12', 'net_roe_intraday',
                  'liability_ratio_intraday_r11', 'horizon_option_efficiency_r16']
    if args.quality_sources:
        names = [n for n in names if n not in {
            'goodwill_intraday_r18', 'innovation_intraday_r18',
            'volume_shock_daily_reversal', 'put_flow_quality_r18',
            'bt20_ebitda_enterprise_change_r25', 'profit_assets_trend'}]
        names += ['quality_252_leverage_intraday_r19', 'quality_liquidity_neutral_r12',
                  'quality_range_cashflow', 'leverage_quality_earnings_r11',
                  'leverage_option_reversal_r20', 'quality_earnings_option_intraday']
    selected = {n: byname[n] for n in names}
    for n, (_, a) in selected.items():
        settings = a['settings']
        if any(settings.get(k) != v for k,v in {'region':'USA','universe':'TOP3000','delay':1,'neutralization':'SUBINDUSTRY'}.items()):
            raise RuntimeError(f'Incompatible source settings: {n}')
    active = {n: (aid,a) for aid,(n,a) in all_a.items() if a.get('status') == 'ACTIVE'}
    series = {}
    for n,(aid,a) in {**selected, **active}.items():
        p = ROOT/'private/pnl'/f'{aid}.json'
        if p.exists():
            series[n] = dated_changes(json.loads(p.read_text()))
    missing = (set(selected) | set(active)) - set(series)
    if missing:
        raise RuntimeError(f'Missing source PnL: {missing}')
    dates = sorted(set.intersection(*(set(v) for v in series.values())))
    if len(dates)<500:
        raise RuntimeError('Insufficient common daily intervals')
    definitions = {**selected, **active}
    values = {n: np.array([s[d] for d in dates]) / float(definitions[n][1]['is']['bookSize']) for n,s in series.items()}
    raw_volatility = {n: float(v.std()) for n,v in values.items()}
    reference_volatility = float(np.median([raw_volatility[n] for n in names]))
    values = {n: v / raw_volatility[n] for n,v in values.items()}
    x = np.column_stack([values[n] for n in names])
    active_names = [n for n in active if n in values]
    y = np.column_stack([values[n] for n in active_names])
    cov = np.cov(x, rowvar=False, ddof=0)
    cross = (x-x.mean(0)).T @ (y-y.mean(0)) / len(dates)
    active_sharpes = np.array([active[n][1]['is']['sharpe'] for n in active_names])
    patterns = {3: [(1,1,1), (1,1,-.5), (1,.5,.5), (1,1,.5)],
                4: [(1,1,1,1), (1,1,1,-.5), (1,1,1,-1), (1,1,-.5,-.5), (1,1,.5,.5)],
                5: [(1,1,1,1,1), (1,1,1,1,-.5)], 6: [(1,1,1,1,1,1)]}
    def weight_rows():
        for count, templates in patterns.items():
            for indexes in itertools.combinations(range(len(names)), count):
                for template in templates:
                    for coeff in sorted(set(itertools.permutations(template))):
                        row = np.zeros(len(names)); row[list(indexes)] = coeff
                        yield row / np.abs(row).sum()

    # Score in bounded batches.  The former all-at-once matrix can exceed the
    # CloudInk worker memory limit as the source list grows.
    batch_size, keep = 20_000, 20_000
    batch, screened = [], 0
    best_w = np.empty((0, len(names)))
    best_sharpes = np.empty(0)
    best_correlations = np.empty((0, len(active_names)))
    def score(rows):
        nonlocal best_w, best_sharpes, best_correlations, screened
        w = np.asarray(rows); screened += len(w)
        vol = np.sqrt(np.einsum('ij,jk,ik->i', w, cov, w))
        sharpes = np.sqrt(252) * (w @ x.mean(0)) / vol
        correlations = (w @ cross) / vol[:, None]
        acceptable = (sharpes >= args.min_estimated_sharpe) & np.all(
            (np.abs(correlations) < .65) |
            (sharpes[:, None] >= 1.2 * active_sharpes[None, :]), axis=1)
        if not np.any(acceptable):
            return
        best_w = np.concatenate((best_w, w[acceptable]))
        best_sharpes = np.concatenate((best_sharpes, sharpes[acceptable]))
        best_correlations = np.concatenate((best_correlations, correlations[acceptable]))
        if len(best_sharpes) > keep:
            top = np.argpartition(best_sharpes, -keep)[-keep:]
            best_w, best_sharpes, best_correlations = best_w[top], best_sharpes[top], best_correlations[top]
    for row in weight_rows():
        batch.append(row)
        if len(batch) == batch_size:
            score(batch); batch = []
    if batch:
        score(batch)
    order = np.argsort(-best_sharpes)
    w, sharpes, correlations = best_w[order], best_sharpes[order], best_correlations[order]
    vol = np.sqrt(np.einsum('ij,jk,ik->i', w, cov, w))
    indexes = range(len(w))
    chosen = []; rows = []; diagnostics = []
    for idx in indexes:
        signature = combination_signature([
            {'source_id': selected[n][0], 'risk_weight': float(weight)}
            for n, weight in zip(names, w[idx]) if weight])
        if signature in existing_signatures:
            continue
        if any(abs(w[idx] @ cov @ w[j])/(vol[idx]*vol[j]) > .65 for j in chosen):
            continue
        chosen.append(idx)
        terms = []; components = []
        for n,weight in zip(names,w[idx]):
            if not weight:
                continue
            aid,a = selected[n]
            regular = a['regular']; expr = regular['code'] if isinstance(regular,dict) else regular
            decay = a['settings']['decay']
            signal = f'group_neutralize(({expr}),subindustry)'
            if decay:
                signal = f'ts_decay_linear({signal},{decay})'
            gross_coefficient = weight * reference_volatility / raw_volatility[n]
            terms.append(f'({gross_coefficient:.8f})*scale({signal})')
            components.append({'source': n, 'source_id': aid, 'risk_weight': float(weight), 'gross_coefficient':float(gross_coefficient)})
        expression = '+'.join(terms)
        # Conservative upper bound: count calls plus arithmetic symbols,
        # including unary signs. BRAIN caps expressions at 64 operators.
        operator_bound = len(re.findall(r'\b[A-Za-z_]\w*\s*\(|[+*/-]', expression))
        if operator_bound > 64 or expression in existing_expressions:
            chosen.pop()
            continue
        slug = f'diversified_sources_r{args.round_id}_{len(rows)+1:02d}'
        rows.append({'slug':slug, 'name':f'多源风险分散组合 R{args.round_id}-{len(rows)+1:02d}', 'category':'Hybrid',
                     'expression':'+'.join(terms), 'settings':{'decay':0},
                     'hypothesis':'组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。'})
        diagnostics.append({'slug':slug,'components':components,'estimated_is_sharpe':float(sharpes[idx]),
                            'max_abs_active_correlation':float(np.max(np.abs(correlations[idx]))),
                            'note':'Historical PnL screening only; signal normalization and execution can change realized results.'})
        if len(rows)>=12:
            break
    (ROOT/f'private/candidates_round{args.round_id}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    (ROOT/'private/combination_screening.json').write_text(json.dumps({'intervals':len(dates),'date_range':[dates[0][0],dates[-1][1]],'active_ids_considered':[active[n][0] for n in active_names],'combinations_screened':screened,'candidates':diagnostics},ensure_ascii=False,indent=2))
    (ROOT/f'private/combination_screening_r{args.round_id}.json').write_text((ROOT/'private/combination_screening.json').read_text())
    print(json.dumps({'screened':len(w),'selected':len(rows),'estimated_sharpes':[round(d['estimated_is_sharpe'],2) for d in diagnostics]}))


if __name__ == '__main__':
    main()
