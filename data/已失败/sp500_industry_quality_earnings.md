# 标普行业盈利预期组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * group_rank(ts_rank(est_eps / close, 126), industry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOPSP500 |
| Delay | 1 |
| Neutralization | Industry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.49 | ≥ 1.25 | PASS |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1252 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1252 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.58 | ≥ 0.76 | PASS |
| SELF_CORRELATION | 0.7487 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0799 | 见平台检查（如有） | — |
| Turnover | 0.1252 | 见平台检查（如有） | — |
| Drawdown | 0.0452 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 58joON3N
- Name: 标普行业盈利预期组合
- Category: Hybrid
- Tags: sp500_industry_quality_earnings, USA, TOPSP500, delay1
- Status: UNSUBMITTED
- Research hypothesis: 大盘股票池细分行业样本较少，采用行业分组检验是否改善信息保留和分散。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.49},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.19},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1252},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1252},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.76,"value":1.58},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7487},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["xA10xm5J",null,"EQUITY","USA","TOP1000",0.7487,2.19,0.0923,0.1392,1.78,0.001326]],"min":null,"max":0.7487}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1pi3HX3f24M89JO5DnpiqhV
- Updated: 2026-10-15T05:56:14.899484+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
