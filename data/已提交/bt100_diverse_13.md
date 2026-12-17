# 5源组合：期权、效率、均价

## Alpha

```
0.20000000*(rank(ts_rank(operating_income/equity,126)))+0.20000000*(rank(-(close/open-1)))+0.20000000*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.20000000*(group_rank(sales/assets,subindustry))+0.20000000*(rank((vwap-close)/vwap))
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
| Sharpe | 2.67 | ≥ 1.25 | PASS |
| Fitness | 2.28 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1749 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1749 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.47 | ≥ 1.16 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1271 | 见平台检查（如有） | — |
| Turnover | 0.1749 | 见平台检查（如有） | — |
| Drawdown | 0.0363 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 9qE0aW5d
- Name: 5源组合：期权、效率、均价
- Category: Hybrid
- Tags: bt100_diverse_13, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 以盈利质量和日内反转为基础，加入期权、效率、均价信息。采用事先固定的等权组合检验回测表现，未验证样本外收益或候选间独立性。
- Submission: 顺序提交 最终查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/vNVr65Kl4k0bR3fxVZDHvz
- Updated: 2026-10-15T11:21:21.863435+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
