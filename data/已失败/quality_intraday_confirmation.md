# 质量与日内压力共同确认

## Alpha

```
(rank(ts_rank(operating_income / equity, 126))) * (rank(-(close / open - 1)))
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
| Sharpe | 2.61 | ≥ 1.25 | PASS |
| Fitness | 1.86 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.202 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.202 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.91 | ≥ 1.13 | PASS |
| SELF_CORRELATION | 0.8975 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1028 | 见平台检查（如有） | — |
| Turnover | 0.202 | 见平台检查（如有） | — |
| Drawdown | 0.0367 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zqr1Razo
- Name: 质量与日内压力共同确认
- Category: Hybrid
- Tags: quality_intraday_confirmation, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用乘积强调多种信息同时较强的股票，检验共同确认逻辑是否优于线性平均；实际收益和相关性须重新回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.61},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.86},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.202},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.202},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.13,"value":1.91},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8975},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["1YjQaVYz",null,"EQUITY","USA","TOP3000",0.8975,2.61,0.1314,0.378,1.54,0.000696],["e76orVeM",null,"EQUITY","USA","TOP3000",0.7815,2.45,0.0796,0.1537,1.76,0.001036],["JjPZpXOm",null,"EQUITY","USA","TOP1000",0.7548,2.43,0.1172,0.1879,1.92,0.001247],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7116,2.49,0.1017,0.1467,2.07,0.001387]],"min":null,"max":0.8975}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3XqLHoZg4qRbHxz6zES6v1
- Updated: 2026-10-15T05:56:15.293614+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
