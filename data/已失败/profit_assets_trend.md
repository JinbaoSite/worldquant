# 资产盈利效率趋势

## Alpha

```
group_rank(ts_rank(operating_income / assets, 126), subindustry)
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
| Sharpe | 1.17 | ≥ 1.25 | FAIL |
| Fitness | 0.59 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0586 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0586 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.21 | ≥ 0.51 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0318 | 见平台检查（如有） | — |
| Turnover | 0.0586 | 见平台检查（如有） | — |
| Drawdown | 0.0393 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEbM1b
- Name: 资产盈利效率趋势
- Category: Fundamental
- Tags: profit_assets_trend, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营利润相对资产改善，减少杠杆对股本收益率的影响。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/Z8dVVdOe4Jdctb144yL66i8
- Updated: 2026-10-15T05:56:12.892361+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
