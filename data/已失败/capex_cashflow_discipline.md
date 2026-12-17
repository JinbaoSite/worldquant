# 资本开支纪律

## Alpha

```
group_rank(ts_rank((cashflow_op - capex) / assets, 126), subindustry)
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
| Sharpe | 0.68 | ≥ 1.25 | FAIL |
| Fitness | 0.25 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0549 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0549 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.01 | ≥ 0.29 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.017 | 见平台检查（如有） | — |
| Turnover | 0.0549 | 见平台检查（如有） | — |
| Drawdown | 0.0401 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: Grgpnj1o
- Name: 资本开支纪律
- Category: Fundamental
- Tags: capex_cashflow_discipline, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营现金流覆盖资本开支后的资产回报。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/9nqsk9qv4CP8Ka7pLVvX9p
- Updated: 2026-10-15T05:56:13.252046+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
