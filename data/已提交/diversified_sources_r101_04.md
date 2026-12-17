# 多源风险分散组合 R101-04

## Alpha

```
(0.39066678)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / equity, 126), subindustry)),subindustry),4))+(0.13994057)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.21040015)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(-(close / open - 1)))),subindustry),10))+(-0.07597544)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))+(0.25118350)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))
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
| Sharpe | 2.36 | ≥ 1.25 | PASS |
| Fitness | 1.9 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1426 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1426 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.34 | ≥ 1.02 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0922 | 见平台检查（如有） | — |
| Turnover | 0.1426 | 见平台检查（如有） | — |
| Drawdown | 0.0526 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: KPmrd0Pz
- Name: 多源风险分散组合 R101-04
- Category: Hybrid
- Tags: diversified_sources_r101_04, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1wxpnW9Ec4lD96W17BILTleX
- Updated: 2026-10-21T07:22:33.452685+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
