# 历史可用空头拥挤

## Alpha

```
(if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/1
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
| Sharpe | 0.55 | ≥ 1.25 | FAIL |
| Fitness | 0.34 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0485 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0485 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | 0.5 | 0.1 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | 0.5 | ≥ 0.24 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0473 | 见平台检查（如有） | — |
| Turnover | 0.0485 | 见平台检查（如有） | — |
| Drawdown | 0.1959 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA10EkRW
- Name: 历史可用空头拥挤
- Category: Hybrid
- Tags: short_squeeze_standalone_r27, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 历史可用空头拥挤信息与质量的组合已通过正式检查；进一步检验与其他经济信息的互补性。仅向前携带过去63日的信息，剩余缺失取中性秩，避免使用未来值。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/FAsKYeB84vkcDNV8jULzDs
- Updated: 2026-10-15T06:06:18.881727+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
