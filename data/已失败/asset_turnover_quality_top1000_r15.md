# 流动股票资产周转质量组合

## Alpha

```
0.5*(group_rank(sales/assets,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP1000 |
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
| Sharpe | 1.13 | ≥ 1.25 | FAIL |
| Fitness | 0.77 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0496 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0496 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.82 | ≥ 0.6 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0583 | 见平台检查（如有） | — |
| Turnover | 0.0496 | 见平台检查（如有） | — |
| Drawdown | 0.064 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: XgR5RKx1
- Name: 流动股票资产周转质量组合
- Category: Hybrid
- Tags: asset_turnover_quality_top1000_r15, USA, TOP1000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 资产使用效率已显示与日内定价偏离的互补性，本候选检验其与其他经济信息的组合或流动性范围适用性；需重新检查自相关。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1NZc2a4N94heaX37LKD1tJY
- Updated: 2026-10-15T05:56:16.030972+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
