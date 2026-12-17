# 低相关多源组合 R264-09

## Alpha

```
(-0.39545127)*scale(ts_decay_linear(group_neutralize((-rank(ts_corr(rank(close), rank(volume), 10))),subindustry),10))+(0.14877504)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(group_rank(-equity/assets,subindustry))),subindustry),4))+(0.30238763)*scale(ts_decay_linear(group_neutralize((trade_when(volume > 1.5 * adv20, rank(-(close / ts_delay(close, 3) - 1)), -1)),subindustry),10))+(0.18810276)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_rank(operating_income/equity,126)))+0.5*group_rank(-(close/open-1),bucket(rank(adv20*close),range="0,1,0.1"))),subindustry),10))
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
| Sharpe | 2.41 | ≥ 1.25 | PASS |
| Fitness | 1.5 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2004 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2004 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.91 | ≥ 1.04 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0776 | 见平台检查（如有） | — |
| Turnover | 0.2004 | 见平台检查（如有） | — |
| Drawdown | 0.0235 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2V8AO79
- Name: 低相关多源组合 R264-09
- Category: Hybrid
- Tags: lowcorr_r264_09, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/JKLth6Ig4uncnfSTVnzOpc
- Updated: 2026-12-01T03:03:04.230241+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
