# 四源经济组合 07

## Alpha

```
0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(-equity/assets,subindustry))+0.25*(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))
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
| Sharpe | 2.98 | ≥ 1.25 | PASS |
| Fitness | 3.1 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1429 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1429 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.21 | ≥ 1.29 | PASS |
| SELF_CORRELATION | 0.8508 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1551 | 见平台检查（如有） | — |
| Turnover | 0.1429 | 见平台检查（如有） | — |
| Drawdown | 0.039 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 3qjLwrzP
- Name: 四源经济组合 07
- Category: Hybrid
- Tags: bt50_four_sources_07, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 leverage, cash_change；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.98},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":3.1},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1429},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1429},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.29,"value":2.21},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8508},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.8508,3.3,0.1481,0.1391,3.41,0.002129],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.8092,2.93,0.123,0.1259,2.9,0.001954],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.799,2.22,0.1117,0.167,1.82,0.001337],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.745,2.39,0.1099,0.1411,2.11,0.001557],["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.7094,2.03,0.0863,0.0434,1.69,0.003976]],"min":null,"max":0.8508}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2tDEQFgjT4hfcyAsVPx02dI
- Updated: 2026-10-15T11:21:21.859033+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
