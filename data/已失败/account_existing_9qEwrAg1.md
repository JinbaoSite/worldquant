# 平台已有 Alpha 9qEwrAg1

## Alpha

```
(0.22427637)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(0.30596105)*scale(ts_decay_linear(group_neutralize((group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)),subindustry),4))+(0.14319851)*scale(ts_decay_linear(group_neutralize((rank(-ts_delta(close, 5)) * rank(volume / ts_mean(volume, 20))),subindustry),12))+(0.22739575)*scale(ts_decay_linear(group_neutralize((group_rank(ts_zscore(cashflow_op/cap,60),subindustry)),subindustry),4))+(-0.12562282)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))),subindustry),10))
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
| Sharpe | 2.08 | ≥ 1.25 | PASS |
| Fitness | 1.72 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1523 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1523 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.15 | ≥ 0.9 | PASS |
| SELF_CORRELATION | 0.7806 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1041 | 见平台检查（如有） | — |
| Turnover | 0.1523 | 见平台检查（如有） | — |
| Drawdown | 0.0464 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 9qEwrAg1
- Name: 平台已有 Alpha 9qEwrAg1
- Category: Hybrid
- Tags: account_existing_9qEwrAg1, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来自账户已有回测；平台查询确认六项基础检查通过，未新建回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.08},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.72},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1523},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1523},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.9,"value":1.15},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7806},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7806,1.9,0.0794,0.1311,1.48,0.001212],["QPYG8qKK",null,"EQUITY","USA","TOP3000",0.7469,1.99,0.0835,0.1272,1.61,0.001313],["1YjLKEOJ",null,"EQUITY","USA","TOP3000",0.7391,1.68,0.0754,0.1835,1.08,0.000822],["YPxMwxjA",null,"EQUITY","USA","TOP3000",0.7364,2.38,0.0963,0.1291,2.06,0.001492],["2rjvEWR6",null,"EQUITY","USA","TOP3000",0.7337,2.02,0.0797,0.152,1.46,0.001048]],"min":null,"max":0.7806}}}
- Progress URL: —
- Updated: 2026-11-17T02:23:19.827464+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
