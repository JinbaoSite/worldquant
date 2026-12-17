# 低相关多源组合 R624-22

## Alpha

```
(-0.65498639)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(free_cash_flow_reported_value / equity, 126), subindustry)),subindustry),4))+(0.28424824)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(debt/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))+(0.36754130)*scale(ts_decay_linear(group_neutralize((0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank((open - close) / (high - low + 0.001))),subindustry),10))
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
| Sharpe | 0.55 | ≥ 1.25 | FAIL |
| Fitness | 0.2 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1115 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1115 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.17 | ≥ 0.24 | FAIL |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0169 | 见平台检查（如有） | — |
| Turnover | 0.1115 | 见平台检查（如有） | — |
| Drawdown | 0.0917 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 9qlnw7Ye
- Name: 低相关多源组合 R624-22
- Category: Hybrid
- Tags: lowcorr_r624_22, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 新增回测未通过平台基础检查
- Progress URL: https://api.worldquantbrain.com/simulations/3Uuzg15L75e99ZWys6U58ez
- Updated: 2026-11-24T04:17:49.129867+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
