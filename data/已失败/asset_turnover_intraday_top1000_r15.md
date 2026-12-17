# 流动股票资产周转日内组合

## Alpha

```
0.5*(group_rank(sales/assets,subindustry))+0.5*(rank(-(close/open-1)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP1000 |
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
| Sharpe | 1.42 | ≥ 1.25 | PASS |
| Fitness | 1.04 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1191 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1191 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.98 | ≥ 0.75 | PASS |
| SELF_CORRELATION | 0.7467 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.067 | 见平台检查（如有） | — |
| Turnover | 0.1191 | 见平台检查（如有） | — |
| Drawdown | 0.0588 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5KAK8q2
- Name: 流动股票资产周转日内组合
- Category: Hybrid
- Tags: asset_turnover_intraday_top1000_r15, USA, TOP1000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 资产使用效率已显示与日内定价偏离的互补性，本候选检验其与其他经济信息的组合或流动性范围适用性；需重新检查自相关。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.42},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.04},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1191},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1191},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.75,"value":0.98},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7467},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["XgR5oQ9x",null,"EQUITY","USA","TOP3000",0.7467,1.95,0.0894,0.1421,1.55,0.001259],["58jojRr5",null,"EQUITY","USA","TOP3000",0.7047,2.17,0.1016,0.1237,1.96,0.001643]],"min":null,"max":0.7467}}}
- Progress URL: https://api.worldquantbrain.com/simulations/b4Z1U6h64Oeci0M0AdRriM
- Updated: 2026-10-15T05:56:16.030893+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
