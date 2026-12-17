# 多源风险分散组合 R192-04

## Alpha

```
(-0.19055114)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_fcf / cap, 126), subindustry)),subindustry),4))+(-0.13293522)*scale(ts_decay_linear(group_neutralize((0.5*(if_else(is_nan(group_rank(ts_backfill(goodwill,126)/assets,subindustry)),0.5,group_rank(ts_backfill(goodwill,126)/assets,subindustry)))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.17081239)*scale(ts_decay_linear(group_neutralize((rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)),subindustry),10))+(0.34904275)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))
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
| Sharpe | 2.25 | ≥ 1.25 | PASS |
| Fitness | 1.73 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1478 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1478 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.64 | ≥ 0.97 | PASS |
| SELF_CORRELATION | 0.8278 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0876 | 见平台检查（如有） | — |
| Turnover | 0.1478 | 见平台检查（如有） | — |
| Drawdown | 0.0229 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zq3wxd3G
- Name: 多源风险分散组合 R192-04
- Category: Hybrid
- Tags: diversified_sources_r192_04, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.25},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.73},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1478},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1478},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.97,"value":1.64},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8278},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["xArwL0eW",null,"EQUITY","USA","TOP3000",0.8278,2.62,0.0976,0.155,2.08,0.00126],["Grg5OKe5",null,"EQUITY","USA","TOP3000",0.7334,1.88,0.074,0.1487,1.33,0.000995],["YPxoM11w",null,"EQUITY","USA","TOP3000",0.7202,2.09,0.0972,0.1823,1.53,0.001066]],"min":null,"max":0.8278}}}
- Progress URL: https://api.worldquantbrain.com/simulations/HLjDR1yO4CAct1NvYkOk1s
- Updated: 2026-10-30T07:03:46.422401+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
