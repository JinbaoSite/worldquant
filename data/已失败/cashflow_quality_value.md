# 现金流质量与估值组合

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry) + 0.5 * group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry)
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
| Sharpe | 1.27 | ≥ 1.25 | PASS |
| Fitness | 0.82 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1223 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1223 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.86 | ≥ 0.55 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0524 | 见平台检查（如有） | — |
| Turnover | 0.1223 | 见平台检查（如有） | — |
| Drawdown | 0.0674 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RRAndeoo
- Name: 现金流质量与估值组合
- Category: Hybrid
- Tags: cashflow_quality_value, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 根据单信号按日期对齐的日PnL分析，组合不同信息来源；实际组合必须重新回测并通过平台自相关检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/369G9j2SN4SIb6E6MuhT17s
- Updated: 2026-10-15T05:56:13.416016+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
