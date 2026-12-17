# 多源风险分散组合 R41-09

## Alpha

```
(0.33637507)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(-0.24154556)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry)),subindustry),4))+(0.23506320)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.27622069)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))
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
| Sharpe | 1.76 | ≥ 1.25 | PASS |
| Fitness | 1.16 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1789 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1789 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.68 | ≥ 0.76 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0772 | 见平台检查（如有） | — |
| Turnover | 0.1789 | 见平台检查（如有） | — |
| Drawdown | 0.0424 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: N1PmJp3E
- Name: 多源风险分散组合 R41-09
- Category: Hybrid
- Tags: diversified_sources_r41_09, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 未满足本次新增且回测通过要求
- Progress URL: https://api.worldquantbrain.com/simulations/1NanSYcS04uqaq3egioxMPp
- Updated: 2026-11-12T09:47:34.239564+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
