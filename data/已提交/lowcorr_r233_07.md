# 低相关多源组合 R233-07

## Alpha

```
(0.29400318)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(cash_st/assets,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.34974184)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets,subindustry))+0.5*(group_rank(ts_rank(cashflow_op/equity,126),subindustry))),subindustry),4))+(0.22562319)*scale(ts_decay_linear(group_neutralize(((if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/2),subindustry),10))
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
| Sharpe | 2.4 | ≥ 1.25 | PASS |
| Fitness | 1.98 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.119 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.119 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.43 | ≥ 1.04 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0855 | 见平台检查（如有） | — |
| Turnover | 0.119 | 见平台检查（如有） | — |
| Drawdown | 0.0252 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wpoNkmV6
- Name: 低相关多源组合 R233-07
- Category: Hybrid
- Tags: lowcorr_r233_07, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/8fxQj7nj4Rycu9IhXh4Ab9
- Updated: 2026-11-30T03:03:25.146129+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
