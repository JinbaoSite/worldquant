# 多源风险分散组合 R150-08

## Alpha

```
(0.25253128)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.24454609)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_cashflow_op / cap, 126), subindustry)),subindustry),4))+(0.28544262)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))+(0.12763124)*scale(ts_decay_linear(group_neutralize((rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)),subindustry),10))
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
| Sharpe | 1.71 | ≥ 1.25 | PASS |
| Fitness | 0.99 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1902 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1902 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.14 | ≥ 0.74 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0643 | 见平台检查（如有） | — |
| Turnover | 0.1902 | 见平台检查（如有） | — |
| Drawdown | 0.0458 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: ZYmJ1NWd
- Name: 多源风险分散组合 R150-08
- Category: Hybrid
- Tags: diversified_sources_r150_08, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/4pzb1H6aB4iZaiNRwn1lImc
- Updated: 2026-10-25T23:17:38.596652+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
