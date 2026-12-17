# 经营现金流市值比季度标准化变化

## Alpha

```
group_rank(ts_zscore(cashflow_op/cap,60),subindustry)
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
| Sharpe | 1.82 | ≥ 1.25 | PASS |
| Fitness | 1.31 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1517 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1517 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.2 | ≥ 0.79 | PASS |
| SELF_CORRELATION | 0.7497 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0787 | 见平台检查（如有） | — |
| Turnover | 0.1517 | 见平台检查（如有） | — |
| Drawdown | 0.0509 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2ebVOk9
- Name: 经营现金流市值比季度标准化变化
- Category: Hybrid
- Tags: cash_market_zscore_r21, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 参考官方公开研究示例中的美元价格压力和现金流收益率变化，独立构造本候选并以当前账户重新回测。来源：https://worldquantbrain.com/vi/alpha-examples；公开示例成绩不作为本候选成绩。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.82},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.31},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1517},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1517},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.79,"value":1.2},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7497},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7497,1.61,0.0633,0.1307,1.12,0.000968],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7138,1.87,0.1013,0.1907,1.36,0.001062]],"min":null,"max":0.7497}}}
- Progress URL: https://api.worldquantbrain.com/simulations/435Iadcbn4iYbvv12NgqmUdb
- Updated: 2026-10-15T05:56:16.228590+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
