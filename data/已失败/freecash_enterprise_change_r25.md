# 自由现金流企业价值比标准化变化

## Alpha

```
group_rank(ts_zscore(free_cash_flow_reported_value/enterprise_value,60),subindustry)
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
| Sharpe | 0.77 | ≥ 1.25 | FAIL |
| Fitness | 0.33 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1498 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1498 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.57 | ≥ 0.33 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0273 | 见平台检查（如有） | — |
| Turnover | 0.1498 | 见平台检查（如有） | — |
| Drawdown | 0.0424 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0WPMWmJ
- Name: 自由现金流企业价值比标准化变化
- Category: Fundamental
- Tags: freecash_enterprise_change_r25, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 现金流企业价值比的标准化变化已通过正式检查；本候选检验不同财务量的相对估值或经营回报变化是否提供独立信息，避免直接假定同类比例均有效。
- Submission: 未满足本次新增且回测通过要求
- Progress URL: https://api.worldquantbrain.com/simulations/487qN3Tu4iKaUe16OOLk2xA
- Updated: 2026-11-12T09:49:24.601922+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
