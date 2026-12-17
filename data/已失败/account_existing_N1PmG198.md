# 平台已有 Alpha N1PmG198

## Alpha

```
ts_mean((0.25*(rank(ts_rank(operating_income/equity,126)))+0.25*(rank(-(close/open-1)))+0.25*(group_rank(-equity/assets,subindustry))+0.25*(rank((vwap-close)/vwap))), 3)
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
| Sharpe | 2.75 | ≥ 1.25 | PASS |
| Fitness | 2.74 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.122 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.122 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.94 | ≥ 1.19 | PASS |
| SELF_CORRELATION | 0.9439 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1241 | 见平台检查（如有） | — |
| Turnover | 0.122 | 见平台检查（如有） | — |
| Drawdown | 0.0341 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: N1PmG198
- Name: 平台已有 Alpha N1PmG198
- Category: Hybrid
- Tags: account_existing_N1PmG198, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来自账户已有回测；平台查询确认六项基础检查通过，未新建回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.75},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.74},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.122},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.122},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.19,"value":1.94},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9439},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.9439,2.93,0.123,0.1259,2.9,0.001954],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.8824,2.39,0.1099,0.1411,2.11,0.001557],["78LwqVE2",null,"EQUITY","USA","TOP3000",0.7461,1.92,0.0827,0.299,1.01,0.000553],["1YNVMQAM",null,"EQUITY","USA","TOP3000",0.7328,2.14,0.0947,0.2316,1.37,0.000818],["58jod9gJ",null,"EQUITY","USA","TOP3000",0.7276,2.44,0.1328,0.317,1.58,0.000838]],"min":null,"max":0.9439}}}
- Progress URL: —
- Updated: 2026-11-17T02:23:19.799479+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
