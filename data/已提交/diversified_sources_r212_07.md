# 多源风险分散组合 R212-07

## Alpha

```
(0.44468097)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / equity, 126), subindustry)),subindustry),4))+(-0.15928897)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.25786548)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(est_cashflow_op/cap,60),subindustry)),subindustry),4))+(0.25000000)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,252)))+(rank(-(close/open-1))))/3),subindustry),10))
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
| Sharpe | 1.84 | ≥ 1.25 | PASS |
| Fitness | 1.3 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1336 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1336 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.21 | ≥ 0.8 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0669 | 见平台检查（如有） | — |
| Turnover | 0.1336 | 见平台检查（如有） | — |
| Drawdown | 0.0426 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1Vvjqxd
- Name: 多源风险分散组合 R212-07
- Category: Hybrid
- Tags: diversified_sources_r212_07, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/32zJI83pU5aD9xt1hIrvBj4B
- Updated: 2026-11-04T11:42:09.229989+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
