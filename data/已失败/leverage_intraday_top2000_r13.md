# 杠杆日内压力中大盘

## Alpha

```
0.5*group_rank(-equity/assets,subindustry)+0.5*(rank(-(close/open-1)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP2000 |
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
| Sharpe | 1.98 | ≥ 1.25 | PASS |
| Fitness | 1.69 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1329 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1329 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.52 | ≥ 1.05 | PASS |
| SELF_CORRELATION | 0.9355 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0967 | 见平台检查（如有） | — |
| Turnover | 0.1329 | 见平台检查（如有） | — |
| Drawdown | 0.0334 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3YMQa
- Name: 杠杆日内压力中大盘
- Category: Hybrid
- Tags: leverage_intraday_top2000_r13, USA, TOP2000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.98},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.69},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1329},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1329},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.05,"value":1.52},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9355},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.9355,2.39,0.1099,0.1411,2.11,0.001557],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.8309,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.9355}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1NtW4P57P4UYaC15YwJsKjv
- Updated: 2026-10-15T05:56:16.227702+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
