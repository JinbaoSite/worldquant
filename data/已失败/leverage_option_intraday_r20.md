# 杠杆期权与日内压力

## Alpha

```
zscore(group_rank(-equity/assets,subindustry))+zscore(group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry))+zscore(rank(-(close/open-1)))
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
| Sharpe | 2.64 | ≥ 1.25 | PASS |
| Fitness | 2.5 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1363 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1363 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.52 | ≥ 1.14 | PASS |
| SELF_CORRELATION | 0.854 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1226 | 见平台检查（如有） | — |
| Turnover | 0.1363 | 见平台检查（如有） | — |
| Drawdown | 0.0436 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYM0Nep
- Name: 杠杆期权与日内压力
- Category: Hybrid
- Tags: leverage_option_intraday_r20, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 减少与既有质量盈利预期组合共同的信息，检验杠杆、期权、现金流或资产效率与不同价格压力周期的互补性。所有候选重新回测，独立性由平台检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.64},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.5},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1363},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1363},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.14,"value":1.52},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.854},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.854,2.39,0.1099,0.1411,2.11,0.001557],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.7692,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.854}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1EzbpP8V74nzcKp9g3gCCj
- Updated: 2026-10-15T05:56:16.404900+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
