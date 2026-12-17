# 现金流估值与日内反转

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry) + 0.5 * rank(-(close / open - 1))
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
| Sharpe | 1.87 | ≥ 1.25 | PASS |
| Fitness | 1.36 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1907 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1907 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.44 | ≥ 0.81 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1013 | 见平台检查（如有） | — |
| Turnover | 0.1907 | 见平台检查（如有） | — |
| Drawdown | 0.0674 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEoleg
- Name: 现金流估值与日内反转
- Category: Hybrid
- Tags: cashflow_value_intraday, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 单信号日PnL线性组合显示潜在分散价值；这是筛选假设，实际结果以重新回测及平台提交检查为准。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/GvFuH7124Oq8B1zVTqHvCv
- Updated: 2026-10-15T05:56:13.581479+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
