# 资产周转与日内压力

## Alpha

```
0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(-(close / open - 1)))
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
| Sharpe | 1.95 | ≥ 1.25 | PASS |
| Fitness | 1.55 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1421 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1421 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.08 | ≥ 0.84 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0894 | 见平台检查（如有） | — |
| Turnover | 0.1421 | 见平台检查（如有） | — |
| Drawdown | 0.0495 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: XgR5oQ9x
- Name: 资产周转与日内压力
- Category: Hybrid
- Tags: asset_turnover_intraday_r11, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 检验财务风险补偿和短期定价偏离的互补性，需平台回测及相关性检查。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1WUGCPfFT4u29qBxMV78YNs
- Updated: 2026-10-15T05:56:15.483912+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
