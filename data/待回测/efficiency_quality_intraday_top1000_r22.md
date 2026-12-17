# 流动股票资产效率质量日内

## Alpha

```
((group_rank(sales/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(rank(-(close/open-1))))/3
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP1000 |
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
| Sharpe | — | ≥ 待平台返回 | PENDING |
| Fitness | — | ≥ 待平台返回 | PENDING |
| Returns | — | 见平台检查（如有） | — |
| Turnover | — | 见平台检查（如有） | — |
| Drawdown | — | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 尚未生成
- Name: 流动股票资产效率质量日内
- Category: Hybrid
- Tags: efficiency_quality_intraday_top1000_r22, USA, TOP1000, delay1
- Status: PENDING
- Research hypothesis: 检验不同信息来源、期权期限和股票池的经济含义差异，实际收益及独立性以重新回测和平台提交检查为准。
- Submission: 等待回测
- Progress URL: —
- Updated: 2026-10-15T05:57:46.327286+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
