# 5源组合：杠杆、期权、预期

## Alpha

```
0.20000000*(rank(ts_rank(operating_income/equity,126)))+0.20000000*(rank(-(close/open-1)))+0.20000000*(group_rank(-equity/assets,subindustry))+0.20000000*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.20000000*(group_rank(ts_rank(est_eps/close,126),subindustry))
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
| Sharpe | 2.78 | ≥ 1.25 | PASS |
| Fitness | 2.83 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1167 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1167 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.01 | ≥ 1.2 | PASS |
| SELF_CORRELATION | 0.8441 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1293 | 见平台检查（如有） | — |
| Turnover | 0.1167 | 见平台检查（如有） | — |
| Drawdown | 0.043 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjPK5Rzl
- Name: 5源组合：杠杆、期权、预期
- Category: Hybrid
- Tags: bt100_diverse_02, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以盈利质量和日内反转为基础，加入杠杆、期权、预期信息。采用事先固定的等权组合检验回测表现，未验证样本外收益或候选间独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.78},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.83},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1167},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1167},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.2,"value":2.01},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8441},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.8441,3.3,0.1481,0.1391,3.41,0.002129],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.8029,2.93,0.123,0.1259,2.9,0.001954],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7898,1.9,0.0794,0.1311,1.48,0.001212],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7728,2.49,0.1017,0.1467,2.07,0.001387],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.7675,2.39,0.1099,0.1411,2.11,0.001557]],"min":null,"max":0.8441}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4qKOLJcED5dA8zm9DT0ANUH
- Updated: 2026-10-15T11:21:21.861797+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
