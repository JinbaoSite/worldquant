# 盈利均价与现金流分散组合

## Alpha

```
0.4 * group_rank(ts_rank(operating_income / equity, 126), subindustry) + 0.4 * rank((vwap - close) / vwap) + 0.2 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.45 | ≥ 1.25 | PASS |
| Fitness | 1.76 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1537 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1537 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.63 | ≥ 1.06 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0796 | 见平台检查（如有） | — |
| Turnover | 0.1537 | 见平台检查（如有） | — |
| Drawdown | 0.0286 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: e76orVeM
- Name: 盈利均价与现金流分散组合
- Category: Hybrid
- Tags: quality_vwap_cash_diversify, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 加入与已有组合日PnL相关较低的现金流质量，降低共同价格压力暴露。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1cfJuTgLG4FScnj14F6tparM
- Updated: 2026-10-15T05:56:14.363049+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
