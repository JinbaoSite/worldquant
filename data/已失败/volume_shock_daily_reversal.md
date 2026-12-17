# 放量日收益反转

## Alpha

```
trade_when(volume > adv20, rank(-returns), -1)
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
| Sharpe | 1.08 | ≥ 1.25 | FAIL |
| Fitness | 0.52 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.245 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.245 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.1 | ≥ 0.47 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0566 | 见平台检查（如有） | — |
| Turnover | 0.245 | 见平台检查（如有） | — |
| Drawdown | 0.053 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: MP0oxna8
- Name: 放量日收益反转
- Category: Price Volume
- Tags: volume_shock_daily_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 放量时更新反转仓位，其他日期维持，以检验流动性冲击后的回归并控制换手。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/zHOCz7jR4PBb2YG8mjmmyi
- Updated: 2026-10-15T05:56:14.363268+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
