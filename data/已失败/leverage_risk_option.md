# 杠杆风险与期权信息

## Alpha

```
0.5 * group_rank(-equity / assets, subindustry) + 0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)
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
| Sharpe | 2.11 | ≥ 1.25 | PASS |
| Fitness | 1.77 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.074 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.074 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.02 | ≥ 0.91 | PASS |
| SELF_CORRELATION | 0.742 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0884 | 见平台检查（如有） | — |
| Turnover | 0.074 | 见平台检查（如有） | — |
| Drawdown | 0.0406 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: leMbljE5
- Name: 杠杆风险与期权信息
- Category: Hybrid
- Tags: leverage_risk_option, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 低杠杆质量与日内信号组合实测为负，检验相反的杠杆风险补偿假设；此为新的样本内假设，仍须回测、子股票池及自相关检查。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.11},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.77},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.074},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.074},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.91,"value":1.02},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.742},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.742,2.39,0.1099,0.1411,2.11,0.001557],["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.7353,2.03,0.0863,0.0434,1.69,0.003976]],"min":null,"max":0.742}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3gKu7V7mZ5glaVGkEQN58CR
- Updated: 2026-10-15T05:56:15.293264+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
