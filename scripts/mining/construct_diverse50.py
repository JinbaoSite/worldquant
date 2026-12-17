"""Propose sparse combinations with a strict correlation cap against current ACTIVE PnL."""
import argparse
import json
import os
import re
from pathlib import Path

import numpy as np

from scripts.analysis.analyze_pnl import dated_changes, load_alphas

ROOT = Path(__file__).resolve().parents[2]
BATCH=os.environ.get("WQ_RESEARCH_BATCH","20261118")


def expression(alpha):
    regular = alpha.get('regular') or {}
    return regular.get('code', '') if isinstance(regular, dict) else regular


def operators(code):
    return len(re.findall(r'\b[A-Za-z_]\w*\s*\(|[+*/-]', code))


def inventory():
    values = load_alphas()
    for path in (ROOT / 'private').glob('*_state.json'):
        for slug, entry in json.loads(path.read_text()).items():
            if isinstance(entry, dict) and entry.get('alpha'):
                values[entry['alpha']['id']] = (slug, entry['alpha'])
    snapshot = json.loads((ROOT / f'private/diverse50_{BATCH}/generation_scope.json').read_text())
    active = {a['id']: a for a in snapshot['results']}
    for aid, alpha in active.items():
        values[aid] = (values.get(aid, (aid, None))[0], alpha)
    return values, active


def pnl_path(aid):
    recent=sorted((ROOT/'private').glob(f'diverse50_*/pnl_{aid}.json'),reverse=True)
    for p in [ROOT/f'private/diverse50_{BATCH}/pnl_{aid}.json', *recent, ROOT/f'private/lowcorr50_20261117/pnl_{aid}.json', ROOT/f'private/pnl/{aid}.json']:
        if p.exists(): return p
    return ROOT/f'private/pnl/{aid}.json'

def load_pnl(aid):
    obj=json.loads(pnl_path(aid).read_text())
    return dated_changes(obj.get('payload',obj))


def build(round_id, samples=400000, count=80):
    values, active = inventory()
    source, seen = {}, set()
    existing = set()
    for aid, (slug, alpha) in values.items():
        code = expression(alpha)
        existing.add(re.sub(r'\s+', '', code))
        settings = alpha.get('settings') or {}
        metrics = alpha.get('is') or {}
        concentration = next((c.get('result') for c in metrics.get('checks', []) if c.get('name') == 'CONCENTRATED_WEIGHT'), None)
        if (metrics.get('longCount', 0) < 500 or metrics.get('shortCount', 0) < 500 or metrics.get('turnover', 1) > .7 or concentration != 'PASS'):
            continue
        key = (re.sub(r'\s+', '', code), settings.get('decay'))
        if (not code or key in seen or operators(code) > 16
                or not pnl_path(aid).exists()
                or any(settings.get(k) != v for k, v in {
                    'region': 'USA', 'universe': 'TOP3000', 'delay': 1,
                    'neutralization': 'SUBINDUSTRY'}.items())):
            continue
        source[aid] = (slug, alpha)
        seen.add(key)
    changes = {aid: load_pnl(aid)
               for aid in source.keys() | active.keys()}
    dates = sorted(set.intersection(*(set(v) for v in changes.values())))
    if len(dates) < 500:
        raise RuntimeError('共同 PnL 区间不足 500')
    series = {aid: np.array([v[d] for d in dates]) /
              float((source[aid][1] if aid in source else active[aid])['is']['bookSize'])
              for aid, v in changes.items()}
    volatility = {aid: float(v.std()) for aid, v in series.items()}
    if any(not np.isfinite(v) or v <= 0 for v in volatility.values()):
        raise RuntimeError('无效历史波动率')
    ids = sorted(source)
    official={a['id'] for a in json.loads((ROOT/f'private/diverse50_{BATCH}/active_initial.json').read_text())}
    active_ids = sorted(official) + sorted(set(active)-official)
    x = np.column_stack([series[aid] / volatility[aid] for aid in ids])
    y = np.column_stack([series[aid] / volatility[aid] for aid in active_ids])
    xc, yc = x - x.mean(0), y - y.mean(0)
    cov = xc.T @ xc / len(dates)
    cross = xc.T @ yc / len(dates)
    mean = x.mean(0)
    reference = float(np.median([volatility[aid] for aid in ids]))
    rng = np.random.default_rng(20261117 + round_id)
    kept_w, kept_s, kept_c = [], [], []
    for start in range(0, samples, 4096):
        size = min(4096, samples - start)
        w = np.zeros((size, len(ids)))
        for i in range(size):
            n = int(rng.choice([2, 3, 4, 5], p=[.1, .35, .4, .15]))
            positions = rng.choice(len(ids), n, replace=False)
            coeff = rng.choice([-.75, -.5, -.25, .25, .5, .75, 1.0], n)
            if np.all(coeff <= 0):
                coeff[0] = 1.0
            w[i, positions] = coeff / np.abs(coeff).sum()
        var = np.einsum('ij,ij->i', w @ cov, w)
        valid = var > 1e-10
        vol = np.sqrt(np.maximum(var, 1e-10))
        sharpes = np.sqrt(252) * (w @ mean) / vol
        correlations = (w @ cross) / vol[:, None]
        acceptable = valid & (sharpes >= 1.55) & (np.max(np.abs(correlations[:, :len(official)]), axis=1) < .61) & (np.max(np.abs(correlations[:, len(official):]), axis=1) < .66)
        if np.any(acceptable):
            kept_w.extend(w[acceptable])
            kept_s.extend(sharpes[acceptable])
            kept_c.extend(np.max(np.abs(correlations[acceptable]), axis=1))
        if len(kept_s) > 16000:
            indexes = np.argsort(kept_s)[-8000:]
            kept_w = [kept_w[i] for i in indexes]
            kept_s = [kept_s[i] for i in indexes]
            kept_c = [kept_c[i] for i in indexes]
        if start % (4096 * 20) == 0:
            print('SCREENED', start + size, 'ACCEPTABLE', len(kept_s), flush=True)
    chosen, candidates, diagnostics = [], [], []
    for index in np.argsort(-np.asarray(kept_s)):
        w = kept_w[index]
        vol = np.sqrt(w @ cov @ w)
        if any(abs(w @ cov @ old) / (vol * np.sqrt(old @ cov @ old)) > .78 for old in chosen):
            continue
        terms, components = [], []
        for aid, weight in zip(ids, w):
            if not weight:
                continue
            slug, alpha = source[aid]
            signal = f'group_neutralize(({expression(alpha)}),subindustry)'
            decay = alpha['settings']['decay']
            if decay:
                signal = f'ts_decay_linear({signal},{decay})'
            coefficient = float(weight * reference / volatility[aid])
            terms.append(f'({coefficient:.8f})*scale({signal})')
            components.append({'source_id': aid, 'source': slug,
                               'risk_weight': float(weight), 'gross_coefficient': coefficient})
        code = '+'.join(terms)
        if operators(code) > 64 or re.sub(r'\s+', '', code) in existing:
            continue
        slug = f'lowcorr_r{round_id}_{len(candidates) + 1:02d}'
        candidates.append({'slug': slug, 'name': f'低相关多源组合 R{round_id}-{len(candidates)+1:02d}',
                           'category': 'Hybrid', 'expression': code, 'settings': {'decay': 0},
                           'hypothesis': '对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。'})
        diagnostics.append({'slug': slug, 'estimated_sharpe': float(kept_s[index]),
                            'estimated_max_abs_active_correlation': float(np.max(np.abs((w @ cross) / vol)[:len(official)])),
                            'estimated_max_abs_reference_correlation': float(np.max(np.abs((w @ cross) / vol)[len(official):])),
                            'components': components, 'operator_bound': operators(code)})
        chosen.append(w)
        if len(candidates) == count:
            break
    path = ROOT / f'private/candidates_lowcorr_r{round_id}.json'
    if path.exists():
        raise RuntimeError('候选文件已存在，拒绝覆盖')
    path.write_text(json.dumps(candidates, ensure_ascii=False, indent=2))
    (ROOT / f'private/lowcorr_screening_r{round_id}.json').write_text(json.dumps({
        'samples': samples, 'sources': len(ids), 'active_ids': sorted(official), 'reference_ids': sorted(set(active)-official),
        'intervals': len(dates), 'date_range': [dates[0], dates[-1]],
        'candidates': diagnostics}, ensure_ascii=False, indent=2))
    print('SELECTED', len(candidates), 'ESTIMATES', [(round(r['estimated_sharpe'], 2),
          round(r['estimated_max_abs_active_correlation'], 3)) for r in diagnostics], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--round-id', type=int, required=True)
    parser.add_argument('--samples', type=int, default=400000)
    parser.add_argument('--count', type=int, default=80)
    args = parser.parse_args()
    build(args.round_id, args.samples, args.count)
