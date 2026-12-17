# 资产效率杠杆与美元压力

## Alpha

```
(group_rank(sales/assets,subindustry))/3+(group_rank(-equity/assets,subindustry))/3+(group_rank(open-close,subindustry))/3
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
| Sharpe | 1.96 | ≥ 1.25 | PASS |
| Fitness | 1.69 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1423 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1423 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.4 | ≥ 0.85 | PASS |
| SELF_CORRELATION | 0.8462 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1055 | 见平台检查（如有） | — |
| Turnover | 0.1423 | 见平台检查（如有） | — |
| Drawdown | 0.0469 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78oE3xP1
- Name: 资产效率杠杆与美元压力
- Category: Hybrid
- Tags: efficiency_leverage_dollar_r21, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 在资产周转、财务质量与价格压力组合基础上检验美元压力度量及杠杆信息的互补性。参考公开价格压力示例：https://worldquantbrain.com/vi/alpha-examples；所有结果重新回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.96},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.69},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1423},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1423},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.85,"value":1.4},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8462},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.8462,2.03,0.0863,0.0434,1.69,0.003976],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7899,1.95,0.0894,0.1421,1.55,0.001259],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.7774,2.93,0.123,0.1259,2.9,0.001954],["58jojRr5",null,"EQUITY","USA","TOP3000",0.7398,2.17,0.1016,0.1237,1.96,0.001643],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7388,1.36,0.1143,0.141,1.22,0.001622]],"min":null,"max":0.8462}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4idVuv6E14P29iSbkW5ukh2
- Updated: 2026-10-15T05:56:16.403123+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
