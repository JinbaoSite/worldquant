# 现金流价值变化与质量与日内压力

## Alpha

```
(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/3+(rank(ts_rank(operating_income/equity,126)))/3+(rank(-(close/open-1)))/3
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
| Sharpe | 2.94 | ≥ 1.25 | PASS |
| Fitness | 2.63 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1743 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1743 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.07 | ≥ 1.27 | PASS |
| SELF_CORRELATION | 0.8459 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1391 | 见平台检查（如有） | — |
| Turnover | 0.1743 | 见平台检查（如有） | — |
| Drawdown | 0.0411 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zqr17QJd
- Name: 现金流价值变化与质量与日内压力
- Category: Hybrid
- Tags: bt20_cash_change_quality_intraday_r24, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营现金流企业价值比的标准化变化已通过平台正式检查，本候选检验其与其他经济信息的互补性；组合必须重新回测和检查，不沿用单一来源的资格。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.94},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.63},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1743},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1743},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.27,"value":2.07},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8459},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.8459,2.92,0.1353,0.1803,2.53,0.001501],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.8215,1.87,0.1013,0.1907,1.36,0.001062],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7954,2.49,0.1017,0.1467,2.07,0.001387],["j2ebOrd5",null,"EQUITY","USA","TOP3000",0.757,3.3,0.1481,0.1391,3.41,0.002129],["88vdXwJl",null,"EQUITY","USA","TOP3000",0.7517,2.45,0.1114,0.1847,1.9,0.001206]],"min":null,"max":0.8459}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2h0ewo44t4mWbtEPM4EbKrB
- Updated: 2026-10-15T11:21:21.860025+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
