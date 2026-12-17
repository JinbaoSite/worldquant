# 多源风险分散组合 R181-04

## Alpha

```
(-0.24906710)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.23744324)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry)),subindustry),4))+(0.12425804)*scale(ts_decay_linear(group_neutralize((rank((open - close) / (high - low + 0.001))),subindustry),10))+(0.30424325)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 1.91 | ≥ 1.25 | PASS |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2219 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2219 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.47 | ≥ 0.83 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | 0.7073 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0856 | 见平台检查（如有） | — |
| Turnover | 0.2219 | 见平台检查（如有） | — |
| Drawdown | 0.0477 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: KPJdzadl
- Name: 多源风险分散组合 R181-04
- Category: Hybrid
- Tags: diversified_sources_r181_04, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.91},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.19},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2219},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2219},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.83,"value":1.47},{"name":"UNITS","result":"WARNING","message":"Incompatible unit for input of \"add\" at index 1, expected \"Unit[CSPrice:1]\", found \"Unit[]\""},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7073},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["xA1bwZ1g",null,"EQUITY","USA","TOP3000",0.7073,2.05,0.0869,0.1859,1.4,0.000934]],"min":null,"max":0.7073}}}
- Progress URL: https://api.worldquantbrain.com/simulations/431x5k3RG5iTaKdbceGucEq
- Updated: 2026-10-28T06:48:36.278285+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
