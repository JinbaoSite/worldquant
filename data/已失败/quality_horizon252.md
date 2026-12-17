# 盈利能力年度趋势

## Alpha

```
group_rank(ts_rank(operating_income / equity, 252), subindustry)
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
| Sharpe | 1.44 | ≥ 1.25 | PASS |
| Fitness | 0.9 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0491 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0491 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.14 | ≥ 0.62 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0483 | 见平台检查（如有） | — |
| Turnover | 0.0491 | 见平台检查（如有） | — |
| Drawdown | 0.042 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYM8MX9
- Name: 盈利能力年度趋势
- Category: Fundamental
- Tags: quality_horizon252, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以一年历史尺度检验盈利改善，避免仅依赖半年窗口。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/30j9Ct1S95ficn31f9v9vCu0
- Updated: 2026-10-15T05:56:14.363736+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
