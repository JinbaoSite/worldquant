# 多源风险分散组合 R101-03

## Alpha

```
(0.24657054)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.33637507)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.25000000)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.28190578)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))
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
| Sharpe | 1.82 | ≥ 1.25 | PASS |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1387 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1387 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.64 | ≥ 0.79 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0589 | 见平台检查（如有） | — |
| Turnover | 0.1387 | 见平台检查（如有） | — |
| Drawdown | 0.0307 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: N1eVw27e
- Name: 多源风险分散组合 R101-03
- Category: Hybrid
- Tags: diversified_sources_r101_03, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/32A59VcYu4iyamh13npOJT9l
- Updated: 2026-10-21T07:18:45.187235+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
