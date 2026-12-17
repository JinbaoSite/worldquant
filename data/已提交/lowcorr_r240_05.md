# 低相关多源组合 R240-05

## Alpha

```
(0.18032142)*scale(ts_decay_linear(group_neutralize((ts_mean(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(group_rank(-equity/assets,subindustry))/2), 3)),subindustry),4))+(0.53433324)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_rank((sales-cogs)/assets,126),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(-0.27078846)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-(anl4_afv4_eps_high-anl4_afv4_eps_low)/abs(anl4_afv4_eps_mean),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(-0.07156863)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(earnings_certainty_rank_derivative, 20), subindustry)),subindustry),10))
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
| Sharpe | 2.46 | ≥ 1.25 | PASS |
| Fitness | 2.03 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1063 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1063 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.72 | ≥ 1.07 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0853 | 见平台检查（如有） | — |
| Turnover | 0.1063 | 见平台检查（如有） | — |
| Drawdown | 0.0248 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1LjdGgW
- Name: 低相关多源组合 R240-05
- Category: Hybrid
- Tags: lowcorr_r240_05, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1oHXnG28U4pka7Ow1A5ZFk
- Updated: 2026-11-26T13:53:32.986788+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
