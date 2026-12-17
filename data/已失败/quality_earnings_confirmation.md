# 质量与盈利预期共同确认

## Alpha

```
(rank(ts_rank(operating_income / equity, 126))) * (group_rank(ts_rank(est_eps / close, 126), subindustry))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.23 | ≥ 1.25 | PASS |
| Fitness | 1.73 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1217 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1217 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.8 | ≥ 0.97 | PASS |
| SELF_CORRELATION | 0.9523 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0755 | 见平台检查（如有） | — |
| Turnover | 0.1217 | 见平台检查（如有） | — |
| Drawdown | 0.0362 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYMVOVE
- Name: 质量与盈利预期共同确认
- Category: Hybrid
- Tags: quality_earnings_confirmation, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用乘积强调多种信息同时较强的股票，检验共同确认逻辑是否优于线性平均；实际收益和相关性须重新回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.23},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.73},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1217},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1217},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.97,"value":1.8},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9523},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.9523,2.14,0.0756,0.1222,1.66,0.001238],["rKdvW261",null,"EQUITY","USA","TOP3000",0.8556,2.49,0.1017,0.1467,2.07,0.001387],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.8123,1.61,0.0633,0.1307,1.12,0.000968],["xA10xm5J",null,"EQUITY","USA","TOP1000",0.7148,2.19,0.0923,0.1392,1.78,0.001326]],"min":null,"max":0.9523}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4d9GoHcYQ4IDcJP1as4mx6pd
- Updated: 2026-10-15T05:56:15.293745+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
