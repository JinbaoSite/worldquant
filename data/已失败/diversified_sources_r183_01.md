# 多源风险分散组合 R183-01

## Alpha

```
(0.18641726)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.31659099)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(-0.16835419)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.11511706)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 0 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.07 | ≥ 1.25 | PASS |
| Fitness | 1.13 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.3571 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.3571 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.21 | ≥ 0.9 | PASS |
| SELF_CORRELATION | 0.7344 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.106 | 见平台检查（如有） | — |
| Turnover | 0.3571 | 见平台检查（如有） | — |
| Drawdown | 0.0584 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: pwdr36Yo
- Name: 多源风险分散组合 R183-01
- Category: Hybrid
- Tags: diversified_sources_r183_01, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.07},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.13},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.3571},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.3571},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.9,"value":1.21},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7344},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["d5KAv3mX",null,"EQUITY","USA","TOP3000",0.7344,2.72,0.1131,0.1958,2.07,0.001155],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7223,1.87,0.1013,0.1907,1.36,0.001062],["2rjY2YQ5",null,"EQUITY","USA","TOP3000",0.7139,2.13,0.117,0.2804,1.38,0.000834],["88vdXwJl",null,"EQUITY","USA","TOP3000",0.7108,2.45,0.1114,0.1847,1.9,0.001206],["A1Qn6wjw",null,"EQUITY","USA","TOP3000",0.702,1.93,0.08,0.186,1.27,0.00086]],"min":null,"max":0.7344}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3d7rLbTA4YYczbKySTUqkR
- Updated: 2026-10-28T07:08:29.012149+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
