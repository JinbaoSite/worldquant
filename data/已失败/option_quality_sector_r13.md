# 期权质量—SECTOR

## Alpha

```
0.5*(rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20)))+0.5*(rank(ts_rank(operating_income/equity,126)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Sector |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.75 | ≥ 1.25 | PASS |
| Fitness | 1.41 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0609 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0609 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.69 | ≥ 0.76 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0809 | 见平台检查（如有） | — |
| Turnover | 0.0609 | 见平台检查（如有） | — |
| Drawdown | 0.0476 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjQWO5X
- Name: 期权质量—SECTOR
- Category: Hybrid
- Tags: option_quality_sector_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/43Zwpaf8y4JRaIloWXlVe4S
- Updated: 2026-10-15T05:56:16.033179+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
