# 质量预期期权日内四源组合

## Alpha

```
(group_rank(ts_rank(operating_income / equity, 126), subindustry)) / 4 + (group_rank(ts_rank(est_eps / close, 126), subindustry)) / 4 + (group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)) / 4 + (rank(-(close / open - 1))) / 4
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
| Sharpe | 2.45 | ≥ 1.25 | PASS |
| Fitness | 2.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1303 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1303 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.46 | ≥ 1.06 | PASS |
| SELF_CORRELATION | 0.8877 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1043 | 见平台检查（如有） | — |
| Turnover | 0.1303 | 见平台检查（如有） | — |
| Drawdown | 0.0336 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wp9MebA2
- Name: 质量预期期权日内四源组合
- Category: Hybrid
- Tags: quality_earnings_option_intraday, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以等权方式组合不同经济信息来源，检验分散能否带来足够性能提升；不假定线性PnL估算等于实际回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.45},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.19},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1303},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1303},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.06,"value":1.46},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8877},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.8877,2.49,0.1017,0.1467,2.07,0.001387],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.8572,1.9,0.0794,0.1311,1.48,0.001212],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7264,2.14,0.0756,0.1222,1.66,0.001238]],"min":null,"max":0.8877}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1E24jW6Bt4G6bCHvttl6ZDz
- Updated: 2026-10-15T05:56:13.968016+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
