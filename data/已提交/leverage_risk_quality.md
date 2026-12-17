# 杠杆风险与盈利质量

## Alpha

```
0.5 * group_rank(-equity / assets, subindustry) + 0.5 * rank(ts_rank(operating_income / equity, 126))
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
| Fitness | 1.69 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0434 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0434 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.44 | ≥ 0.88 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0863 | 见平台检查（如有） | — |
| Turnover | 0.0434 | 见平台检查（如有） | — |
| Drawdown | 0.04 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5KA0xr2
- Name: 杠杆风险与盈利质量
- Category: Hybrid
- Tags: leverage_risk_quality, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 低杠杆质量与日内信号组合实测为负，检验相反的杠杆风险补偿假设；此为新的样本内假设，仍须回测、子股票池及自相关检查。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2RwHU3gXH4Wd8DrSA9yBbPu
- Updated: 2026-10-15T05:56:15.292883+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
