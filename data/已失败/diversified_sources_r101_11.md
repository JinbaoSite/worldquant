# 多源风险分散组合 R101-11

## Alpha

```
(-0.18374764)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.45392665)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.22792633)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))+(-0.18793719)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))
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
| Sharpe | 1.76 | ≥ 1.25 | PASS |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1181 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1181 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.5 | ≥ 0.76 | PASS |
| SELF_CORRELATION | 0.7359 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0574 | 见平台检查（如有） | — |
| Turnover | 0.1181 | 见平台检查（如有） | — |
| Drawdown | 0.032 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: QP0kgq0X
- Name: 多源风险分散组合 R101-11
- Category: Hybrid
- Tags: diversified_sources_r101_11, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.76},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.19},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1181},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1181},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.76,"value":1.5},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7359},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["Grg5OKe5",null,"EQUITY","USA","TOP3000",0.7359,1.88,0.074,0.1487,1.33,0.000995],["A1QA2XvW",null,"EQUITY","USA","TOP3000",0.7029,2.04,0.0717,0.1081,1.55,0.001326],["N1ebZgZE",null,"EQUITY","USA","TOP3000",0.7014,1.72,0.0589,0.1363,1.13,0.000864]],"min":null,"max":0.7359}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1QO0Ga94d4t69DhOm2brOOI
- Updated: 2026-11-17T02:23:19.779088+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
