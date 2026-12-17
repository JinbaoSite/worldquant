# 盈利质量与振幅价格压力

## Alpha

```
0.5 * rank(ts_rank(operating_income / equity, 126)) + 0.5 * rank((open - close) / (high - low + 0.001))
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
| Sharpe | 2.74 | ≥ 1.25 | PASS |
| Fitness | 1.95 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1892 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1892 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.02 | ≥ 1.19 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | 0.8367 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0955 | 见平台检查（如有） | — |
| Turnover | 0.1892 | 见平台检查（如有） | — |
| Drawdown | 0.0386 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: rKdvWZkE
- Name: 盈利质量与振幅价格压力
- Category: Hybrid
- Tags: quality_range_pressure, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 用振幅标准化反转替代原混合中的原始日内收益率，控制波动暴露。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.74},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.95},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1892},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1892},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.19,"value":2.02},{"name":"UNITS","result":"WARNING","message":"Incompatible unit for input of \"add\" at index 1, expected \"Unit[CSPrice:1]\", found \"Unit[]\""},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8367},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["1YjQaVYz",null,"EQUITY","USA","TOP3000",0.8367,2.61,0.1314,0.378,1.54,0.000696],["e76orVeM",null,"EQUITY","USA","TOP3000",0.7755,2.45,0.0796,0.1537,1.76,0.001036],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7234,2.49,0.1017,0.1467,2.07,0.001387]],"min":null,"max":0.8367}}}
- Progress URL: https://api.worldquantbrain.com/simulations/28I5UM1NB4Kf9Thim0yaUhT
- Updated: 2026-10-15T05:56:14.363662+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
