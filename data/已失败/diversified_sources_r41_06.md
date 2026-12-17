# 多源风险分散组合 R41-06

## Alpha

```
(0.31867141)*scale(ts_decay_linear(group_neutralize((rank(ts_rank(operating_income / equity, 126))),subindustry),4))+(0.39066678)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / equity, 126), subindustry)),subindustry),4))+(0.08839802)*scale(ts_decay_linear(group_neutralize((rank(-(close / open - 1))),subindustry),10))+(0.13994057)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(-0.15130888)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 2.19 | ≥ 1.25 | PASS |
| Fitness | 1.61 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1574 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1574 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.16 | ≥ 0.95 | PASS |
| SELF_CORRELATION | 0.8779 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0848 | 见平台检查（如有） | — |
| Turnover | 0.1574 | 见平台检查（如有） | — |
| Drawdown | 0.0387 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: e7awVKJO
- Name: 多源风险分散组合 R41-06
- Category: Hybrid
- Tags: diversified_sources_r41_06, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.19},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.61},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1574},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1574},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.95,"value":1.16},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8779},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["vRO3m59d",null,"EQUITY","USA","TOP3000",0.8779,1.83,0.0662,0.1554,1.19,0.000852],["6XApknNY",null,"EQUITY","USA","TOP3000",0.8712,2.22,0.0831,0.1378,1.72,0.001207],["KPmao3lE",null,"EQUITY","USA","TOP3000",0.7868,2.11,0.0732,0.1511,1.47,0.000969],["akVp8ro9",null,"EQUITY","USA","TOP3000",0.7361,1.89,0.0914,0.2152,1.23,0.000849]],"min":null,"max":0.8779}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4ANjCe1bt4Ozcs414b6SIwLA
- Updated: 2026-11-17T02:23:19.678243+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
