# 多源风险分散组合 R110-01

## Alpha

```
(0.29900006)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.39066678)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(cashflow_op / equity, 126), subindustry)),subindustry),4))+(0.30261777)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.10934447)*scale(ts_decay_linear(group_neutralize((rank((open - close) / (high - low + 0.001))),subindustry),10))+(-0.12529146)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))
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
| Sharpe | 1.8 | ≥ 1.25 | PASS |
| Fitness | 1.26 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1408 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1408 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.18 | ≥ 0.78 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | 0.751 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0692 | 见平台检查（如有） | — |
| Turnover | 0.1408 | 见平台检查（如有） | — |
| Drawdown | 0.0393 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wp9bXp7l
- Name: 多源风险分散组合 R110-01
- Category: Hybrid
- Tags: diversified_sources_r110_01, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.8},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.26},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1408},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1408},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.78,"value":1.18},{"name":"UNITS","result":"WARNING","message":"Incompatible unit for input of \"add\" at index 1, expected \"Unit[CSPrice:1]\", found \"Unit[]\""},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.751},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["P0MjwlqJ",null,"EQUITY","USA","TOP3000",0.751,2.45,0.0846,0.1145,2.02,0.001477],["qMEqJN32",null,"EQUITY","USA","TOP3000",0.7117,2.36,0.0832,0.1307,1.88,0.001273],["E5VwEaoL",null,"EQUITY","USA","TOP3000",0.7045,2.43,0.0881,0.1757,1.72,0.001003]],"min":null,"max":0.751}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2oyxAi9jF4nO9ASKuHarVT0
- Updated: 2026-10-21T07:52:41.552124+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
