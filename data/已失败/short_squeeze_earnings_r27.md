# 空头拥挤与盈利预期

## Alpha

```
(if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_rank(est_eps/close,126),subindustry))/2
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
| Sharpe | 1.82 | ≥ 1.25 | PASS |
| Fitness | 1.47 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.125 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.125 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.46 | ≥ 0.79 | PASS |
| SELF_CORRELATION | 0.9364 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.082 | 见平台检查（如有） | — |
| Turnover | 0.125 | 见平台检查（如有） | — |
| Drawdown | 0.0508 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78oE2jOQ
- Name: 空头拥挤与盈利预期
- Category: Hybrid
- Tags: short_squeeze_earnings_r27, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 历史可用空头拥挤信息与质量的组合已通过正式检查；进一步检验与其他经济信息的互补性。仅向前携带过去63日的信息，剩余缺失取中性秩，避免使用未来值。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.82},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.47},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.125},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.125},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.79,"value":1.46},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9364},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.9364,1.61,0.0633,0.1307,1.12,0.000968],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7389,1.9,0.0794,0.1311,1.48,0.001212],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7191,2.14,0.0756,0.1222,1.66,0.001238]],"min":null,"max":0.9364}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1OXxFgZj4X1c5Nsip9FNwL
- Updated: 2026-10-15T06:06:50.016431+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
