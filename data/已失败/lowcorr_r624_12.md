# 低相关多源组合 R624-12

## Alpha

```
(-0.29177289)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))+(0.44630689)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_mean(implied_volatility_call_30-implied_volatility_put_30,5)))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.22104852)*scale(ts_decay_linear(group_neutralize(((if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2),subindustry),4))+(-0.33655687)*scale(ts_decay_linear(group_neutralize((group_rank(-ts_rank(receivable / sales, 126), subindustry)),subindustry),4))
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
| Sharpe | 1.39 | ≥ 1.25 | PASS |
| Fitness | 0.68 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1884 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1884 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.84 | ≥ 0.6 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0456 | 见平台检查（如有） | — |
| Turnover | 0.1884 | 见平台检查（如有） | — |
| Drawdown | 0.0289 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5aGxqqJ
- Name: 低相关多源组合 R624-12
- Category: Hybrid
- Tags: lowcorr_r624_12, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 新增回测未通过平台基础检查
- Progress URL: https://api.worldquantbrain.com/simulations/1oNP09atO54iaJk19SwRfebR
- Updated: 2026-11-24T04:11:48.769306+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
