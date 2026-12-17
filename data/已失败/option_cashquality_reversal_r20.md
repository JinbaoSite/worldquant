# 期权现金盈利与多日压力

## Alpha

```
zscore(group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry))+zscore(group_rank(ts_rank(cashflow_op / equity, 126), subindustry))+zscore(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))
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
| Sharpe | 1.72 | ≥ 1.25 | PASS |
| Fitness | 1.25 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1358 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1358 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.63 | ≥ 0.74 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0721 | 见平台检查（如有） | — |
| Turnover | 0.1358 | 见平台检查（如有） | — |
| Drawdown | 0.0446 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 6XAvooJY
- Name: 期权现金盈利与多日压力
- Category: Hybrid
- Tags: option_cashquality_reversal_r20, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 减少与既有质量盈利预期组合共同的信息，检验杠杆、期权、现金流或资产效率与不同价格压力周期的互补性。所有候选重新回测，独立性由平台检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/21VkpHekD4wtaYmsLCJjzsY
- Updated: 2026-10-15T05:56:16.404711+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
