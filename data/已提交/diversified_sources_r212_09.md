# 多源风险分散组合 R212-09

## Alpha

```
(0.34445817)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.17295985)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))+(0.28591253)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))+(-0.25718983)*scale(ts_decay_linear(group_neutralize(((group_rank(ts_rank(operating_income / equity, 126), subindustry)) / 4 + (group_rank(ts_rank(est_eps / close, 126), subindustry)) / 4 + (group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)) / 4 + (rank(-(close / open - 1))) / 4),subindustry),10))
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
| Sharpe | 1.69 | ≥ 1.25 | PASS |
| Fitness | 1.07 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1459 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1459 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.37 | ≥ 0.73 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.058 | 见平台检查（如有） | — |
| Turnover | 0.1459 | 见平台检查（如有） | — |
| Drawdown | 0.0341 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjeQMpqE
- Name: 多源风险分散组合 R212-09
- Category: Hybrid
- Tags: diversified_sources_r212_09, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/VaPMU97w4ugaUmn6mvtE3Y
- Updated: 2026-11-04T11:42:09.394335+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
