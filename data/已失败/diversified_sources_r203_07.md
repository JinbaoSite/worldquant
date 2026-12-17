# 多源风险分散组合 R203-07

## Alpha

```
(-0.15888840)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.23109648)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))+(-0.14281824)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(ebitda/enterprise_value,60),subindustry)),subindustry),4))+(0.34904275)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))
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
| Sharpe | 1.17 | ≥ 1.25 | FAIL |
| Fitness | 0.69 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1714 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1714 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.66 | ≥ 0.51 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0598 | 见平台检查（如有） | — |
| Turnover | 0.1714 | 见平台检查（如有） | — |
| Drawdown | 0.0704 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: npaRq6Zx
- Name: 多源风险分散组合 R203-07
- Category: Hybrid
- Tags: diversified_sources_r203_07, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 未满足本次新增且回测通过要求
- Progress URL: https://api.worldquantbrain.com/simulations/1ADuVU9XD5a9bz3KqWHKnNy
- Updated: 2026-11-12T09:58:14.302707+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
