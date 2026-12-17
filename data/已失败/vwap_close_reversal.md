# 收盘偏离均价反转

## Alpha

```
rank((vwap - close) / vwap)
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
| Sharpe | 1.62 | ≥ 1.25 | PASS |
| Fitness | 0.77 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.5562 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.5562 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.84 | ≥ 0.7 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1266 | 见平台检查（如有） | — |
| Turnover | 0.5562 | 见平台检查（如有） | — |
| Drawdown | 0.0799 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYMqREW
- Name: 收盘偏离均价反转
- Category: Price Volume
- Tags: vwap_close_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 收盘相对成交均价偏低，检验短期价格压力恢复。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/205Hng9xz4pgbBQ1c6vMjGVx
- Updated: 2026-10-15T05:56:12.892788+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
