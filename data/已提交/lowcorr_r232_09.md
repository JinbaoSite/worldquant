# 低相关多源组合 R232-09

## Alpha

```
(0.17388137)*scale(ts_decay_linear(group_neutralize((ts_mean(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(group_rank(-equity/assets,subindustry))/2), 3)),subindustry),4))+(-0.24056921)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.3*(rank(ts_rank(operating_income/equity,126)))+0.2*(rank(-(close/open-1)))),subindustry),10))+(0.14550645)*scale(ts_decay_linear(group_neutralize((rank((open - close) / (high - low + 0.001))),subindustry),10))+(0.52654136)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_rank(income_tax/income_beforeextra,126),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 2.43 | ≥ 1.25 | PASS |
| Fitness | 1.71 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1565 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1565 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.23 | ≥ 1.05 | PASS |
| UNITS | — | 平台检查 | WARNING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0773 | 见平台检查（如有） | — |
| Turnover | 0.1565 | 见平台检查（如有） | — |
| Drawdown | 0.026 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1xQWlGl
- Name: 低相关多源组合 R232-09
- Category: Hybrid
- Tags: lowcorr_r232_09, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/3FtSKS6Xd4OAaC01dAfGmd4b
- Updated: 2026-11-24T03:58:24.983262+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
