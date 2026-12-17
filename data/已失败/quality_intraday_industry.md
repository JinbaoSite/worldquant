# 行业中性盈利日内组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank(-(close / open - 1))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Industry |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.46 | ≥ 1.25 | PASS |
| Fitness | 1.91 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1896 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1896 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.8 | ≥ 1.07 | PASS |
| SELF_CORRELATION | 0.8877 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.114 | 见平台检查（如有） | — |
| Turnover | 0.1896 | 见平台检查（如有） | — |
| Drawdown | 0.0407 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3LYWa
- Name: 行业中性盈利日内组合
- Category: Hybrid
- Tags: quality_intraday_industry, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验细分行业去均值是否移除了有用的行业内相对信息。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.46},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.91},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1896},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1896},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.07,"value":1.8},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8877},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["1YjQaVYz",null,"EQUITY","USA","TOP3000",0.8877,2.61,0.1314,0.378,1.54,0.000696],["JjPZpXOm",null,"EQUITY","USA","TOP1000",0.7471,2.43,0.1172,0.1879,1.92,0.001247],["e76orVeM",null,"EQUITY","USA","TOP3000",0.7329,2.45,0.0796,0.1537,1.76,0.001036]],"min":null,"max":0.8877}}}
- Progress URL: https://api.worldquantbrain.com/simulations/26cudvaF44FecfDTXuznajl
- Updated: 2026-10-15T05:56:14.712288+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
