# 空头拥挤回补风险与intraday

## Alpha

```
0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 1.71 | ≥ 1.25 | PASS |
| Fitness | 1.08 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.4099 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.4099 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.26 | ≥ 0.74 | PASS |
| SELF_CORRELATION | 0.7112 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.163 | 见平台检查（如有） | — |
| Turnover | 0.4099 | 见平台检查（如有） | — |
| Drawdown | 0.0909 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2ebxAN9
- Name: 空头拥挤回补风险与intraday
- Category: Hybrid
- Tags: short_squeeze_intraday_r17, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 高空头拥挤可能带来回补风险溢价；只使用过去63日可获得的数据向前填充，仍缺失时赋中性秩，避免缺失数据缩小整个组合覆盖。检验假说而非假定溢价存在。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.71},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.08},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.4099},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.4099},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.74,"value":1.26},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7112},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["vRO3m59d",null,"EQUITY","USA","TOP3000",0.7112,1.83,0.0662,0.1554,1.19,0.000852]],"min":null,"max":0.7112}}}
- Progress URL: https://api.worldquantbrain.com/simulations/R3rUfas14Iz9nTjJos80VV
- Updated: 2026-10-15T05:56:16.607642+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
