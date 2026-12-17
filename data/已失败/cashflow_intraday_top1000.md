# 现金流质量与日内反转（TOP1000）

## Alpha

```
0.5 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry) + 0.5 * rank(-(close / open - 1))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP1000 |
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
| Sharpe | 1.31 | ≥ 1.25 | PASS |
| Fitness | 0.81 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1364 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1364 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.54 | ≥ 0.69 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0526 | 见平台检查（如有） | — |
| Turnover | 0.1364 | 见平台检查（如有） | — |
| Drawdown | 0.0348 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 3qjZ7JxZ
- Name: 现金流质量与日内反转（TOP1000）
- Category: Hybrid
- Tags: cashflow_intraday_top1000, USA, TOP1000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 已有TOP3000实测信号在较高流动性TOP1000股票池的适用性检验；按独立回测和平台自相关规则决定是否提交。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2jDmbhbk44ojaeWw85wp6ic
- Updated: 2026-10-15T05:56:14.712374+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
