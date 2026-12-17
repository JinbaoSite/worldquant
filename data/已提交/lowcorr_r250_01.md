# 低相关多源组合 R250-01

## Alpha

```
(0.35348680)*scale(ts_decay_linear(group_neutralize(((rank(ts_rank(operating_income / equity, 126))) * (group_rank(ts_rank(cashflow_op / equity, 126), subindustry)) * (rank(-(close / open - 1)))),subindustry),10))+(-0.19731215)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_30 - implied_volatility_call_180, 20), subindustry)),subindustry),10))+(0.21270706)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(operating_income/cap,60),subindustry)),subindustry),4))+(-0.09381786)*scale(ts_decay_linear(group_neutralize((group_rank(ts_delay(close, 20) / ts_delay(close, 252), subindustry)),subindustry),10))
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
| Sharpe | 2.58 | ≥ 1.25 | PASS |
| Fitness | 1.95 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1508 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1508 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.4 | ≥ 1.12 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0863 | 见平台检查（如有） | — |
| Turnover | 0.1508 | 见平台检查（如有） | — |
| Drawdown | 0.0268 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: legx5xEO
- Name: 低相关多源组合 R250-01
- Category: Hybrid
- Tags: lowcorr_r250_01, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2pCMoCfIW4Tl9QIWTuNGtY0
- Updated: 2026-11-27T03:01:55.564470+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
