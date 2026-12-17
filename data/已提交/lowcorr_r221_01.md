# 低相关多源组合 R221-01

## Alpha

```
(0.21470653)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-income/cap,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.35923104)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank((cashflow_op-income)/assets,subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.14394212)*scale(ts_decay_linear(group_neutralize(((if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2),subindustry),4))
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
| Sharpe | 2.59 | ≥ 1.25 | PASS |
| Fitness | 2.08 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1701 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1701 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.12 | ≥ 1.12 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.11 | 见平台检查（如有） | — |
| Turnover | 0.1701 | 见平台检查（如有） | — |
| Drawdown | 0.031 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: e7aLdmON
- Name: 低相关多源组合 R221-01
- Category: Hybrid
- Tags: lowcorr_r221_01, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数严格限制为 0.61。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/3RFztrauR4F9a8nOckIg9x6
- Updated: 2026-11-19T08:41:25.462093+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
