# 营业盈利企业价值比标准化变化

## Alpha

```
group_rank(ts_zscore(operating_income/enterprise_value,60),subindustry)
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
| Sharpe | — | ≥ 待平台返回 | PENDING |
| Fitness | — | ≥ 待平台返回 | PENDING |
| Returns | — | 见平台检查（如有） | — |
| Turnover | — | 见平台检查（如有） | — |
| Drawdown | — | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 尚未生成
- Name: 营业盈利企业价值比标准化变化
- Category: Fundamental
- Tags: operating_enterprise_change_r25, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 现金流企业价值比的标准化变化已通过正式检查；本候选检验不同财务量的相对估值或经营回报变化是否提供独立信息，避免直接假定同类比例均有效。
- Submission: 等待回测
- Progress URL: —
- Updated: 2026-10-15T05:57:46.325660+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
