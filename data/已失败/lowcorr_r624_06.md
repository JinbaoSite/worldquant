# 低相关多源组合 R624-06

## Alpha

```
(0.22512742)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps/close,63),subindustry)),subindustry),4))+(-0.31653800)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(est_cashflow_op/cap,60),subindustry)),subindustry),4))+(0.20774921)*scale(ts_decay_linear(group_neutralize(((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(rank(ts_rank(operating_income/equity,126)))/2),subindustry),4))+(0.16634004)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),30))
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
| Sharpe | 2.3 | ≥ 1.25 | PASS |
| Fitness | 1.44 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2234 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2234 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.6 | ≥ 1.0 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0873 | 见平台检查（如有） | — |
| Turnover | 0.2234 | 见平台检查（如有） | — |
| Drawdown | 0.0336 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YWMgPaW
- Name: 低相关多源组合 R624-06
- Category: Hybrid
- Tags: lowcorr_r624_06, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 新增回测与 ACTIVE 的日 PnL 绝对相关超过 0.7
- Progress URL: https://api.worldquantbrain.com/simulations/aqjhA7Uz4GNbUa1bpusvINl
- Updated: 2026-11-24T04:03:39.234712+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
