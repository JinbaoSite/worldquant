# 四源经济组合 25

## Alpha

```
0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.25*(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))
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
| Sharpe | 2.34 | ≥ 1.25 | PASS |
| Fitness | 2.14 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.149 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.149 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.74 | ≥ 1.01 | PASS |
| SELF_CORRELATION | 0.8598 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1252 | 见平台检查（如有） | — |
| Turnover | 0.149 | 见平台检查（如有） | — |
| Drawdown | 0.0531 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjEmWnR
- Name: 四源经济组合 25
- Category: Hybrid
- Tags: bt50_four_sources_25, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 earnings, cash_change；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.34},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.14},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.149},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.149},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.01,"value":1.74},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8598},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.8598,2.49,0.1017,0.1467,2.07,0.001387],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.8283,1.61,0.0633,0.1307,1.12,0.000968],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.8244,1.87,0.1013,0.1907,1.36,0.001062],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.8107,2.14,0.0756,0.1222,1.66,0.001238],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7963,2.92,0.1353,0.1803,2.53,0.001501]],"min":null,"max":0.8598}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1d9Kxz6IF4NPaCLBDrCwUzH
- Updated: 2026-10-15T11:21:21.870740+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
