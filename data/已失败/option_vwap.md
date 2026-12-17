# 期权信息与均价反转

## Alpha

```
0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * rank((vwap - close) / vwap)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.07 | ≥ 1.25 | PASS |
| Fitness | 1.48 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1627 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1627 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.6 | ≥ 0.9 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0836 | 见平台检查（如有） | — |
| Turnover | 0.1627 | 见平台检查（如有） | — |
| Drawdown | 0.0319 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 6XAvEb5L
- Name: 期权信息与均价反转
- Category: Hybrid
- Tags: option_vwap, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 单信号日PnL线性组合显示潜在分散价值；这是筛选假设，实际结果以重新回测及平台提交检查为准。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4EphjreOn50y9PRrQpuHGNg
- Updated: 2026-10-15T05:56:13.582102+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
