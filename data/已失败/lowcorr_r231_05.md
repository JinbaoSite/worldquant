# 低相关多源组合 R231-05

## Alpha

```
(-0.22821489)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(est_eps / close, 126), subindustry)),subindustry),4))+(0.24839676)*scale(ts_decay_linear(group_neutralize((0.5 * group_rank(ts_rank(cashflow_op / enterprise_value, 126), subindustry) + 0.5 * rank(-(close / open - 1))),subindustry),10))+(-0.11117389)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(cashflow_op/cap, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))+(0.34180440)*scale(ts_decay_linear(group_neutralize((ts_mean((0.3*(group_rank(-equity/assets,subindustry))+0.2*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))), 3)),subindustry),10))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 0 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 2.48 | ≥ 1.25 | PASS |
| Fitness | 1.99 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1644 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1644 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.04 | ≥ 1.07 | PASS |
| SELF_CORRELATION | 0.7117 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1059 | 见平台检查（如有） | — |
| Turnover | 0.1644 | 见平台检查（如有） | — |
| Drawdown | 0.0387 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: npa7Nqqx
- Name: 低相关多源组合 R231-05
- Category: Hybrid
- Tags: lowcorr_r231_05, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.48},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.99},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1644},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1644},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.07,"value":2.04},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7117},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7117,1.87,0.1013,0.1907,1.36,0.001062],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7015,2.92,0.1353,0.1803,2.53,0.001501],["pwdJ2z6b",null,"EQUITY","USA","TOP3000",0.7,2.15,0.1058,0.2071,1.54,0.001022]],"min":null,"max":0.7117}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2RhNQw6em4oG8K3fWoJcOr5
- Updated: 2026-11-19T08:41:25.466115+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
