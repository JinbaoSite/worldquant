# 盈利能力趋势

## Alpha

```
group_rank(ts_rank(operating_income / equity, 126), subindustry)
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
| Fitness | 0.93 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0586 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0586 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.36 | ≥ 0.69 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0428 | 见平台检查（如有） | — |
| Turnover | 0.0586 | 见平台检查（如有） | — |
| Drawdown | 0.0344 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 2rjba1qb
- Name: 盈利能力趋势
- Category: Fundamental
- Tags: round1, profitability_trend_126, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 比较企业盈利能力相对自身历史的改善幅度，再在细分行业内排序。
- Submission: 未达回测提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/18QOrEaie4IdbzIcOOY7PaP
- Updated: 2026-10-15T02:34:18.373738+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
