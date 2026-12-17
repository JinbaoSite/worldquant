# 多源风险分散组合 01

## Alpha

```
(0.23900356)*scale(ts_decay_linear(group_neutralize((rank(ts_rank(operating_income / equity, 126))),subindustry),4))+(0.16438036)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.22425005)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.06629851)*scale(ts_decay_linear(group_neutralize((rank(-(close / open - 1))),subindustry),10))+(0.15670880)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.22696333)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 3.3 | ≥ 1.25 | PASS |
| Fitness | 3.41 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1391 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1391 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.53 | ≥ 1.43 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1481 | 见平台检查（如有） | — |
| Turnover | 0.1391 | 见平台检查（如有） | — |
| Drawdown | 0.0376 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2ebOrd5
- Name: 多源风险分散组合 01
- Category: Hybrid
- Tags: diversified_sources_r26_01, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2jjNAblU4gWclzDV5hz42f
- Updated: 2026-10-15T05:59:24.387676+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
