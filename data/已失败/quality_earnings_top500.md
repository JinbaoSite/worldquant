# 大盘盈利预期组合

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP500 |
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
| Sharpe | 1.56 | ≥ 1.25 | PASS |
| Fitness | 1.11 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1441 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1441 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.6 | ≥ 0.74 | PASS |
| SELF_CORRELATION | 0.7326 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0732 | 见平台检查（如有） | — |
| Turnover | 0.1441 | 见平台检查（如有） | — |
| Drawdown | 0.0557 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1QMw3Ne
- Name: 大盘盈利预期组合
- Category: Hybrid
- Tags: quality_earnings_top500, USA, TOP500, delay1
- Status: UNSUBMITTED
- Research hypothesis: 在账户允许的较高流动性股票池重新检验盈利与价格信息的适用性；独立回测并遵守平台自相关检查，不假定换股票池即可提交。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.56},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.11},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1441},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1441},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.74,"value":1.6},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7326},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["xA10xm5J",null,"EQUITY","USA","TOP1000",0.7326,2.19,0.0923,0.1392,1.78,0.001326]],"min":null,"max":0.7326}}}
- Progress URL: https://api.worldquantbrain.com/simulations/18XI4k6KO59ZbmWKP1I6tg
- Updated: 2026-10-15T05:56:14.711717+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
