# 四源经济组合 11

## Alpha

```
0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.25*(group_rank(sales/assets,subindustry))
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
| Sharpe | 2.43 | ≥ 1.25 | PASS |
| Fitness | 2.28 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1143 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1143 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.34 | ≥ 1.05 | PASS |
| SELF_CORRELATION | 0.9641 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1103 | 见平台检查（如有） | — |
| Turnover | 0.1143 | 见平台检查（如有） | — |
| Drawdown | 0.0376 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zqrpjNQE
- Name: 四源经济组合 11
- Category: Hybrid
- Tags: bt50_four_sources_11, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 option, efficiency；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.43},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.28},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1143},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1143},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.05,"value":1.34},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9641},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["9qE0aW5d",null,"EQUITY","USA","TOP3000",0.9641,2.67,0.1271,0.1749,2.28,0.001453],["58jojRr5",null,"EQUITY","USA","TOP3000",0.8995,2.17,0.1016,0.1237,1.96,0.001643],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.8437,1.95,0.0894,0.1421,1.55,0.001259],["VkdgXXa0",null,"EQUITY","USA","TOP3000",0.7661,2.03,0.0656,0.0958,1.47,0.001369]],"min":null,"max":0.9641}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2fVxFi9fH4Pu9HG1e3Y29TOv
- Updated: 2026-10-15T11:21:21.868631+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
