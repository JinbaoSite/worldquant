# 现金流价值变化与日内压力

## Alpha

```
(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2+(rank(-(close/open-1)))/2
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
| Sharpe | 2.23 | ≥ 1.25 | PASS |
| Fitness | 1.74 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1994 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1994 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.49 | ≥ 0.97 | PASS |
| SELF_CORRELATION | 0.9294 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1209 | 见平台检查（如有） | — |
| Turnover | 0.1994 | 见平台检查（如有） | — |
| Drawdown | 0.0573 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: mLYMW1V1
- Name: 现金流价值变化与日内压力
- Category: Hybrid
- Tags: bt20_cash_change_intraday_r24, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 经营现金流企业价值比的标准化变化已通过平台正式检查，本候选检验其与其他经济信息的互补性；组合必须重新回测和检查，不沿用单一来源的资格。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.23},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.74},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1994},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1994},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.97,"value":1.49},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9294},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["O0JEoleg",null,"EQUITY","USA","TOP3000",0.9294,1.87,0.1013,0.1907,1.36,0.001062],["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.8057,1.71,0.0791,0.162,1.19,0.000977],["88vdXwJl",null,"EQUITY","USA","TOP3000",0.714,2.45,0.1114,0.1847,1.9,0.001206],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7124,2.92,0.1353,0.1803,2.53,0.001501]],"min":null,"max":0.9294}}}
- Progress URL: https://api.worldquantbrain.com/simulations/4l1yHA3OB4VnceuWbtYIy1b
- Updated: 2026-10-15T11:21:21.871773+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
