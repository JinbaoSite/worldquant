# 低相关多源组合 R248-02

## Alpha

```
(0.41915815)*scale(ts_decay_linear(group_neutralize((0.2*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))+0.3*(rank(-(close/open-1)))),subindustry),10))+(-0.34587538)*scale(ts_decay_linear(group_neutralize((ts_mean((0.2*(group_rank(sales/assets,subindustry))+0.5*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.3*(rank(-(close/open-1)))), 3)),subindustry),10))+(0.29473136)*scale(ts_decay_linear(group_neutralize(((if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/2+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/2),subindustry),4))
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
| Sharpe | 2.68 | ≥ 1.25 | PASS |
| Fitness | 2.08 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1534 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1534 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.75 | ≥ 1.16 | PASS |
| SELF_CORRELATION | 0.7269 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0923 | 见平台检查（如有） | — |
| Turnover | 0.1534 | 见平台检查（如有） | — |
| Drawdown | 0.0263 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: MPgwekO9
- Name: 低相关多源组合 R248-02
- Category: Hybrid
- Tags: lowcorr_r248_02, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.68},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.08},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1534},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1534},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.16,"value":1.75},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.7269},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["qML0MKbP",null,"EQUITY","USA","TOP3000",0.7269,2.28,0.1024,0.2251,1.54,0.00091],["58jo5ZjJ",null,"EQUITY","USA","TOP3000",0.7242,2.92,0.1353,0.1803,2.53,0.001501],["A1Qn6wjw",null,"EQUITY","USA","TOP3000",0.7085,1.93,0.08,0.186,1.27,0.00086]],"min":null,"max":0.7269}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3ZrCVdak84Lh8OTBgl4tqPB
- Updated: 2026-11-27T03:01:55.560920+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
