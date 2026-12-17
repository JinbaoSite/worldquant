# 资产周转质量日内组合

## Alpha

```
((group_rank(sales/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(rank(-(close/open-1))))/3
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
| Sharpe | 2.17 | ≥ 1.25 | PASS |
| Fitness | 1.96 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1237 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1237 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.44 | ≥ 0.94 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1016 | 见平台检查（如有） | — |
| Turnover | 0.1237 | 见平台检查（如有） | — |
| Drawdown | 0.0562 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 58jojRr5
- Name: 资产周转质量日内组合
- Category: Hybrid
- Tags: asset_turnover_quality_intraday_r15, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 资产使用效率已显示与日内定价偏离的互补性，本候选检验其与其他经济信息的组合或流动性范围适用性；需重新检查自相关。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/44jRK1auW4iZb59GdgySsgj
- Updated: 2026-10-15T05:56:16.030414+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
