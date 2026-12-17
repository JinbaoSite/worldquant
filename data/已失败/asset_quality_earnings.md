# 资产盈利与预期估值组合

## Alpha

```
0.5 * group_rank(ts_rank(operating_income / assets, 126), subindustry) + 0.5 * group_rank(ts_rank(est_eps / close, 126), subindustry)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.03 | ≥ 1.25 | PASS |
| Fitness | 1.52 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.122 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.122 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.86 | ≥ 0.88 | PASS |
| SELF_CORRELATION | 0.9426 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0705 | 见平台检查（如有） | — |
| Turnover | 0.122 | 见平台检查（如有） | — |
| Drawdown | 0.0349 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 3qjZz0AX
- Name: 资产盈利与预期估值组合
- Category: Hybrid
- Tags: asset_quality_earnings, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 根据单信号按日期对齐的日PnL分析，组合不同信息来源；实际组合必须重新回测并通过平台自相关检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.03},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.52},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.122},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.122},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.88,"value":1.86},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9426},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.9426,2.14,0.0756,0.1222,1.66,0.001238],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7878,1.61,0.0633,0.1307,1.12,0.000968]],"min":null,"max":0.9426}}}
- Progress URL: https://api.worldquantbrain.com/simulations/vzCy6fR64zOaEqwOYqRkbJ
- Updated: 2026-10-15T05:56:13.415923+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
