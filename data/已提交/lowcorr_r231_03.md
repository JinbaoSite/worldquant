# 低相关多源组合 R231-03

## Alpha

```
(-0.35590615)*scale(ts_decay_linear(group_neutralize((-rank(ts_corr(rank(close), rank(volume), 10))),subindustry),10))+(-0.12925863)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(relative_valuation_rank_derivative, 20), subindustry)),subindustry),10))+(0.14124882)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.25339478)*scale(ts_decay_linear(group_neutralize((ts_mean((0.2*(group_rank(-equity/assets,subindustry))+0.5*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.3*(rank(ts_rank(operating_income/equity,126)))), 3)),subindustry),10))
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
| Sharpe | 2.73 | ≥ 1.25 | PASS |
| Fitness | 1.88 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.21 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.21 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.05 | ≥ 1.18 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0995 | 见平台检查（如有） | — |
| Turnover | 0.21 | 见平台检查（如有） | — |
| Drawdown | 0.0332 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: Wjl7Ae3O
- Name: 低相关多源组合 R231-03
- Category: Hybrid
- Tags: lowcorr_r231_03, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/16eNNQfiK4DxbQQK3udzQzP
- Updated: 2026-11-19T08:41:25.460095+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
