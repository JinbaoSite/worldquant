# 预期现金流收益率

## Alpha

```
group_rank(ts_rank(est_cashflow_op / cap, 126), subindustry)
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
| Sharpe | 1.37 | ≥ 1.25 | PASS |
| Fitness | 0.95 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1282 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1282 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.11 | ≥ 0.59 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0615 | 见平台检查（如有） | — |
| Turnover | 0.1282 | 见平台检查（如有） | — |
| Drawdown | 0.0667 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: LL5AnvRa
- Name: 预期现金流收益率
- Category: Analyst
- Tags: analyst_cashflow_yield, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 预期经营现金流相对市值的估值修正。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/MZOYuf6f52taT9LgLetqhh
- Updated: 2026-10-15T05:56:13.252093+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
