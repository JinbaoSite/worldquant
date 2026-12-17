# 经济信号组合 5-3

## Alpha

```
0.3*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.2*(rank(ts_rank(operating_income/equity,126)))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 2.32 | ≥ 1.25 | PASS |
| Fitness | 1.73 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2311 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2311 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.69 | ≥ 1.0 | PASS |
| SELF_CORRELATION | 0.9302 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1286 | 见平台检查（如有） | — |
| Turnover | 0.2311 | 见平台检查（如有） | — |
| Drawdown | 0.0492 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 6XAOXJL7
- Name: 经济信号组合 5-3
- Category: Hybrid
- Tags: bt20_economic_5_3, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合估值、盈利质量或期权信息与价格反转；比较固定经济权重下的真实回测结果，仅样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.32},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.73},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2311},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2311},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.0,"value":1.69},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9302},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["rKdvW261",null,"EQUITY","USA","TOP3000",0.9302,2.49,0.1017,0.1467,2.07,0.001387],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7797,1.87,0.1013,0.1907,1.36,0.001062],["KPmjZ9zp",null,"EQUITY","USA","TOP3000",0.7556,2.87,0.1303,0.2173,2.22,0.001199],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7293,2.92,0.1353,0.1803,2.53,0.001501],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7177,1.61,0.0633,0.1307,1.12,0.000968]],"min":null,"max":0.9302}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3UvjFJVR4ruauZRmXvwF1d
- Updated: 2026-10-15T11:21:21.871185+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
