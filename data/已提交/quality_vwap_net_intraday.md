# 盈利质量与净日内均价压力

## Alpha

```
0.5 * group_rank(ts_rank(operating_income / equity, 126), subindustry) + 0.5 * rank((vwap - close) / vwap) - 0.2 * rank(-(close / open - 1))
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
| Sharpe | 1.94 | ≥ 1.25 | PASS |
| Fitness | 1.25 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1376 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1376 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.43 | ≥ 0.84 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0571 | 见平台检查（如有） | — |
| Turnover | 0.1376 | 见平台检查（如有） | — |
| Drawdown | 0.0283 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjPZd8GW
- Name: 盈利质量与净日内均价压力
- Category: Hybrid
- Tags: quality_vwap_net_intraday, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 原均价质量组合自相关0.7512；扣除部分日内整体回落暴露，检验均价相对位置的增量信息。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/KrKaJgB358AaU5ou6WymY9
- Updated: 2026-10-15T05:56:14.160492+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
