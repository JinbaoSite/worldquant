# 多源风险分散组合 R190-07

## Alpha

```
(-0.10601811)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.16567739)*scale(ts_decay_linear(group_neutralize((rank((open - close) / (high - low + 0.001))),subindustry),10))+(-0.16666667)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.40565767)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 1.75 | ≥ 1.25 | PASS |
| Fitness | 0.87 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2458 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2458 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.06 | ≥ 0.76 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0601 | 见平台检查（如有） | — |
| Turnover | 0.2458 | 见平台检查（如有） | — |
| Drawdown | 0.0522 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5W8J7jx
- Name: 多源风险分散组合 R190-07
- Category: Hybrid
- Tags: diversified_sources_r190_07, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/2bEasWda353pbLxeurYF7pZ
- Updated: 2026-10-30T06:52:27.253201+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
