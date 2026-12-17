# 多源风险分散组合 R210-01

## Alpha

```
(0.23833261)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(-0.28582671)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))+(0.12810929)*scale(ts_decay_linear(group_neutralize((rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)),subindustry),10))+(0.28367271)*scale(ts_decay_linear(group_neutralize((0.5 * rank(ts_rank(income / equity, 126)) + 0.5 * rank(-(close / open - 1))),subindustry),10))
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
| Sharpe | 2.01 | ≥ 1.25 | PASS |
| Fitness | 1.33 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2028 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2028 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.59 | ≥ 0.87 | PASS |
| SELF_CORRELATION | 0.7304 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0891 | 见平台检查（如有） | — |
| Turnover | 0.2028 | 见平台检查（如有） | — |
| Drawdown | 0.0374 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: ZYQbOaO0
- Name: 多源风险分散组合 R210-01
- Category: Hybrid
- Tags: diversified_sources_r210_01, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.01},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.33},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2028},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2028},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.87,"value":1.59},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7304},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["3qjvVK26",null,"EQUITY","USA","TOP3000",0.7304,1.88,0.064,0.1565,1.2,0.000818],["1YjAZlwm",null,"EQUITY","USA","TOP3000",0.7153,1.9,0.0784,0.2034,1.18,0.000771],["vROG8ad3",null,"EQUITY","USA","TOP3000",0.7074,2.35,0.0891,0.1976,1.58,0.000902],["GrW0RwzO",null,"EQUITY","USA","TOP3000",0.7044,1.73,0.0638,0.1834,1.02,0.000696]],"min":null,"max":0.7304}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4gMlvpaCi4p5byj1Q3B3s6I
- Updated: 2026-11-04T11:12:44.464004+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
