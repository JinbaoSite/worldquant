# 标普盈利日内组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOPSP500 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.34 | ≥ 1.25 | PASS |
| Fitness | 0.78 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1789 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1789 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.26 | ≥ 0.68 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.061 | 见平台检查（如有） | — |
| Turnover | 0.1789 | 见平台检查（如有） | — |
| Drawdown | 0.0444 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjPZppjO
- Name: 标普盈利日内组合
- Category: Hybrid
- Tags: quality_intraday_sp500, USA, TOPSP500, delay1
- Status: UNSUBMITTED
- Research hypothesis: 在账户允许的较高流动性股票池重新检验盈利与价格信息的适用性；独立回测并遵守平台自相关检查，不假定换股票池即可提交。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/25hzHO9sD532cxwKEVZz2Th
- Updated: 2026-10-15T05:56:14.711870+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
