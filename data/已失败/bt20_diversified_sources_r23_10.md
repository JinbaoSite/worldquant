# 多源风险分散组合 10

## Alpha

```
(0.37105354)*scale(ts_decay_linear(group_neutralize((rank(ts_rank(operating_income / equity, 126))),subindustry),4))+(0.10292858)*scale(ts_decay_linear(group_neutralize((rank(-(close / open - 1))),subindustry),10))+(0.32588706)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))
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
| Sharpe | 2.43 | ≥ 1.25 | PASS |
| Fitness | 1.87 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2227 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2227 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.49 | ≥ 1.05 | PASS |
| SELF_CORRELATION | 0.8655 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.132 | 见平台检查（如有） | — |
| Turnover | 0.2227 | 见平台检查（如有） | — |
| Drawdown | 0.0478 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: wp9Mkae2
- Name: 多源风险分散组合 10
- Category: Hybrid
- Tags: bt20_diversified_sources_r23_10, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.43},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.87},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2227},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2227},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.05,"value":1.49},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8655},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["YPxGkLzv","USA 5D Reversal with Relative Volume","EQUITY","USA","TOP3000",0.8655,1.57,0.1083,0.2647,1.0,0.000819],["E5VXx9NK",null,"EQUITY","USA","TOP3000",0.7321,2.0,0.0993,0.1985,1.41,0.001001],["QPYLoeeG",null,"EQUITY","USA","TOP3000",0.7271,2.51,0.1367,0.1831,2.17,0.001493],["KPmjZ9zp",null,"EQUITY","USA","TOP3000",0.7052,2.87,0.1303,0.2173,2.22,0.001199]],"min":null,"max":0.8655}}}
- Progress URL: https://api.worldquantbrain.com/simulations/bezOzbGQ4WXaT6sUV83W9O
- Updated: 2026-10-15T11:21:21.868966+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
