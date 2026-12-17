# 五日反转基准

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
| Decay | 10 |
| Truncation | 0.08 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.26 | ≥ 1.25 | PASS |
| Fitness | 0.78 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2793 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2793 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.73 | ≥ 0.55 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1062 | 见平台检查（如有） | — |
| Turnover | 0.2793 | 见平台检查（如有） | — |
| Drawdown | 0.0736 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wp9Mzd1x
- Name: 五日反转基准
- Category: Price Volume
- Tags: round1, baseline_reversal_5_decay10, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 先前连接测试的基准因子，用于比较降低换手前后的结果。
- Submission: 此前真实提交返回 HTTP 403：LOW_FITNESS；未提交成功
- Progress URL: —
- Updated: 2026-10-15T02:32:41.593693+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
