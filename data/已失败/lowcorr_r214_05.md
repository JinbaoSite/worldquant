# 低相关多源组合 R214-05

## Alpha

```
(0.21409189)*scale(ts_decay_linear(group_neutralize(((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) - 0.5) * rank(cap)),subindustry),4))+(0.13443036)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))+(0.17955572)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(news_dividend_yield,subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.22986938)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-equity / assets, subindustry))+0.5*(rank((vwap-close)/vwap))),subindustry),10))+(0.11984364)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(cash/assets,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 0.22 | ≥ 1.25 | FAIL |
| Fitness | 0.03 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.9147 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.9147 | ≤ 0.7 | FAIL |
| CONCENTRATED_WEIGHT | — | 平台检查 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | -0.29 | ≥ 0.1 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0185 | 见平台检查（如有） | — |
| Turnover | 0.9147 | 见平台检查（如有） | — |
| Drawdown | 0.0996 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: Jj8bK6vn
- Name: 低相关多源组合 R214-05
- Category: Hybrid
- Tags: lowcorr_r214_05, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数限制为 0.63。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 新增回测指标未通过，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3J8cXN6rW4S9bF6BDs7FOQh
- Updated: 2026-11-17T02:15:40.057121+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
