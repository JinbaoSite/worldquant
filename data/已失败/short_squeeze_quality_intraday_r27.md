# 空头拥挤质量与日内压力

## Alpha

```
(if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/3+(rank(ts_rank(operating_income/equity,126)))/3+(rank(-(close/open-1)))/3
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
| Sharpe | 3.07 | ≥ 1.25 | PASS |
| Fitness | 2.61 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1721 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1721 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.3 | ≥ 1.33 | PASS |
| SELF_CORRELATION | 0.7961 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1244 | 见平台检查（如有） | — |
| Turnover | 0.1721 | 见平台检查（如有） | — |
| Drawdown | 0.0297 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 9qEL3zG2
- Name: 空头拥挤质量与日内压力
- Category: Hybrid
- Tags: short_squeeze_quality_intraday_r27, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 历史可用空头拥挤信息与质量的组合已通过正式检查；进一步检验与其他经济信息的互补性。仅向前携带过去63日的信息，剩余缺失取中性秩，避免使用未来值。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":3.07},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.61},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1721},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1721},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.33,"value":2.3},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7961},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["1YjQaVYz",null,"EQUITY","USA","TOP3000",0.7961,2.61,0.1314,0.378,1.54,0.000696],["KPmjZ9zp",null,"EQUITY","USA","TOP3000",0.7442,2.87,0.1303,0.2173,2.22,0.001199],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7276,2.49,0.1017,0.1467,2.07,0.001387],["e76orVeM",null,"EQUITY","USA","TOP3000",0.7158,2.45,0.0796,0.1537,1.76,0.001036]],"min":null,"max":0.7961}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3DazEDdgQ56rbSw1eHFceUnL
- Updated: 2026-10-15T06:10:18.060044+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
