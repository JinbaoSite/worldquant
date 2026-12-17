# 多源风险分散组合 R110-04

## Alpha

```
(0.13841151)*scale(ts_decay_linear(group_neutralize((rank((vwap - close) / vwap)),subindustry),10))+(0.15743314)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.34044499)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(-0.28190578)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))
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
| Sharpe | 2.1 | ≥ 1.25 | PASS |
| Fitness | 1.34 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1949 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1949 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.7 | ≥ 0.91 | PASS |
| SELF_CORRELATION | 0.7234 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0791 | 见平台检查（如有） | — |
| Turnover | 0.1949 | 见平台检查（如有） | — |
| Drawdown | 0.0328 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0J8Km9v
- Name: 多源风险分散组合 R110-04
- Category: Hybrid
- Tags: diversified_sources_r110_04, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.1},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.34},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1949},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1949},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.91,"value":1.7},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7234},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["0mjdgnq1",null,"EQUITY","USA","TOP3000",0.7234,2.01,0.0661,0.1973,1.16,0.000671],["N1ebZgZE",null,"EQUITY","USA","TOP3000",0.7146,1.72,0.0589,0.1363,1.13,0.000864],["LL5ZjYJ2",null,"EQUITY","USA","TOP3000",0.7001,3.05,0.0973,0.1895,2.19,0.001027]],"min":null,"max":0.7234}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2Hblcr2G84ssb1j1fPgKN6t1
- Updated: 2026-10-21T07:54:33.428049+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
