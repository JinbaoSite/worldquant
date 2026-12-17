# 股息收益率与质量

## Alpha

```
0.5*(group_rank(news_dividend_yield,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))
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
- Name: 股息收益率与质量
- Category: Hybrid
- Tags: dividend_yield_quality_r12, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 检验新的信息来源或风险条件能否提供独立定价信息；所有指标和相关性以真实回测及提交检查为准。
- Submission: 操作超时；不要直接重复创建或提交任务，请先查询原任务
- Progress URL: https://api.worldquantbrain.com/simulations/3wlaWFcBD4m8cI0v5KphEN
- Updated: 2026-10-15T05:56:15.861865+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
