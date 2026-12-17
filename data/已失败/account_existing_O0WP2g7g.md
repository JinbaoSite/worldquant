# 平台已有 Alpha O0WP2g7g

## Alpha

```
ts_mean((0.16666667*(rank(ts_rank(operating_income/equity,126)))+0.16666667*(rank(-(close/open-1)))+0.16666667*(group_rank(-equity/assets,subindustry))+0.16666667*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.16666667*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.16666667*(rank((vwap-close)/vwap))), 3)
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
| Sharpe | 2.63 | ≥ 1.25 | PASS |
| Fitness | 2.67 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1093 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1093 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.79 | ≥ 1.14 | PASS |
| SELF_CORRELATION | 0.8071 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1287 | 见平台检查（如有） | — |
| Turnover | 0.1093 | 见平台检查（如有） | — |
| Drawdown | 0.0483 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0WP2g7g
- Name: 平台已有 Alpha O0WP2g7g
- Category: Hybrid
- Tags: account_existing_O0WP2g7g, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来自账户已有回测；平台查询确认六项基础检查通过，未新建回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.63},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.67},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1093},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1093},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.14,"value":1.79},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8071},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.8071,3.3,0.1481,0.1391,3.41,0.002129],["58jod9gJ",null,"EQUITY","USA","TOP3000",0.7969,2.44,0.1328,0.317,1.58,0.000838],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7869,2.49,0.1017,0.1467,2.07,0.001387],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7811,1.9,0.0794,0.1311,1.48,0.001212],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.7735,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.8071}}}
- Progress URL: —
- Updated: 2026-11-17T02:23:19.802083+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
