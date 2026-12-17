# 多源风险分散组合 R213-02

## Alpha

```
(0.34034028)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.14004311)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.28591253)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))+(-0.25718983)*scale(ts_decay_linear(group_neutralize(((group_rank(ts_rank(operating_income / equity, 126), subindustry)) / 4 + (group_rank(ts_rank(est_eps / close, 126), subindustry)) / 4 + (group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)) / 4 + (rank(-(close / open - 1))) / 4),subindustry),10))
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
| Sharpe | 1.54 | ≥ 1.25 | PASS |
| Fitness | 0.7 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2524 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2524 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.34 | ≥ 0.67 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0515 | 见平台检查（如有） | — |
| Turnover | 0.2524 | 见平台检查（如有） | — |
| Drawdown | 0.0403 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RReQzOL0
- Name: 多源风险分散组合 R213-02
- Category: Hybrid
- Tags: diversified_sources_r213_02, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 未满足本次新增且回测通过要求
- Progress URL: https://api.worldquantbrain.com/simulations/37xPWwdRL4nMa5uk47n9zbl
- Updated: 2026-11-12T10:00:02.236216+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
