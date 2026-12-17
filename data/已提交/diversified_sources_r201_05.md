# 多源风险分散组合 R201-05

## Alpha

```
(-0.22736906)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.18711550)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.34904275)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))+(-0.15584836)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(liabilities/assets, subindustry))+0.5*(rank(-(close / open - 1)))),subindustry),10))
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
| Sharpe | 1.92 | ≥ 1.25 | PASS |
| Fitness | 1.01 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.299 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.299 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.49 | ≥ 0.83 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0827 | 见平台检查（如有） | — |
| Turnover | 0.299 | 见平台检查（如有） | — |
| Drawdown | 0.056 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78LwqVE2
- Name: 多源风险分散组合 R201-05
- Category: Hybrid
- Tags: diversified_sources_r201_05, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/297G0acHQ4ngcf483DCfO0C
- Updated: 2026-11-02T03:48:39.133281+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
