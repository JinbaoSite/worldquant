# 现金缓冲与quality

## Alpha

```
0.5*(group_rank(cash/assets,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))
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
| Sharpe | 0.42 | ≥ 1.25 | FAIL |
| Fitness | 0.18 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0474 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0474 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.71 | ≥ 0.18 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0238 | 见平台检查（如有） | — |
| Turnover | 0.0474 | 见平台检查（如有） | — |
| Drawdown | 0.1717 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wp9MQ3JY
- Name: 现金缓冲与quality
- Category: Hybrid
- Tags: cash_buffer_quality_r14, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 现金缓冲或盈利现金含量可能提供独立于高杠杆风险的财务质量信息；真实回测检验组合效果。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1OYT6r2iM4H3aPb1ff37A0od
- Updated: 2026-10-15T05:56:16.032198+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
