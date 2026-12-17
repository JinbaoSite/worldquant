# 5源组合：杠杆、预期、现金流

## Alpha

```
0.20000000*(rank(ts_rank(operating_income/equity,126)))+0.20000000*(rank(-(close/open-1)))+0.20000000*(group_rank(-equity/assets,subindustry))+0.20000000*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.20000000*(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))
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
| Sharpe | 2.54 | ≥ 1.25 | PASS |
| Fitness | 2.65 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1334 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1334 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.01 | ≥ 1.1 | PASS |
| SELF_CORRELATION | 0.8162 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1448 | 见平台检查（如有） | — |
| Turnover | 0.1334 | 见平台检查（如有） | — |
| Drawdown | 0.0469 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: akVvAkO1
- Name: 5源组合：杠杆、预期、现金流
- Category: Hybrid
- Tags: bt100_diverse_08, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以盈利质量和日内反转为基础，加入杠杆、预期、现金流信息。采用事先固定的等权组合检验回测表现，未验证样本外收益或候选间独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.54},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.65},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1334},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1334},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.1,"value":2.01},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8162},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.8162,3.3,0.1481,0.1391,3.41,0.002129],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.7887,2.22,0.1117,0.167,1.82,0.001337],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7884,2.14,0.0756,0.1222,1.66,0.001238],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7855,1.61,0.0633,0.1307,1.12,0.000968],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7555,2.49,0.1017,0.1467,2.07,0.001387]],"min":null,"max":0.8162}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3sMHTBf7v4LD8KK1cgo4EAvU
- Updated: 2026-10-15T11:21:21.865556+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
