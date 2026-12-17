# 经济信号组合 1-3

## Alpha

```
0.3*(group_rank(-equity/assets,subindustry))+0.2*(rank(ts_rank(operating_income/equity,126)))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 2.93 | ≥ 1.25 | PASS |
| Fitness | 2.46 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2071 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2071 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.16 | ≥ 1.27 | PASS |
| SELF_CORRELATION | 0.9351 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1459 | 见平台检查（如有） | — |
| Turnover | 0.2071 | 见平台检查（如有） | — |
| Drawdown | 0.0354 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0Ja1j21
- Name: 经济信号组合 1-3
- Category: Hybrid
- Tags: bt20_economic_1_3, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合估值、盈利质量或期权信息与价格反转；比较固定经济权重下的真实回测结果，仅样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.93},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.46},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2071},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2071},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.27,"value":2.16},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9351},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.9351,2.39,0.1099,0.1411,2.11,0.001557],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.9267,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.9351}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2j5jr91Gj4mSc9QMMHpVI8W
- Updated: 2026-10-15T11:21:21.860394+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
