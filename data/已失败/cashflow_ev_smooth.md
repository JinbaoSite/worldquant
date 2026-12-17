# 现金流估值平滑

## Alpha

```
group_rank(ts_rank(cashflow_op / enterprise_value, 252), subindustry)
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
| Sharpe | 1.05 | ≥ 1.25 | FAIL |
| Fitness | 0.64 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0799 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0799 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.03 | ≥ 0.45 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0468 | 见平台检查（如有） | — |
| Turnover | 0.0799 | 见平台检查（如有） | — |
| Drawdown | 0.0584 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO35xNz
- Name: 现金流估值平滑
- Category: Fundamental
- Tags: cashflow_ev_smooth, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 现金流估值126日接近门槛，扩大历史尺度并平滑以降低换手噪声。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3MtUipcD65es9Il16jvYJh1W
- Updated: 2026-10-15T05:56:12.892981+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
