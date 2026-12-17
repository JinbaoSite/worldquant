# 平台已有 Alpha 58Er2NXz

## Alpha

```
ts_rank(operating_income/cap,250)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Industry |
| Decay | 0 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.37 | ≥ 1.25 | PASS |
| Fitness | 1.08 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1212 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1212 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.57 | ≥ 0.59 | PASS |
| SELF_CORRELATION | 0.7171 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0778 | 见平台检查（如有） | — |
| Turnover | 0.1212 | 见平台检查（如有） | — |
| Drawdown | 0.0736 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 58Er2NXz
- Name: 平台已有 Alpha 58Er2NXz
- Category: Hybrid
- Tags: account_existing_58Er2NXz, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 来自账户已有回测；平台查询确认六项基础检查通过，未新建回测。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.37},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.08},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1212},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1212},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.59,"value":1.57},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7171},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7171,2.14,0.0756,0.1222,1.66,0.001238]],"min":null,"max":0.7171}}}
- Progress URL: —
- Updated: 2026-11-17T02:23:19.830172+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
