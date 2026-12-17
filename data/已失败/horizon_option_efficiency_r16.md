# 跨周期期权资产效率组合

## Alpha

```
zscore(0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry))+zscore(0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(-(close / open - 1))))+zscore(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))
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
| Sharpe | 2.35 | ≥ 1.25 | PASS |
| Fitness | 2.04 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.169 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.169 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.37 | ≥ 1.02 | PASS |
| SELF_CORRELATION | 0.7643 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1275 | 见平台检查（如有） | — |
| Turnover | 0.169 | 见平台检查（如有） | — |
| Drawdown | 0.0462 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: qMEoGn3E
- Name: 跨周期期权资产效率组合
- Category: Hybrid
- Tags: horizon_option_efficiency_r16, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 已有日收益诊断显示不同周期价格压力、期权信息和财务信号相关性较低，使用标准化组合检验分散效果。本地PnL估算仅为样本内诊断，不替代新表达式的实际回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.35},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.04},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.169},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.169},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.02,"value":1.37},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7643},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7643,1.9,0.0794,0.1311,1.48,0.001212],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7247,2.49,0.1017,0.1467,2.07,0.001387],["YPxGkLzv","USA 5D Reversal with Relative Volume","EQUITY","USA","TOP3000",0.7222,1.57,0.1083,0.2647,1.0,0.000819],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7047,2.92,0.1353,0.1803,2.53,0.001501]],"min":null,"max":0.7643}}}
- Progress URL: https://api.worldquantbrain.com/simulations/37vs1k23P4JKc9WwVq0hqlP
- Updated: 2026-10-15T05:56:16.405189+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
