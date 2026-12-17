# 空头拥挤现金流与多日压力

## Alpha

```
(if_else(is_nan(group_rank(ts_backfill(news_short_interest,63),subindustry)),0.5,group_rank(ts_backfill(news_short_interest,63),subindustry)))/3+(group_rank(ts_zscore(cashflow_op/enterprise_value,60),subindustry))/3+(rank(-ts_delta(close,5))*rank(volume/ts_mean(volume,20)))/3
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
| Sharpe | 2.04 | ≥ 1.25 | PASS |
| Fitness | 1.78 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1549 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1549 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.48 | ≥ 0.88 | PASS |
| SELF_CORRELATION | 0.8492 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1184 | 见平台检查（如有） | — |
| Turnover | 0.1549 | 见平台检查（如有） | — |
| Drawdown | 0.0454 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: kqJ2M236
- Name: 空头拥挤现金流与多日压力
- Category: Hybrid
- Tags: short_squeeze_cash_multiday_r27, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 历史可用空头拥挤信息与质量的组合已通过正式检查；进一步检验与其他经济信息的互补性。仅向前携带过去63日的信息，剩余缺失取中性秩，避免使用未来值。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.04},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.78},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1549},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1549},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.88,"value":1.48},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8492},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.8492,1.71,0.0791,0.162,1.19,0.000977],["O0JEoleg",null,"EQUITY","USA","TOP3000",0.7658,1.87,0.1013,0.1907,1.36,0.001062],["88vdXwJl",null,"EQUITY","USA","TOP3000",0.7251,2.45,0.1114,0.1847,1.9,0.001206],["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.7174,1.61,0.0633,0.1307,1.12,0.000968],["A1QM2YlR",null,"EQUITY","USA","TOP3000",0.7028,2.22,0.1117,0.167,1.82,0.001337]],"min":null,"max":0.8492}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3ESsgTeXP4UwbwHzNVm8sDr
- Updated: 2026-10-15T06:11:07.277669+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
