# 现金流价值变化与期权与多日压力

## Alpha

```
(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/3+(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))/3+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/3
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
| Sharpe | 2.07 | ≥ 1.25 | PASS |
| Fitness | 1.82 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1433 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1433 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.2 | ≥ 0.9 | PASS |
| SELF_CORRELATION | 0.7955 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.111 | 见平台检查（如有） | — |
| Turnover | 0.1433 | 见平台检查（如有） | — |
| Drawdown | 0.0372 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 6XAv6qZ5
- Name: 现金流价值变化与期权与多日压力
- Category: Hybrid
- Tags: bt20_cash_change_option_multiday_r24, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营现金流企业价值比的标准化变化已通过平台正式检查，本候选检验其与其他经济信息的互补性；组合必须重新回测和检查，不沿用单一来源的资格。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.07},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.82},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1433},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1433},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.9,"value":1.2},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7955},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7955,2.92,0.1353,0.1803,2.53,0.001501],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.789,1.9,0.0794,0.1311,1.48,0.001212],["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.7099,1.71,0.0791,0.162,1.19,0.000977],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7095,1.87,0.1013,0.1907,1.36,0.001062]],"min":null,"max":0.7955}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1UOdKb8DH4yMb0r8jv3SgrA
- Updated: 2026-10-15T11:21:21.872796+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
