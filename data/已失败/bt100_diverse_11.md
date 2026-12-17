# 5源组合：期权、效率、预期

## Alpha

```
0.20000000*(rank(ts_rank(operating_income/equity,126)))+0.20000000*(rank(-(close/open-1)))+0.20000000*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.20000000*(group_rank(sales/assets,subindustry))+0.20000000*(group_rank(ts_rank(est_eps/close,126),subindustry))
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
| Sharpe | 2.55 | ≥ 1.25 | PASS |
| Fitness | 2.45 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1151 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1151 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.73 | ≥ 1.1 | PASS |
| SELF_CORRELATION | 0.8883 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1157 | 见平台检查（如有） | — |
| Turnover | 0.1151 | 见平台检查（如有） | — |
| Drawdown | 0.0356 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78o9aJox
- Name: 5源组合：期权、效率、预期
- Category: Hybrid
- Tags: bt100_diverse_11, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以盈利质量和日内反转为基础，加入期权、效率、预期信息。采用事先固定的等权组合检验回测表现，未验证样本外收益或候选间独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.55},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.45},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1151},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1151},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.1,"value":1.73},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8883},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["9qE0aW5d",null,"EQUITY","USA","TOP3000",0.8883,2.67,0.1271,0.1749,2.28,0.001453],["58jojRr5",null,"EQUITY","USA","TOP3000",0.7871,2.17,0.1016,0.1237,1.96,0.001643],["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.7841,3.3,0.1481,0.1391,3.41,0.002129],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7625,1.95,0.0894,0.1421,1.55,0.001259],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7384,2.14,0.0756,0.1222,1.66,0.001238]],"min":null,"max":0.8883}}}
- Progress URL: https://api.worldquantbrain.com/simulations/WuQXlU25a79TReDBTZBU8
- Updated: 2026-10-15T11:21:21.865426+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
