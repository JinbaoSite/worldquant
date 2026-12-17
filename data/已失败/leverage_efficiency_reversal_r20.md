# 杠杆资产效率与多日压力

## Alpha

```
zscore(group_rank(-equity/assets,subindustry))+zscore(group_rank(sales/assets,subindustry))+zscore(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))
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
| Sharpe | 1.95 | ≥ 1.25 | PASS |
| Fitness | 1.81 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1065 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1065 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.24 | ≥ 0.84 | PASS |
| SELF_CORRELATION | 0.7941 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1077 | 见平台检查（如有） | — |
| Turnover | 0.1065 | 见平台检查（如有） | — |
| Drawdown | 0.0539 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA102NOq
- Name: 杠杆资产效率与多日压力
- Category: Hybrid
- Tags: leverage_efficiency_reversal_r20, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 减少与既有质量盈利预期组合共同的信息，检验杠杆、期权、现金流或资产效率与不同价格压力周期的互补性。所有候选重新回测，独立性由平台检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.95},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.81},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1065},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1065},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.84,"value":1.24},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7941},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.7941,2.03,0.0863,0.0434,1.69,0.003976],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7569,1.36,0.1143,0.141,1.22,0.001622],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7404,1.95,0.0894,0.1421,1.55,0.001259],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.739,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.7941}}}
- Progress URL: https://api.worldquantbrain.com/simulations/34tZz7fvS4IS9Hd18DyCPee1
- Updated: 2026-10-15T05:56:16.404455+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
