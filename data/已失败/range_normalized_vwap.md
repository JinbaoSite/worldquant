# 振幅标准化均价压力

## Alpha

```
rank((vwap - close) / (high - low + 0.001))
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
| Sharpe | 1.77 | ≥ 1.25 | PASS |
| Fitness | 0.76 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.5416 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.5416 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.06 | ≥ 0.77 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1005 | 见平台检查（如有） | — |
| Turnover | 0.5416 | 见平台检查（如有） | — |
| Drawdown | 0.0784 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RRAnrxez
- Name: 振幅标准化均价压力
- Category: Price Volume
- Tags: range_normalized_vwap, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以日内振幅衡量收盘价格压力，减少高波动股票支配。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/Z9p034wg5bE8P9Z6wubLYl
- Updated: 2026-10-15T05:56:14.363487+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
