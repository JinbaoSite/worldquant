# 质量振幅压力与现金流

## Alpha

```
0.4 * rank(ts_rank(operating_income / equity, 126)) + 0.4 * rank((open - close) / max(high - low, close * 0.00001)) + 0.2 * group_rank(ts_rank(cashflow_op / equity, 126), subindustry)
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
| Sharpe | 2.69 | ≥ 1.25 | PASS |
| Fitness | 2.0 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1689 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1689 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.87 | ≥ 1.16 | PASS |
| SELF_CORRELATION | 0.8725 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0929 | 见平台检查（如有） | — |
| Turnover | 0.1689 | 见平台检查（如有） | — |
| Drawdown | 0.0384 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: npAM2Z1q
- Name: 质量振幅压力与现金流
- Category: Hybrid
- Tags: quality_range_cashflow, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以低相关现金流质量分散振幅反转风险，保留正确价格单位。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.69},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.0},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1689},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1689},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.16,"value":1.87},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8725},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76orVeM",null,"EQUITY","USA","TOP3000",0.8725,2.45,0.0796,0.1537,1.76,0.001036],["1YjQaVYz",null,"EQUITY","USA","TOP3000",0.7688,2.61,0.1314,0.378,1.54,0.000696],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7138,2.49,0.1017,0.1467,2.07,0.001387],["vRO3m59d",null,"EQUITY","USA","TOP3000",0.7022,1.83,0.0662,0.1554,1.19,0.000852]],"min":null,"max":0.8725}}}
- Progress URL: https://api.worldquantbrain.com/simulations/73eiIgqF4Hacu1HYGuWLGz
- Updated: 2026-10-15T05:56:14.899928+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
