# 杠杆日内—SECTOR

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
| Neutralization | Sector |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.92 | ≥ 1.25 | PASS |
| Fitness | 1.72 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1979 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1979 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.68 | ≥ 0.83 | PASS |
| SELF_CORRELATION | 0.8947 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1594 | 见平台检查（如有） | — |
| Turnover | 0.1979 | 见平台检查（如有） | — |
| Drawdown | 0.0747 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: leMba7jN
- Name: 杠杆日内—SECTOR
- Category: Hybrid
- Tags: leverage_intraday_sector_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.92},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.72},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1979},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1979},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.83,"value":1.68},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8947},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.8947,2.39,0.1099,0.1411,2.11,0.001557],["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.808,2.93,0.123,0.1259,2.9,0.001954],["78oEzQVL",null,"EQUITY","USA","TOP3000",0.7299,1.36,0.1143,0.141,1.22,0.001622]],"min":null,"max":0.8947}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4g9dvy8bW4q2bJfaGTiwnUv
- Updated: 2026-10-15T05:56:16.032856+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
