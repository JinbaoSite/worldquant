# 日内反转平滑

## Alpha

```
rank(-(close / open - 1))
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
| Sharpe | 1.69 | ≥ 1.25 | PASS |
| Fitness | 0.97 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.5583 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.5583 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.27 | ≥ 0.73 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1838 | 见平台检查（如有） | — |
| Turnover | 0.5583 | 见平台检查（如有） | — |
| Drawdown | 0.0909 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEnrA1
- Name: 日内反转平滑
- Category: Price Volume
- Tags: intraday_reversal10, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 隔离混合策略中的日内价格压力，并以衰减控制换手。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3R4dj92Ji59CaHBOVaH6Wcz
- Updated: 2026-10-15T05:56:13.251743+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
