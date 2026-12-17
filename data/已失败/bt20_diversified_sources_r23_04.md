# 多源风险分散组合 04

## Alpha

```
(0.25520086)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.34814869)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.16294353)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.24329075)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))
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
| Sharpe | 2.31 | ≥ 1.25 | PASS |
| Fitness | 2.04 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1674 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1674 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.48 | ≥ 1.0 | PASS |
| SELF_CORRELATION | 0.7555 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1311 | 见平台检查（如有） | — |
| Turnover | 0.1674 | 见平台检查（如有） | — |
| Drawdown | 0.051 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1QM8Z0X
- Name: 多源风险分散组合 04
- Category: Hybrid
- Tags: bt20_diversified_sources_r23_04, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.31},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.04},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1674},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1674},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.0,"value":1.48},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7555},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7555,1.9,0.0794,0.1311,1.48,0.001212],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.7484,2.22,0.1117,0.167,1.82,0.001337],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7252,2.92,0.1353,0.1803,2.53,0.001501],["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.7093,1.71,0.0791,0.162,1.19,0.000977]],"min":null,"max":0.7555}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2UEZg76dN5jFcc8dLLfPRnD
- Updated: 2026-10-15T11:21:21.871330+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
