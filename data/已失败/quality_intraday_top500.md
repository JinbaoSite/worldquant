# 大盘盈利日内组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP500 |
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
| Sharpe | 1.18 | ≥ 1.25 | FAIL |
| Fitness | 0.69 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1778 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1778 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.43 | ≥ 0.56 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0613 | 见平台检查（如有） | — |
| Turnover | 0.1778 | 见平台检查（如有） | — |
| Drawdown | 0.039 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYM8xl1
- Name: 大盘盈利日内组合
- Category: Hybrid
- Tags: quality_intraday_top500, USA, TOP500, delay1
- Status: UNSUBMITTED
- Research hypothesis: 在账户允许的较高流动性股票池重新检验盈利与价格信息的适用性；独立回测并遵守平台自相关检查，不假定换股票池即可提交。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3pzGlLW54Dmcnr1hb45xMeh
- Updated: 2026-10-15T05:56:14.540162+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
