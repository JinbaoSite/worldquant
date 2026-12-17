# 预期销售估值趋势

## Alpha

```
group_rank(ts_rank(est_sales / cap, 126), subindustry)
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
| Sharpe | 0.85 | ≥ 1.25 | FAIL |
| Fitness | 0.6 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1387 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1387 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.68 | ≥ 0.37 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0681 | 见平台检查（如有） | — |
| Turnover | 0.1387 | 见平台检查（如有） | — |
| Drawdown | 0.1034 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: E5VXkOJJ
- Name: 预期销售估值趋势
- Category: Analyst
- Tags: analyst_sales_yield, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 预期销售相对市值改善。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/8hLxq9FQ4AHbKh1fNgxpsQ9
- Updated: 2026-10-15T05:56:13.252210+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
