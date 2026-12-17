# 多源风险分散组合 R181-10

## Alpha

```
(0.15902717)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(-0.25744166)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(est_cashflow_op/cap,60),subindustry)),subindustry),4))+(0.28544262)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))+(0.20820106)*scale(ts_decay_linear(group_neutralize((trade_when(volume > adv20, rank(-returns), -1)),subindustry),10))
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
| Sharpe | 1.32 | ≥ 1.25 | PASS |
| Fitness | 0.62 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2179 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2179 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.23 | ≥ 0.57 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0487 | 见平台检查（如有） | — |
| Turnover | 0.2179 | 见平台检查（如有） | — |
| Drawdown | 0.0427 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YNbKO6J
- Name: 多源风险分散组合 R181-10
- Category: Hybrid
- Tags: diversified_sources_r181_10, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/3vwaEi1ZT4jfcCJN8SQcbf4
- Updated: 2026-10-28T06:53:33.662531+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
