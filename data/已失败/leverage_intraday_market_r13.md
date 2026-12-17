# 杠杆日内—MARKET

## Alpha

```
0.5*(rank(-equity/assets))+0.5*(rank(-(close/open-1)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Market |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.37 | ≥ 1.25 | PASS |
| Fitness | 1.28 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1883 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1883 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.31 | ≥ 0.59 | PASS |
| SELF_CORRELATION | 0.815 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1632 | 见平台检查（如有） | — |
| Turnover | 0.1883 | 见平台检查（如有） | — |
| Drawdown | 0.1102 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: kqJ2aZnk
- Name: 杠杆日内—MARKET
- Category: Hybrid
- Tags: leverage_intraday_market_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.37},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.28},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1883},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1883},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.59,"value":1.31},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.815},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.815,2.39,0.1099,0.1411,2.11,0.001557],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7929,1.36,0.1143,0.141,1.22,0.001622],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.7374,2.93,0.123,0.1259,2.9,0.001954]],"min":null,"max":0.815}}}
- Progress URL: https://api.worldquantbrain.com/simulations/Pq6tTdNi4Ny8K7o72nJ6fy
- Updated: 2026-10-15T05:56:16.032940+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
