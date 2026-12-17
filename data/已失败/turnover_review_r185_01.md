# 高换手组合平滑检验 R185-01

## Alpha

```
(-0.18560811)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.18641726)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.33670838)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.11511706)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))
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
| Sharpe | 1.59 | ≥ 1.25 | PASS |
| Fitness | 0.9 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.205 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.205 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.83 | ≥ 0.69 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0661 | 见平台检查（如有） | — |
| Turnover | 0.205 | 见平台检查（如有） | — |
| Drawdown | 0.0549 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5WVrA7w
- Name: 高换手组合平滑检验 R185-01
- Category: Hybrid
- Tags: turnover_review_r185_01, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来源 O0APM1Jb 的真实回测换手较高且 Fitness 不足；检验四日线性衰减能否降低换手成本及提升 Fitness，同时观察收益衰减。保留原表达式，独立回测并通过平台全部正式检查后才提交。
- Submission: 回测检查失败，未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/f13yEMz4qraeLl6Lyv2ZB
- Updated: 2026-10-28T07:30:54.688484+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
