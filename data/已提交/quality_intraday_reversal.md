# 盈利质量与日内反转混合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.61 | ≥ 1.25 | PASS |
| Fitness | 1.54 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.378 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.378 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.02 | ≥ 1.13 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1314 | 见平台检查（如有） | — |
| Turnover | 0.378 | 见平台检查（如有） | — |
| Drawdown | 0.035 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjQaVYz
- Name: 盈利质量与日内反转混合
- Category: Hybrid
- Tags: quality_intraday_reversal, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 用慢速盈利质量信号与日内反转混合，尝试降低纯反转的换手。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1LrMKtfMb4x2cLWAuTcEcFu
- Updated: 2026-10-15T05:56:12.891719+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
