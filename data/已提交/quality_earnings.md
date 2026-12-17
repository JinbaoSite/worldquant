# 盈利质量与预期估值组合

## Alpha

```
0.5 * group_rank(ts_rank(operating_income / equity, 126), subindustry) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry)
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
| Sharpe | 2.14 | ≥ 1.25 | PASS |
| Fitness | 1.66 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1222 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1222 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.84 | ≥ 0.93 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0756 | 见平台检查（如有） | — |
| Turnover | 0.1222 | 见平台检查（如有） | — |
| Drawdown | 0.0363 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: VkdgO6b0
- Name: 盈利质量与预期估值组合
- Category: Hybrid
- Tags: quality_earnings, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 根据单信号按日期对齐的日PnL分析，组合不同信息来源；实际组合必须重新回测并通过平台自相关检查。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2kiolh6Hj4Ix8DN1d0EItMso
- Updated: 2026-10-15T05:56:13.415568+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
