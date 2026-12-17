# 杠杆质量与美元日内压力

## Alpha

```
((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(open-close,subindustry)))/3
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
| Fitness | 2.31 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1645 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1645 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.24 | ≥ 1.19 | PASS |
| SELF_CORRELATION | 0.9499 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1163 | 见平台检查（如有） | — |
| Turnover | 0.1645 | 见平台检查（如有） | — |
| Drawdown | 0.0303 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: pwvAWRPx
- Name: 杠杆质量与美元日内压力
- Category: Hybrid
- Tags: leverage_quality_dollar_intraday_r21, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 参考官方公开研究示例中的美元价格压力和现金流收益率变化，独立构造本候选并以当前账户重新回测。来源：https://worldquantbrain.com/vi/alpha-examples；公开示例成绩不作为本候选成绩。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.75},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.31},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1645},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1645},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.19,"value":2.24},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9499},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.9499,2.93,0.123,0.1259,2.9,0.001954],["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.9026,2.03,0.0863,0.0434,1.69,0.003976],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.8301,2.39,0.1099,0.1411,2.11,0.001557]],"min":null,"max":0.9499}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3iGoQ0WJ4k8bWHKmPTLMmv
- Updated: 2026-10-15T05:56:16.228382+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
