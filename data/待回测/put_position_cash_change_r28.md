# 看跌持仓与现金流变化

## Alpha

```
(group_rank(ts_mean(pcr_oi_120,20),subindustry))/2+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2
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
- Name: 看跌持仓与现金流变化
- Category: Hybrid
- Tags: put_position_cash_change_r28, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 平滑看跌持仓与日内压力的组合已通过正式检查；进一步检验对冲需求或风险补偿信息与其他来源的互补性，所有候选重新回测并接受相关性检查。
- Submission: 等待回测
- Progress URL: https://api.worldquantbrain.com/simulations/3HRn6gE74Po9sl17YNxmC1
- Updated: 2026-10-15T06:11:07.712132+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
