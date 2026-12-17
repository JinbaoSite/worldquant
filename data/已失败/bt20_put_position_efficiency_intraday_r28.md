# 看跌持仓资产效率与日内压力

## Alpha

```
(group_rank(ts_mean(pcr_oi_120,20),subindustry))/3+(group_rank(sales/assets,subindustry))/3+(rank(-(close/open-1)))/3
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
| Sharpe | 1.46 | ≥ 1.25 | PASS |
| Fitness | 1.16 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1131 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1131 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.02 | ≥ 0.63 | PASS |
| SELF_CORRELATION | 0.8709 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0788 | 见平台检查（如有） | — |
| Turnover | 0.1131 | 见平台检查（如有） | — |
| Drawdown | 0.0938 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: QPYLR00g
- Name: 看跌持仓资产效率与日内压力
- Category: Hybrid
- Tags: bt20_put_position_efficiency_intraday_r28, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 平滑看跌持仓与日内压力的组合已通过正式检查；进一步检验对冲需求或风险补偿信息与其他来源的互补性，所有候选重新回测并接受相关性检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.46},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.16},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1131},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1131},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.63,"value":1.02},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8709},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.8709,1.95,0.0894,0.1421,1.55,0.001259],["58jojRr5",null,"EQUITY","USA","TOP3000",0.829,2.17,0.1016,0.1237,1.96,0.001643],["0mj066k6",null,"EQUITY","USA","TOP3000",0.7506,1.6,0.0627,0.1435,1.06,0.000873]],"min":null,"max":0.8709}}}
- Progress URL: https://api.worldquantbrain.com/simulations/1NOk3zg2v4R7biFEH5kvTyO
- Updated: 2026-10-15T11:21:21.874137+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
