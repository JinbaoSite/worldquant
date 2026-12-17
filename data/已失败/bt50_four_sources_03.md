# 四源经济组合 03

## Alpha

```
0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(-equity/assets,subindustry))+0.25*(group_rank(sales/assets,subindustry))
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
| Sharpe | 2.32 | ≥ 1.25 | PASS |
| Fitness | 2.28 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0998 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0998 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.58 | ≥ 1.0 | PASS |
| SELF_CORRELATION | 0.8774 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1207 | 见平台检查（如有） | — |
| Turnover | 0.0998 | 见平台检查（如有） | — |
| Drawdown | 0.0412 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: LL5JVEn9
- Name: 四源经济组合 03
- Category: Hybrid
- Tags: bt50_four_sources_03, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 leverage, efficiency；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.32},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.28},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.0998},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.0998},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.0,"value":1.58},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8774},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.8774,2.03,0.0863,0.0434,1.69,0.003976],["58jojRr5",null,"EQUITY","USA","TOP3000",0.8739,2.17,0.1016,0.1237,1.96,0.001643],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.8497,1.95,0.0894,0.1421,1.55,0.001259],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.8411,2.93,0.123,0.1259,2.9,0.001954],["9qE0aW5d",null,"EQUITY","USA","TOP3000",0.7195,2.67,0.1271,0.1749,2.28,0.001453]],"min":null,"max":0.8774}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3hl3fC6r84nFbQr101NHkw1A
- Updated: 2026-10-15T11:21:21.871035+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
