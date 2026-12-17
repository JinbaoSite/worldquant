# 低相关多源组合 R624-21

## Alpha

```
(0.42706398)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_rank(operating_income/equity,126)))+0.5*(group_rank(open-close,subindustry))),subindustry),10))+(-0.09803863)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))+(0.20801820)*scale(ts_decay_linear(group_neutralize((ts_mean((0.5*(group_rank(-equity/assets,subindustry))+0.3*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.2*(rank(-(close/open-1)))), 3)),subindustry),10))+(-0.33476425)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / enterprise_value, 252), subindustry)),subindustry),10))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 0 |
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
- Name: 低相关多源组合 R624-21
- Category: Hybrid
- Tags: lowcorr_r624_21, USA, TOP3000, delay1
- Status: PENDING
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: HTTP 429：重试次数耗尽
- Progress URL: —
- Updated: 2026-11-24T04:16:32.582382+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
