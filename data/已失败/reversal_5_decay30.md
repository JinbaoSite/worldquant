# 五日反转低换手

## Alpha

```
-rank(ts_delta(close, 5))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 30 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.0 | ≥ 1.25 | FAIL |
| Fitness | 0.74 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1689 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1689 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.46 | ≥ 0.43 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0931 | 见平台检查（如有） | — |
| Turnover | 0.1689 | 见平台检查（如有） | — |
| Drawdown | 0.1254 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2eb9w7O
- Name: 五日反转低换手
- Category: Price Volume
- Tags: round1, reversal_5_decay30, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 针对先前反转因子的 Fitness 失败，提高衰减以检验换手下降后的效果。
- Submission: 未达回测提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2eZ0FOgUL4i8aNOUv7DW0ex
- Updated: 2026-10-15T02:39:34.558508+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
