# 期权与盈利预期组合

## Alpha

```
0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry)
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
| Sharpe | 1.9 | ≥ 1.25 | PASS |
| Fitness | 1.48 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1311 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1311 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.91 | ≥ 0.82 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0794 | 见平台检查（如有） | — |
| Turnover | 0.1311 | 见平台检查（如有） | — |
| Drawdown | 0.0473 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: gJWEmMVK
- Name: 期权与盈利预期组合
- Category: Hybrid
- Tags: option_earnings_mix, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 期权需求与盈利预期相互确认，并由平台检验自相关。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/4tQ6Kzw74pg970v1qga13T
- Updated: 2026-10-15T05:56:13.251472+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
