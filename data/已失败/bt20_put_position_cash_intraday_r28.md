# 看跌持仓现金流与日内压力

## Alpha

```
(group_rank(ts_mean(pcr_oi_120,20),subindustry))/3+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/3+(rank(-(close/open-1)))/3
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
| Sharpe | 2.01 | ≥ 1.25 | PASS |
| Fitness | 1.56 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1572 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1572 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.68 | ≥ 0.87 | PASS |
| SELF_CORRELATION | 0.864 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0952 | 见平台检查（如有） | — |
| Turnover | 0.1572 | 见平台检查（如有） | — |
| Drawdown | 0.0335 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: rKdvaexd
- Name: 看跌持仓现金流与日内压力
- Category: Hybrid
- Tags: bt20_put_position_cash_intraday_r28, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 平滑看跌持仓与日内压力的组合已通过正式检查；进一步检验对冲需求或风险补偿信息与其他来源的互补性，所有候选重新回测并接受相关性检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.01},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.56},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1572},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1572},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.87,"value":1.68},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.864},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.864,2.22,0.1117,0.167,1.82,0.001337]],"min":null,"max":0.864}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3qIZnygfz4YSaVSs2PvASf8
- Updated: 2026-10-15T11:21:21.873119+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
