# 保守资产扩张

## Alpha

```
group_rank(-ts_delta(assets, 252) / ts_delay(assets, 252), subindustry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 0.29 | ≥ 1.25 | FAIL |
| Fitness | 0.1 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0279 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0279 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.2 | ≥ 0.13 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.016 | 见平台检查（如有） | — |
| Turnover | 0.0279 | 见平台检查（如有） | — |
| Drawdown | 0.1445 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: gJWEmeaM
- Name: 保守资产扩张
- Category: Fundamental
- Tags: asset_growth_conservative, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 避免过快资产扩张，检验投资效应。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/DCCN9C24Mua7zOZPJStOG
- Updated: 2026-10-15T05:56:13.251843+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
