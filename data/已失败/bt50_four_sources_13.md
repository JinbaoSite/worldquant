# 四源经济组合 13

## Alpha

```
0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.25*(group_rank(ts_rank(est_eps/close,126),subindustry))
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
| Sharpe | 2.44 | ≥ 1.25 | PASS |
| Fitness | 2.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1341 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1341 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.44 | ≥ 1.06 | PASS |
| SELF_CORRELATION | 0.8774 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1081 | 见平台检查（如有） | — |
| Turnover | 0.1341 | 见平台检查（如有） | — |
| Drawdown | 0.0377 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 78o9Qje2
- Name: 四源经济组合 13
- Category: Hybrid
- Tags: bt50_four_sources_13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 option, earnings；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.44},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.19},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1341},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1341},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.06,"value":1.44},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8774},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.8774,2.49,0.1017,0.1467,2.07,0.001387],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.8694,1.9,0.0794,0.1311,1.48,0.001212],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.8671,2.92,0.1353,0.1803,2.53,0.001501],["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.7353,3.3,0.1481,0.1391,3.41,0.002129],["E5VXx9NK",null,"EQUITY","USA","TOP3000",0.7127,2.0,0.0993,0.1985,1.41,0.001001]],"min":null,"max":0.8774}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2WZmAJ8sx4JcbXzb34gYiZF
- Updated: 2026-10-15T11:21:21.867975+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
