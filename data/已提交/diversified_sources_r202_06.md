# 多源风险分散组合 R202-06

## Alpha

```
(0.33333333)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(-0.15999490)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(-(close / open - 1)))),subindustry),10))+(-0.17452137)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))+(0.37823028)*scale(ts_decay_linear(group_neutralize((0.5 * rank(ts_rank(income / equity, 126)) + 0.5 * rank(-(close / open - 1))),subindustry),10))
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
| Sharpe | 1.91 | ≥ 1.25 | PASS |
| Fitness | 1.3 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0904 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0904 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.45 | ≥ 0.83 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0581 | 见平台检查（如有） | — |
| Turnover | 0.0904 | 见平台检查（如有） | — |
| Drawdown | 0.0252 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: Xg9pwOml
- Name: 多源风险分散组合 R202-06
- Category: Hybrid
- Tags: diversified_sources_r202_06, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/xNOPT7cT4Bn9v6XRH2rC2F
- Updated: 2026-11-02T03:48:39.527017+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
