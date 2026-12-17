# 低相关多源组合 R230-06

## Alpha

```
(-0.08426644)*scale(ts_decay_linear(group_neutralize((ts_mean(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/2), 3)),subindustry),10))+(0.23321601)*scale(ts_decay_linear(group_neutralize((ts_mean(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(group_rank(sales/assets,subindustry))/2), 3)),subindustry),4))+(0.26377580)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-income/cap,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(-0.12911352)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(cashflow_efficiency_rank_derivative, 20), subindustry)),subindustry),10))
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
| Sharpe | 2.56 | ≥ 1.25 | PASS |
| Fitness | 2.24 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0981 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0981 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.81 | ≥ 1.11 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0953 | 见平台检查（如有） | — |
| Turnover | 0.0981 | 见平台检查（如有） | — |
| Drawdown | 0.0266 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: lealX9E8
- Name: 低相关多源组合 R230-06
- Category: Hybrid
- Tags: lowcorr_r230_06, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/3XrqDZeWg4Ax9Ia11iIexOtI
- Updated: 2026-11-19T08:41:25.462935+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
