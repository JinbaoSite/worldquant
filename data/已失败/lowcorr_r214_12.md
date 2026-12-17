# 低相关多源组合 R214-12

## Alpha

```
(0.07267456)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(beta_last_360_days_spy,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.30206998)*scale(ts_decay_linear(group_neutralize((0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))),subindustry),10))+(0.15920469)*scale(ts_decay_linear(group_neutralize(((if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2),subindustry),4))+(0.72719014)*scale(ts_decay_linear(group_neutralize((group_rank(-ts_rank(receivable / sales, 126), subindustry)),subindustry),4))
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
| Sharpe | 2.5 | ≥ 1.25 | PASS |
| Fitness | 1.73 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1839 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1839 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | 1.57 | ≥ 1.08 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0885 | 见平台检查（如有） | — |
| Turnover | 0.1839 | 见平台检查（如有） | — |
| Drawdown | 0.0421 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1xkdOze
- Name: 低相关多源组合 R214-12
- Category: Hybrid
- Tags: lowcorr_r214_12, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数限制为 0.63。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 新增回测指标未通过，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/e56cA4zd5bQckJR9WDsxYT
- Updated: 2026-11-17T02:21:48.881108+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
