# 高换手组合平滑检验 R185-03

## Alpha

```
(0.18641726)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(-0.10601811)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.31659099)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(-0.18984008)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.49 | ≥ 1.25 | PASS |
| Fitness | 0.86 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1873 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1873 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.15 | ≥ 0.65 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0628 | 见平台检查（如有） | — |
| Turnover | 0.1873 | 见平台检查（如有） | — |
| Drawdown | 0.0479 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1VZ8lKw
- Name: 高换手组合平滑检验 R185-03
- Category: Hybrid
- Tags: turnover_review_r185_03, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来源 VkxjzA3w 的真实回测换手较高且 Fitness 不足；检验四日线性衰减能否降低换手成本及提升 Fitness，同时观察收益衰减。保留原表达式，独立回测并通过平台全部正式检查后才提交。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/2Z4WjqfAc4EK9qo5gWauq5b
- Updated: 2026-10-28T07:34:15.174076+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
