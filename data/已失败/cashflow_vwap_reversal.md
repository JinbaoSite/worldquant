# 经营现金流与均价反转组合

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry) + 0.5 * rank((vwap - close) / vwap)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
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
| Sharpe | 1.7 | ≥ 1.25 | PASS |
| Fitness | 0.99 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1599 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1599 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.63 | ≥ 0.74 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.054 | 见平台检查（如有） | — |
| Turnover | 0.1599 | 见平台检查（如有） | — |
| Drawdown | 0.0334 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYMZ719
- Name: 经营现金流与均价反转组合
- Category: Hybrid
- Tags: cashflow_vwap_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 根据单信号按日期对齐的日PnL分析，组合不同信息来源；实际组合必须重新回测并通过平台自相关检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/y02wP2sy4y2bq2qP4zv39v
- Updated: 2026-10-15T05:56:13.416113+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
