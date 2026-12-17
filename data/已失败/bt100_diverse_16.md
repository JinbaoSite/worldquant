# 5源组合：期权、现金流、均价

## Alpha

```
0.20000000*(rank(ts_rank(operating_income/equity,126)))+0.20000000*(rank(-(close/open-1)))+0.20000000*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.20000000*(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))+0.20000000*(rank((vwap-close)/vwap))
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
| Sharpe | 2.83 | ≥ 1.25 | PASS |
| Fitness | 2.4 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2125 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2125 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.67 | ≥ 1.23 | PASS |
| SELF_CORRELATION | 0.9507 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1526 | 见平台检查（如有） | — |
| Turnover | 0.2125 | 见平台检查（如有） | — |
| Drawdown | 0.035 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: QPYX2AmM
- Name: 5源组合：期权、现金流、均价
- Category: Hybrid
- Tags: bt100_diverse_16, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以盈利质量和日内反转为基础，加入期权、现金流、均价信息。采用事先固定的等权组合检验回测表现，未验证样本外收益或候选间独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.83},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.4},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2125},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2125},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.23,"value":1.67},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9507},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.9507,2.92,0.1353,0.1803,2.53,0.001501],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7793,2.49,0.1017,0.1467,2.07,0.001387],["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.7574,3.3,0.1481,0.1391,3.41,0.002129],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7453,1.87,0.1013,0.1907,1.36,0.001062],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7188,1.9,0.0794,0.1311,1.48,0.001212]],"min":null,"max":0.9507}}}
- Progress URL: https://api.worldquantbrain.com/simulations/zO0Mp5rm5dhb0eo6msUe0c
- Updated: 2026-10-15T11:21:21.861400+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
