# 多源风险分散组合 R212-08

## Alpha

```
(-0.18591367)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.38030520)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))+(-0.16694104)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.36776785)*scale(ts_decay_linear(group_neutralize((0.5*(rank(ts_rank(operating_income/equity,126)))+0.5*group_rank(-(close/open-1),bucket(rank(adv20*close),range="0,1,0.1"))),subindustry),10))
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
| Sharpe | 1.92 | ≥ 1.25 | PASS |
| Fitness | 1.24 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1538 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1538 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.47 | ≥ 0.83 | PASS |
| SELF_CORRELATION | 0.7834 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0642 | 见平台检查（如有） | — |
| Turnover | 0.1538 | 见平台检查（如有） | — |
| Drawdown | 0.038 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: P0ogQj1q
- Name: 多源风险分散组合 R212-08
- Category: Hybrid
- Tags: diversified_sources_r212_08, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.92},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.24},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1538},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1538},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.83,"value":1.47},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7834},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["6Xdm85dY",null,"EQUITY","USA","TOP3000",0.7834,1.97,0.0709,0.1228,1.48,0.001155]],"min":null,"max":0.7834}}}
- Progress URL: https://api.worldquantbrain.com/simulations/rEeXueLQ58e9OvTzZc14um
- Updated: 2026-11-04T11:37:15.876891+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
