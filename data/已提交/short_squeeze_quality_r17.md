# 空头拥挤回补风险与quality

## Alpha

```
0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))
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
| Sharpe | 2.38 | ≥ 1.25 | PASS |
| Fitness | 1.85 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0581 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0581 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.01 | ≥ 1.03 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0758 | 见平台检查（如有） | — |
| Turnover | 0.0581 | 见平台检查（如有） | — |
| Drawdown | 0.0265 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: MP0oZp6r
- Name: 空头拥挤回补风险与quality
- Category: Hybrid
- Tags: short_squeeze_quality_r17, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 高空头拥挤可能带来回补风险溢价；只使用过去63日可获得的数据向前填充，仍缺失时赋中性秩，避免缺失数据缩小整个组合覆盖。检验假说而非假定溢价存在。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1nZza4giE4km9NHxWgdv5sI
- Updated: 2026-10-15T05:56:16.607291+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
