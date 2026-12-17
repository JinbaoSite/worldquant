# 营业盈利收益率标准化变化

## Alpha

```
group_rank(ts_zscore(operating_income/cap,60),subindustry)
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
| Sharpe | 1.43 | ≥ 1.25 | PASS |
| Fitness | 0.9 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1385 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1385 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.24 | ≥ 0.62 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0548 | 见平台检查（如有） | — |
| Turnover | 0.1385 | 见平台检查（如有） | — |
| Drawdown | 0.046 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEdM5d
- Name: 营业盈利收益率标准化变化
- Category: Fundamental
- Tags: bt20_operating_cap_change_r25, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 现金流企业价值比的标准化变化已通过正式检查；本候选检验不同财务量的相对估值或经营回报变化是否提供独立信息，避免直接假定同类比例均有效。
- Submission: 回测检查未通过；未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/1ZURG7bPi5e3bPJVcDR2hYh
- Updated: 2026-10-15T06:29:27.795826+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
