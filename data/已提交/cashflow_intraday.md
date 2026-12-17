# 现金流质量与日内反转

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry) + 0.5 * rank(-(close / open - 1))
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
| Sharpe | 1.83 | ≥ 1.25 | PASS |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1554 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1554 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.91 | ≥ 0.79 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0662 | 见平台检查（如有） | — |
| Turnover | 0.1554 | 见平台检查（如有） | — |
| Drawdown | 0.0395 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3m59d
- Name: 现金流质量与日内反转
- Category: Hybrid
- Tags: cashflow_intraday, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 单信号日PnL线性组合显示潜在分散价值；这是筛选假设，实际结果以重新回测及平台提交检查为准。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/4CzFrLdD7575aKCFxPsorkl
- Updated: 2026-10-15T05:56:13.783907+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
