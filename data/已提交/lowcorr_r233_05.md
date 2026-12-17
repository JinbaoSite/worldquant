# 低相关多源组合 R233-05

## Alpha

```
(0.44630689)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_mean(implied_volatility_call_30-implied_volatility_put_30,5)))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.04927464)*scale(ts_decay_linear(group_neutralize((group_rank(-ts_rank(close, 126), subindustry)),subindustry),10))+(0.17332402)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets,subindustry))+0.5*(group_rank(-equity/assets,subindustry))),subindustry),4))+(-0.21771190)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-cash/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))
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
| Sharpe | 2.49 | ≥ 1.25 | PASS |
| Fitness | 1.72 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2028 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2028 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.46 | ≥ 1.08 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0968 | 见平台检查（如有） | — |
| Turnover | 0.2028 | 见平台检查（如有） | — |
| Drawdown | 0.0336 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: rK70wxg8
- Name: 低相关多源组合 R233-05
- Category: Hybrid
- Tags: lowcorr_r233_05, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1QP8S21Yq4BVbNC2g2eKaLy
- Updated: 2026-11-24T03:52:45.964160+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
