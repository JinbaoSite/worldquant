# 高流动性盈利预期组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP1000 |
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
| Sharpe | 2.19 | ≥ 1.25 | PASS |
| Fitness | 1.78 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1392 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1392 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.5 | ≥ 1.16 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0923 | 见平台检查（如有） | — |
| Turnover | 0.1392 | 见平台检查（如有） | — |
| Drawdown | 0.0318 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA10xm5J
- Name: 高流动性盈利预期组合
- Category: Hybrid
- Tags: quality_earnings_top1000, USA, TOP1000, delay1
- Status: ACTIVE
- Research hypothesis: 在账户允许的较高流动性股票池重新检验盈利与价格信息的适用性；独立回测并遵守平台自相关检查，不假定换股票池即可提交。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1549gk46F4Q09gNlxMcWhfZ
- Updated: 2026-10-15T05:56:14.711459+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
