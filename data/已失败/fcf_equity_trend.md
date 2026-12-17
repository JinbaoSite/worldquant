# 自由现金流股本趋势

## Alpha

```
group_rank(ts_rank(free_cash_flow_reported_value / equity, 126), subindustry)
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
| Sharpe | 0.71 | ≥ 1.25 | FAIL |
| Fitness | 0.29 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0791 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0791 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.41 | ≥ 0.31 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.021 | 见平台检查（如有） | — |
| Turnover | 0.0791 | 见平台检查（如有） | — |
| Drawdown | 0.0873 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RRAn2A2z
- Name: 自由现金流股本趋势
- Category: Fundamental
- Tags: fcf_equity_trend, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 自由现金流改善反映可分配现金能力。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/Tt61meSL5ju9RWwNDwkDHR
- Updated: 2026-10-15T05:56:12.892301+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
