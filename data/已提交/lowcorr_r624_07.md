# 低相关多源组合 R624-07

## Alpha

```
(0.04858667)*scale(ts_decay_linear(group_neutralize((ts_mean(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(group_rank(sales/assets,subindustry))/2), 3)),subindustry),4))+(-0.16504541)*scale(ts_decay_linear(group_neutralize((0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry) + 0.5 * rank(-(close / open - 1))),subindustry),10))+(0.25056851)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_cashflow_op / cap, 126), subindustry)),subindustry),4))+(0.07102149)*scale(ts_decay_linear(group_neutralize((group_rank(-ts_std_dev(returns, 60), subindustry)),subindustry),10))+(0.11770735)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))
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
| Sharpe | 1.98 | ≥ 1.25 | PASS |
| Fitness | 1.37 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1855 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1855 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.43 | ≥ 0.86 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0888 | 见平台检查（如有） | — |
| Turnover | 0.1855 | 见平台检查（如有） | — |
| Drawdown | 0.0374 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: akapO9mW
- Name: 低相关多源组合 R624-07
- Category: Hybrid
- Tags: lowcorr_r624_07, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/xy2v5cpF4iuaxn1aZOXE5J6
- Updated: 2026-11-24T04:26:17.232851+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
