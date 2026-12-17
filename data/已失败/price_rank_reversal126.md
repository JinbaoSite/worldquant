# 价格历史位置反转

## Alpha

```
group_rank(-ts_rank(close, 126), subindustry)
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
| Sharpe | 0.53 | ≥ 1.25 | FAIL |
| Fitness | 0.35 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0903 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0903 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.52 | ≥ 0.23 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0537 | 见平台检查（如有） | — |
| Turnover | 0.0903 | 见平台检查（如有） | — |
| Drawdown | 0.1448 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: YPxGpvao
- Name: 价格历史位置反转
- Category: Price Volume
- Tags: price_rank_reversal126, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 直接检验中期价格位置回归，区分预期盈利收益率中的价格成分。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4gcDwecqM4r9ba34vGmJmaF
- Updated: 2026-10-15T05:56:14.711933+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
