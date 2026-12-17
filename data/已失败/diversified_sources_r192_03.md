# 多源风险分散组合 R192-03

## Alpha

```
(0.23833261)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.34518012)*scale(ts_decay_linear(group_neutralize((0.5*if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))+(0.25093640)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(-0.29407225)*scale(ts_decay_linear(group_neutralize((0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * group_rank(ts_rank(est_eps / close, 252), subindustry)),subindustry),4))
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
| Sharpe | 2.6 | ≥ 1.25 | PASS |
| Fitness | 1.87 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1926 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1926 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.59 | ≥ 1.13 | PASS |
| SELF_CORRELATION | 0.8907 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0998 | 见平台检查（如有） | — |
| Turnover | 0.1926 | 见平台检查（如有） | — |
| Drawdown | 0.0372 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RREZOV0a
- Name: 多源风险分散组合 R192-03
- Category: Hybrid
- Tags: diversified_sources_r192_03, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.6},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.87},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1926},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1926},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.13,"value":1.59},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8907},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["j2Ylp58k",null,"EQUITY","USA","TOP3000",0.8907,2.61,0.0855,0.1819,1.79,0.00094],["xA1bwZ1g",null,"EQUITY","USA","TOP3000",0.7378,2.05,0.0869,0.1859,1.4,0.000934],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.7132,2.22,0.1117,0.167,1.82,0.001337]],"min":null,"max":0.8907}}}
- Progress URL: https://api.worldquantbrain.com/simulations/KFGtIcW956YcqcBcQMkEC9
- Updated: 2026-10-30T07:02:48.987497+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
