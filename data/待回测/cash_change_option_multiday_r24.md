# 现金流价值变化与期权与多日压力

## Alpha

```
(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/3+(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))/3+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/3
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
| Sharpe | — | ≥ 待平台返回 | PENDING |
| Fitness | — | ≥ 待平台返回 | PENDING |
| Returns | — | 见平台检查（如有） | — |
| Turnover | — | 见平台检查（如有） | — |
| Drawdown | — | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 尚未生成
- Name: 现金流价值变化与期权与多日压力
- Category: Hybrid
- Tags: cash_change_option_multiday_r24, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 经营现金流企业价值比的标准化变化已通过平台正式检查，本候选检验其与其他经济信息的互补性；组合必须重新回测和检查，不沿用单一来源的资格。
- Submission: 等待回测
- Progress URL: —
- Updated: 2026-10-15T05:57:46.327072+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
