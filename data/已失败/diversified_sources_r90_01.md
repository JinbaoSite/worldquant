# 多源风险分散组合 R90-01

## Alpha

```
(0.36685165)*scale(ts_decay_linear(group_neutralize((rank(ts_rank(operating_income / equity, 126))),subindustry),4))+(-0.28203818)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.24053568)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.17492449)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(equity/cap,60),subindustry)),subindustry),4))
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
| Fitness | 1.97 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1528 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1528 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.77 | ≥ 1.13 | PASS |
| SELF_CORRELATION | 0.8131 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0878 | 见平台检查（如有） | — |
| Turnover | 0.1528 | 见平台检查（如有） | — |
| Drawdown | 0.03 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjPG9EwE
- Name: 多源风险分散组合 R90-01
- Category: Hybrid
- Tags: diversified_sources_r90_01, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.6},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.97},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1528},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1528},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.13,"value":1.77},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8131},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["2rjPap1N",null,"EQUITY","USA","TOP3000",0.8131,2.11,0.0792,0.1594,1.49,0.000995],["LL5p1Pd9",null,"EQUITY","USA","TOP3000",0.7256,2.36,0.0887,0.2015,1.57,0.000881],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7098,2.92,0.1353,0.1803,2.53,0.001501]],"min":null,"max":0.8131}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3yyN8V9G34CK9w2SCXlcHQe
- Updated: 2026-10-20T08:10:49.817425+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
