# 市场中性期权与杠杆风险

## Alpha

```
0.5*(rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20)))+0.5*(rank(-equity/assets))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Market |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.42 | ≥ 1.25 | PASS |
| Fitness | 1.3 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0457 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0457 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.87 | ≥ 0.61 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1054 | 见平台检查（如有） | — |
| Turnover | 0.0457 | 见平台检查（如有） | — |
| Drawdown | 0.0678 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1xZmzYX
- Name: 市场中性期权与杠杆风险
- Category: Hybrid
- Tags: option_leverage_market_r22, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 检验不同信息来源、期权期限和股票池的经济含义差异，实际收益及独立性以重新回测和平台提交检查为准。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1Bit0jgYl4EE9V6SIf5IfF2
- Updated: 2026-11-17T02:23:19.797579+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
