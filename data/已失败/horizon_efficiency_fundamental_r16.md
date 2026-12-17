# 跨周期资产效率组合

## Alpha

```
zscore(((group_rank(-equity / assets, subindustry))+(rank(ts_rank(operating_income / equity, 126)))+(rank(-(close / open - 1))))/3)+zscore(0.5*(group_rank(sales/assets, subindustry))+0.5*(rank(-(close / open - 1))))+zscore(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))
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
| Sharpe | 2.89 | ≥ 1.25 | PASS |
| Fitness | 2.56 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.209 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.209 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.86 | ≥ 1.25 | PASS |
| SELF_CORRELATION | 0.8029 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1641 | 见平台检查（如有） | — |
| Turnover | 0.209 | 见平台检查（如有） | — |
| Drawdown | 0.0379 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3Ga9a
- Name: 跨周期资产效率组合
- Category: Hybrid
- Tags: horizon_efficiency_fundamental_r16, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 已有日收益诊断显示不同周期价格压力、期权信息和财务信号相关性较低，使用标准化组合检验分散效果。本地PnL估算仅为样本内诊断，不替代新表达式的实际回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.89},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.56},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.209},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.209},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.25,"value":1.86},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8029},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.8029,2.93,0.123,0.1259,2.9,0.001954],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.7697,2.39,0.1099,0.1411,2.11,0.001557],["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7611,1.95,0.0894,0.1421,1.55,0.001259]],"min":null,"max":0.8029}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3Gof7Sf7j4QZbTT3xor1KO8
- Updated: 2026-10-15T05:56:16.405088+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
