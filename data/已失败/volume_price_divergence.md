# 量价背离反转

## Alpha

```
-rank(ts_corr(rank(close), rank(volume), 10))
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
| Sharpe | 0.65 | ≥ 1.25 | FAIL |
| Fitness | 0.22 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2213 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2213 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.02 | ≥ 0.28 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0245 | 见平台检查（如有） | — |
| Turnover | 0.2213 | 见平台检查（如有） | — |
| Drawdown | 0.0707 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: KPmjkXnE
- Name: 量价背离反转
- Category: Price Volume
- Tags: volume_price_divergence, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 价格上涨伴随交易量变化的短期背离。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1qUcAa4fl4HUckwKVdcYQBZ
- Updated: 2026-10-15T05:56:13.252624+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
