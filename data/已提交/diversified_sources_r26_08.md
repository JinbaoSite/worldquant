# 多源风险分散组合 08

## Alpha

```
(0.31867141)*scale(ts_decay_linear(group_neutralize((rank(ts_rank(operating_income / equity, 126))),subindustry),4))+(0.29900006)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(-0.10735358)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry)),subindustry),4))+(0.12303246)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.13994057)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))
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
| Sharpe | 2.0 | ≥ 1.25 | PASS |
| Fitness | 1.41 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1985 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1985 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.98 | ≥ 0.87 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0993 | 见平台检查（如有） | — |
| Turnover | 0.1985 | 见平台检查（如有） | — |
| Drawdown | 0.045 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: E5VXx9NK
- Name: 多源风险分散组合 08
- Category: Hybrid
- Tags: diversified_sources_r26_08, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/10TCeK8jy4Vc9tJ18zKOqZEI
- Updated: 2026-10-15T06:02:55.410518+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
