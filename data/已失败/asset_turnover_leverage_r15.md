# 资产周转与杠杆风险

## Alpha

```
0.5*(group_rank(sales/assets,subindustry))+0.5*(group_rank(-equity/assets,subindustry))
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
| Sharpe | 1.39 | ≥ 1.25 | PASS |
| Fitness | 1.11 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0208 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0208 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.73 | ≥ 0.6 | PASS |
| SELF_CORRELATION | 0.8695 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0797 | 见平台检查（如有） | — |
| Turnover | 0.0208 | 见平台检查（如有） | — |
| Drawdown | 0.0587 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: omoMWdnv
- Name: 资产周转与杠杆风险
- Category: Hybrid
- Tags: asset_turnover_leverage_r15, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 资产使用效率已显示与日内定价偏离的互补性，本候选检验其与其他经济信息的组合或流动性范围适用性；需重新检查自相关。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.39},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.11},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.0208},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.0208},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.6,"value":0.73},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8695},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.8695,2.03,0.0863,0.0434,1.69,0.003976],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7281,1.95,0.0894,0.1421,1.55,0.001259],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7099,1.36,0.1143,0.141,1.22,0.001622]],"min":null,"max":0.8695}}}
- Progress URL: https://api.worldquantbrain.com/simulations/m9vcia9g5icbzT8Uo6LhTw
- Updated: 2026-10-15T05:56:15.863002+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
