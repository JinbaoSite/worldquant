# 净利润权益回报趋势

## Alpha

```
group_rank(ts_rank(income / equity, 126), subindustry)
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
| Sharpe | 1.02 | ≥ 1.25 | FAIL |
| Fitness | 0.46 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0547 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0547 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.88 | ≥ 0.44 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0256 | 见平台检查（如有） | — |
| Turnover | 0.0547 | 见平台检查（如有） | — |
| Drawdown | 0.0328 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5KA0ezj
- Name: 净利润权益回报趋势
- Category: Fundamental
- Tags: net_roe_trend, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 净利润口径的盈利改善包含税负和融资费用信息。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2AoFl3eiW4QubL3b3wMB5Qy
- Updated: 2026-10-15T05:56:14.899703+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
