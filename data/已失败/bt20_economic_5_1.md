# 经济信号组合 5-1

## Alpha

```
0.5*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.3*(rank(ts_rank(operating_income/equity,126)))+0.2*(rank(-(close/open-1)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.15 | ≥ 1.25 | PASS |
| Fitness | 1.78 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1099 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1099 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.62 | ≥ 0.93 | PASS |
| SELF_CORRELATION | 0.9495 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.086 | 见平台检查（如有） | — |
| Turnover | 0.1099 | 见平台检查（如有） | — |
| Drawdown | 0.0387 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: ZYmGYbXQ
- Name: 经济信号组合 5-1
- Category: Hybrid
- Tags: bt20_economic_5_1, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合估值、盈利质量或期权信息与价格反转；比较固定经济权重下的真实回测结果，仅样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.15},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.78},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1099},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1099},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.93,"value":1.62},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9495},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.9495,2.49,0.1017,0.1467,2.07,0.001387],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.9062,1.61,0.0633,0.1307,1.12,0.000968],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.9013,2.14,0.0756,0.1222,1.66,0.001238],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7729,1.9,0.0794,0.1311,1.48,0.001212],["xA10xm5J",null,"EQUITY","USA","TOP1000",0.7274,2.19,0.0923,0.1392,1.78,0.001326]],"min":null,"max":0.9495}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1WAPceg3j5ciawKA5YYLPIl
- Updated: 2026-10-15T11:21:21.872251+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
