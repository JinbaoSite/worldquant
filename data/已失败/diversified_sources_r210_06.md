# 多源风险分散组合 R210-06

## Alpha

```
(0.34105359)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.14033663)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.25347716)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.19607393)*scale(ts_decay_linear(group_neutralize((zscore(((group_rank(-equity / assets, subindustry))+(rank(ts_rank(operating_income / equity, 126)))+(rank(-(close / open - 1))))/3)+zscore(0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry))+zscore(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))),subindustry),10))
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
| Sharpe | 1.22 | ≥ 1.25 | FAIL |
| Fitness | 0.55 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2467 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2467 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.42 | ≥ 0.53 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0495 | 见平台检查（如有） | — |
| Turnover | 0.2467 | 见平台检查（如有） | — |
| Drawdown | 0.0593 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: omEW1pxl
- Name: 多源风险分散组合 R210-06
- Category: Hybrid
- Tags: diversified_sources_r210_06, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/2QhAoj7Eb4u2aM1lqcFZZ1V
- Updated: 2026-11-04T11:16:39.900218+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
