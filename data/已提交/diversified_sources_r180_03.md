# 多源风险分散组合 R180-03

## Alpha

```
(0.24906710)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.33978091)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.20820106)*scale(ts_decay_linear(group_neutralize((trade_when(volume > adv20, rank(-returns), -1)),subindustry),10))+(-0.12763124)*scale(ts_decay_linear(group_neutralize((rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)),subindustry),10))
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
| Sharpe | 1.89 | ≥ 1.25 | PASS |
| Fitness | 1.31 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1509 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1509 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.03 | ≥ 0.82 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0727 | 见平台检查（如有） | — |
| Turnover | 0.1509 | 见平台检查（如有） | — |
| Drawdown | 0.0511 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: P0oaY0KL
- Name: 多源风险分散组合 R180-03
- Category: Hybrid
- Tags: diversified_sources_r180_03, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/N6GXHc8j4K5bxS8CRbz9GW
- Updated: 2026-10-28T07:39:29.274195+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
