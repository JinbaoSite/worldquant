# 账面价值与盈利质量

## Alpha

```
0.5*(group_rank(equity/cap, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))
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
| Sharpe | 1.06 | ≥ 1.25 | FAIL |
| Fitness | 0.73 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0514 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0514 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.91 | ≥ 0.46 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0593 | 见平台检查（如有） | — |
| Turnover | 0.0514 | 见平台检查（如有） | — |
| Drawdown | 0.086 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2eb6ro5
- Name: 账面价值与盈利质量
- Category: Hybrid
- Tags: book_value_quality_r11, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验财务风险补偿和短期定价偏离的互补性，需平台回测及相关性检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/wUU3R62U4zFbj711pc4TL2V
- Updated: 2026-10-15T05:56:15.664998+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
