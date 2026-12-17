# 经营现金流企业价值比

## Alpha

```
group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry)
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
| Sharpe | 1.36 | ≥ 1.25 | PASS |
| Fitness | 0.87 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1487 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1487 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.31 | ≥ 0.59 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0611 | 见平台检查（如有） | — |
| Turnover | 0.1487 | 见平台检查（如有） | — |
| Drawdown | 0.0664 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3e6jr
- Name: 经营现金流企业价值比
- Category: Fundamental
- Tags: cashflow_enterprise_value, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 企业价值相对经营现金流变便宜的估值信号。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/PoGhQ5W94hsbNf14kSXMy4e
- Updated: 2026-10-15T05:56:12.892481+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
