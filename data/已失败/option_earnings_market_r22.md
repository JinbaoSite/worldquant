# 市场中性期权与盈利预期

## Alpha

```
0.5*(rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20)))+0.5*(rank(ts_rank(est_eps/close,126)))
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
| Sharpe | 1.04 | ≥ 1.25 | FAIL |
| Fitness | 0.86 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0718 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0718 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.63 | ≥ 0.45 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0851 | 见平台检查（如有） | — |
| Turnover | 0.0718 | 见平台检查（如有） | — |
| Drawdown | 0.0971 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: leaO5aJ8
- Name: 市场中性期权与盈利预期
- Category: Hybrid
- Tags: option_earnings_market_r22, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验不同信息来源、期权期限和股票池的经济含义差异，实际收益及独立性以重新回测和平台提交检查为准。
- Submission: 未满足本次新增且回测通过要求
- Progress URL: https://api.worldquantbrain.com/simulations/EiQXifm24zocDQq0yCi9Ic
- Updated: 2026-11-12T09:49:24.903865+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
