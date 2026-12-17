# 多源风险分散组合 11

## Alpha

```
(-0.12249843)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.21917381)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.20894506)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.22222222)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(0.24552950)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 0 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.22 | ≥ 1.25 | PASS |
| Fitness | 1.82 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.167 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.167 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.84 | ≥ 0.96 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1117 | 见平台检查（如有） | — |
| Turnover | 0.167 | 见平台检查（如有） | — |
| Drawdown | 0.0445 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1QM2YlR
- Name: 多源风险分散组合 11
- Category: Hybrid
- Tags: diversified_sources_r26_11, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/4FYfPSf7L4Rp8WjqBk8qzE4
- Updated: 2026-10-15T06:04:54.326459+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
