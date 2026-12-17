# 期权信息与盈利质量组合

## Alpha

```
0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * group_rank(ts_rank(operating_income / equity, 126), subindustry)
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
| Sharpe | 2.03 | ≥ 1.25 | PASS |
| Fitness | 1.47 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0958 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0958 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.93 | ≥ 0.88 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0656 | 见平台检查（如有） | — |
| Turnover | 0.0958 | 见平台检查（如有） | — |
| Drawdown | 0.0312 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: VkdgXXa0
- Name: 期权信息与盈利质量组合
- Category: Hybrid
- Tags: option_quality_mix, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 用盈利质量补足期权信号的子股票池弱点，组合不同信息来源。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/4ckE6mfjM4KEa4TJeCnruoQ
- Updated: 2026-10-15T05:56:13.071128+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
