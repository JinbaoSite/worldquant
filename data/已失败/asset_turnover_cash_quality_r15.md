# 资产周转与现金流质量

## Alpha

```
0.5*(group_rank(sales/assets,subindustry))+0.5*(group_rank(ts_rank(cashflow_op/equity,126),subindustry))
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
| Sharpe | 1.11 | ≥ 1.25 | FAIL |
| Fitness | 0.68 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0491 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0491 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.35 | ≥ 0.48 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0474 | 见平台检查（如有） | — |
| Turnover | 0.0491 | 见平台检查（如有） | — |
| Drawdown | 0.0673 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: leMbKm0x
- Name: 资产周转与现金流质量
- Category: Hybrid
- Tags: asset_turnover_cash_quality_r15, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 资产使用效率已显示与日内定价偏离的互补性，本候选检验其与其他经济信息的组合或流动性范围适用性；需重新检查自相关。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/fs2OX1kX4UmaMcTPMcToUe
- Updated: 2026-10-15T05:56:15.863064+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
