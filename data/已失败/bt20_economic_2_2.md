# 经济信号组合 2-2

## Alpha

```
0.2*(group_rank(sales/assets,subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))+0.3*(rank(-(close/open-1)))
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
| Sharpe | 2.39 | ≥ 1.25 | PASS |
| Fitness | 2.09 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1153 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1153 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.71 | ≥ 1.03 | PASS |
| SELF_CORRELATION | 0.9628 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0956 | 见平台检查（如有） | — |
| Turnover | 0.1153 | 见平台检查（如有） | — |
| Drawdown | 0.0485 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjEqAXQ
- Name: 经济信号组合 2-2
- Category: Hybrid
- Tags: bt20_economic_2_2, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合估值、盈利质量或期权信息与价格反转；比较固定经济权重下的真实回测结果，仅样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.39},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.09},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1153},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1153},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.03,"value":1.71},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9628},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["58jojRr5",null,"EQUITY","USA","TOP3000",0.9628,2.17,0.1016,0.1237,1.96,0.001643],["9qE0aW5d",null,"EQUITY","USA","TOP3000",0.8445,2.67,0.1271,0.1749,2.28,0.001453],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.8223,1.95,0.0894,0.1421,1.55,0.001259],["JjPZd8GW",null,"EQUITY","USA","TOP3000",0.7853,1.94,0.0571,0.1376,1.25,0.000831],["e76orVeM",null,"EQUITY","USA","TOP3000",0.726,2.45,0.0796,0.1537,1.76,0.001036]],"min":null,"max":0.9628}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3bvAfJfyL5fBaL1BvnTNwf9
- Updated: 2026-10-15T11:21:21.869512+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
