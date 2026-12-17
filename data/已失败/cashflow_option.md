# 现金流质量与期权信息

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry) + 0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)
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
| Sharpe | 1.39 | ≥ 1.25 | PASS |
| Fitness | 0.84 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0972 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0972 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.15 | ≥ 0.6 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0452 | 见平台检查（如有） | — |
| Turnover | 0.0972 | 见平台检查（如有） | — |
| Drawdown | 0.0449 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5KAQQ2w
- Name: 现金流质量与期权信息
- Category: Hybrid
- Tags: cashflow_option, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 单信号日PnL线性组合显示潜在分散价值；这是筛选假设，实际结果以重新回测及平台提交检查为准。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/PsXXD13M53Ka3Q18rnaPnbf
- Updated: 2026-10-15T05:56:13.784118+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
