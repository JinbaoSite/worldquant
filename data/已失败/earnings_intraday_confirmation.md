# 盈利预期与日内压力共同确认

## Alpha

```
(group_rank(ts_rank(est_eps / close, 126), subindustry)) * (rank(-(close / open - 1)))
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
| Sharpe | 1.97 | ≥ 1.25 | PASS |
| Fitness | 1.41 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.193 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.193 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.45 | ≥ 0.85 | PASS |
| SELF_CORRELATION | 0.8699 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0984 | 见平台检查（如有） | — |
| Turnover | 0.193 | 见平台检查（如有） | — |
| Drawdown | 0.0559 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYMV8pW
- Name: 盈利预期与日内压力共同确认
- Category: Hybrid
- Tags: earnings_intraday_confirmation, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用乘积强调多种信息同时较强的股票，检验共同确认逻辑是否优于线性平均；实际收益和相关性须重新回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.97},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.41},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.193},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.193},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.85,"value":1.45},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8699},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.8699,2.49,0.1017,0.1467,2.07,0.001387],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.8644,1.61,0.0633,0.1307,1.12,0.000968],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.8065,1.87,0.1013,0.1907,1.36,0.001062],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7588,1.9,0.0794,0.1311,1.48,0.001212]],"min":null,"max":0.8699}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1TKxPq2Iy4pkbnP6WkOHOGj
- Updated: 2026-10-15T05:56:15.293970+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
