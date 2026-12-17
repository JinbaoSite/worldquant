# 低相关多源组合 R624-37

## Alpha

```
(0.17412508)*scale(ts_decay_linear(group_neutralize((((group_rank(sales/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(rank(-(close/open-1))))/3),subindustry),10))+(-0.39406307)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cash / assets, 126), subindustry)),subindustry),4))+(0.25529506)*scale(ts_decay_linear(group_neutralize((ts_mean((0.5*(group_rank(-equity/assets,subindustry))+0.3*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.2*(rank(-(close/open-1)))), 3)),subindustry),10))+(-0.51393679)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank((cashflow_op - income) / assets, 126), subindustry)),subindustry),4))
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
| Sharpe | 1.68 | ≥ 1.25 | PASS |
| Fitness | 1.13 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0813 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0813 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.24 | ≥ 0.73 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0567 | 见平台检查（如有） | — |
| Turnover | 0.0813 | 见平台检查（如有） | — |
| Drawdown | 0.043 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: KPg1bAKz
- Name: 低相关多源组合 R624-37
- Category: Hybrid
- Tags: lowcorr_r624_37, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2Yfp2ybu44KhbEzDSIKahhC
- Updated: 2026-11-24T04:26:17.238054+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
