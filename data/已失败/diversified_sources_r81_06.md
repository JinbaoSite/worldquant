# 多源风险分散组合 R81-06

## Alpha

```
(0.22427637)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.30596105)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.14319851)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.22739575)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.12562282)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))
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
| Sharpe | — | ≥ 待平台返回 | PENDING |
| Fitness | — | ≥ 待平台返回 | PENDING |
| Returns | — | 见平台检查（如有） | — |
| Turnover | — | 见平台检查（如有） | — |
| Drawdown | — | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 尚未生成
- Name: 多源风险分散组合 R81-06
- Category: Hybrid
- Tags: diversified_sources_r81_06, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 回测失败：{"id": "YN9haaBY4kRavuvoIgNTxa", "type": "REGULAR", "status": "ERROR", "message": "There was an error while running the simulation. Please try again or contact BRAIN support if this problem persists."}
- Progress URL: https://api.worldquantbrain.com/simulations/YN9haaBY4kRavuvoIgNTxa
- Updated: 2026-10-19T07:46:26.354330+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
