# 空头拥挤与期权信息

## Alpha

```
(if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))/2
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
| Sharpe | 2.15 | ≥ 1.25 | PASS |
| Fitness | 1.66 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0844 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0844 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.78 | ≥ 0.93 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0749 | 见平台检查（如有） | — |
| Turnover | 0.0844 | 见平台检查（如有） | — |
| Drawdown | 0.0373 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA10ELQW
- Name: 空头拥挤与期权信息
- Category: Hybrid
- Tags: short_squeeze_option_r27, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 历史可用空头拥挤信息与质量的组合已通过正式检查；进一步检验与其他经济信息的互补性。仅向前携带过去63日的信息，剩余缺失取中性秩，避免使用未来值。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3Ja5pmgd34w1cr4ihHTRy2e
- Updated: 2026-10-15T06:09:29.546842+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
