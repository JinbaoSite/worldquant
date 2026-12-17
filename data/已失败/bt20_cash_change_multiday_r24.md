# 现金流价值变化与多日压力

## Alpha

```
(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/2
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
| Sharpe | 1.87 | ≥ 1.25 | PASS |
| Fitness | 1.48 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1622 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1622 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.31 | ≥ 0.81 | PASS |
| SELF_CORRELATION | 0.8859 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1013 | 见平台检查（如有） | — |
| Turnover | 0.1622 | 见平台检查（如有） | — |
| Drawdown | 0.0449 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 0mj0ZlmK
- Name: 现金流价值变化与多日压力
- Category: Hybrid
- Tags: bt20_cash_change_multiday_r24, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营现金流企业价值比的标准化变化已通过平台正式检查，本候选检验其与其他经济信息的互补性；组合必须重新回测和检查，不沿用单一来源的资格。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.87},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.48},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1622},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1622},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.81,"value":1.31},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8859},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.8859,1.71,0.0791,0.162,1.19,0.000977],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7833,1.87,0.1013,0.1907,1.36,0.001062],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.7376,2.22,0.1117,0.167,1.82,0.001337],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7062,1.61,0.0633,0.1307,1.12,0.000968]],"min":null,"max":0.8859}}}
- Progress URL: https://api.worldquantbrain.com/simulations/23NPZjezn5aKbUMkKAbKhGj
- Updated: 2026-10-15T11:21:21.873265+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
