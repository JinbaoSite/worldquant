# 杠杆质量—SECTOR

## Alpha

```
0.5*(rank(-equity/assets))+0.5*(rank(ts_rank(operating_income/equity,126)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Sector |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.53 | ≥ 1.25 | PASS |
| Fitness | 1.43 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0362 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0362 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.32 | ≥ 0.66 | PASS |
| SELF_CORRELATION | 0.9022 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1088 | 见平台检查（如有） | — |
| Turnover | 0.0362 | 见平台检查（如有） | — |
| Drawdown | 0.0636 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjQWpdz
- Name: 杠杆质量—SECTOR
- Category: Hybrid
- Tags: leverage_quality_sector_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.53},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.43},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.0362},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.0362},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.66,"value":1.32},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9022},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.9022,2.03,0.0863,0.0434,1.69,0.003976],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7393,1.36,0.1143,0.141,1.22,0.001622],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.7378,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.9022}}}
- Progress URL: https://api.worldquantbrain.com/simulations/RwkHDglW4TDcnu136235OF7
- Updated: 2026-10-15T05:56:16.033030+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
