# 低相关多源组合 R221-07

## Alpha

```
(0.65428157)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_rank(operating_income/equity,126)))+0.5*group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))),subindustry),10))+(-0.29211594)*scale(ts_decay_linear(group_neutralize((rank(-ts_mean(open / ts_delay(close, 1) - 1, 5))),subindustry),10))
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
| Sharpe | 2.44 | ≥ 1.25 | PASS |
| Fitness | 1.69 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2031 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2031 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.48 | ≥ 1.06 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0975 | 见平台检查（如有） | — |
| Turnover | 0.2031 | 见平台检查（如有） | — |
| Drawdown | 0.0589 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78YJadex
- Name: 低相关多源组合 R221-07
- Category: Hybrid
- Tags: lowcorr_r221_07, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数严格限制为 0.61。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/3Z9MzecGl5hB9HM2Utl008R
- Updated: 2026-11-19T08:41:25.467193+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
