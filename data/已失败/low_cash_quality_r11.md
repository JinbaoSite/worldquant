# 低现金占比与盈利质量

## Alpha

```
0.5*(group_rank(-cash/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))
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
| Sharpe | 0.69 | ≥ 1.25 | FAIL |
| Fitness | 0.42 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0462 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0462 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.27 | ≥ 0.3 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0471 | 见平台检查（如有） | — |
| Turnover | 0.0462 | 见平台检查（如有） | — |
| Drawdown | 0.0979 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: pwvAKkwo
- Name: 低现金占比与盈利质量
- Category: Hybrid
- Tags: low_cash_quality_r11, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验财务风险补偿和短期定价偏离的互补性，需平台回测及相关性检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/td4jh2k04CdcCtf4eQLzOa
- Updated: 2026-10-15T05:56:15.294889+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
