# 自由现金流与均价反转组合

## Alpha

```
0.5 * group_rank(ts_rank(free_cash_flow_reported_value / equity, 126), subindustry) + 0.5 * rank((vwap - close) / vwap)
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
| Sharpe | 1.6 | ≥ 1.25 | PASS |
| Fitness | 0.91 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1624 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1624 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.04 | ≥ 0.69 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0529 | 见平台检查（如有） | — |
| Turnover | 0.1624 | 见平台检查（如有） | — |
| Drawdown | 0.0379 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: kqJ2QGbl
- Name: 自由现金流与均价反转组合
- Category: Hybrid
- Tags: fcf_vwap_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 根据单信号按日期对齐的日PnL分析，组合不同信息来源；实际组合必须重新回测并通过平台自相关检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2QaTqJ65E4n9aXoMRRLL0tE
- Updated: 2026-10-15T05:56:13.416070+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
