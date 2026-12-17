# 低相关多源组合 R221-04

## Alpha

```
(-0.38556867)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_rank(sales/assets,126),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.07219486)*scale(ts_decay_linear(group_neutralize((group_rank(-ts_rank(close, 126), subindustry)),subindustry),10))+(0.13741375)*scale(ts_decay_linear(group_neutralize((((group_rank(sales/assets,subindustry))+(group_rank(-equity/assets,subindustry))+(rank(-(close/open-1))))/3),subindustry),10))+(0.37618566)*scale(ts_decay_linear(group_neutralize((0.5*rank(ts_rank(operating_income/equity,63))+0.5*(rank(-(close/open-1)))),subindustry),10))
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
| Sharpe | 2.51 | ≥ 1.25 | PASS |
| Fitness | 2.15 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0982 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0982 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.75 | ≥ 1.09 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0914 | 见平台检查（如有） | — |
| Turnover | 0.0982 | 见平台检查（如有） | — |
| Drawdown | 0.0367 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1xkgqbw
- Name: 低相关多源组合 R221-04
- Category: Hybrid
- Tags: lowcorr_r221_04, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数严格限制为 0.61。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/4zQPeA3Qb4H2c0UIFeBnNDw
- Updated: 2026-11-19T08:41:25.464522+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
