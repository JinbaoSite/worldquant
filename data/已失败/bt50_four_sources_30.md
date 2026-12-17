# 四源经济组合 30

## Alpha

```
0.4*(rank(ts_rank(operating_income/equity,126)))+0.2*(rank(-(close/open-1)))+0.2*(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))+0.2*(rank((vwap-close)/vwap))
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
| Sharpe | 3.08 | ≥ 1.25 | PASS |
| Fitness | 2.64 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1846 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1846 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.16 | ≥ 1.33 | PASS |
| SELF_CORRELATION | 0.8276 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1359 | 见平台检查（如有） | — |
| Turnover | 0.1846 | 见平台检查（如有） | — |
| Drawdown | 0.0437 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: rKdXrXaa
- Name: 四源经济组合 30
- Category: Hybrid
- Tags: bt50_four_sources_30, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 结合盈利质量、日内反转以及 cash_change, vwap；采用预设均衡或质量偏重的权重，检验不同经济信息组合的回测效果，不代表独立性或样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":3.08},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.64},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1846},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1846},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.33,"value":2.16},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8276},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.8276,2.92,0.1353,0.1803,2.53,0.001501],["rKdvW261",null,"EQUITY","USA","TOP3000",0.8064,2.49,0.1017,0.1467,2.07,0.001387],["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.786,3.3,0.1481,0.1391,3.41,0.002129],["e76orVeM",null,"EQUITY","USA","TOP3000",0.7569,2.45,0.0796,0.1537,1.76,0.001036],["d5KAv3mX",null,"EQUITY","USA","TOP3000",0.7144,2.72,0.1131,0.1958,2.07,0.001155]],"min":null,"max":0.8276}}}
- Progress URL: https://api.worldquantbrain.com/simulations/433MtQfg456pcDlWnGUTAHb
- Updated: 2026-10-15T11:11:13.437049+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
