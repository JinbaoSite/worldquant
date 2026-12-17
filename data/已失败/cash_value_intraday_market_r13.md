# 现金流价值日内—MARKET

## Alpha

```
0.5*(rank(ts_rank(cashflow_op/enterprise_value,126)))+0.5*(rank(-(close/open-1)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Market |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.33 | ≥ 1.25 | PASS |
| Fitness | 1.05 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.2218 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2218 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.22 | ≥ 0.58 | PASS |
| SELF_CORRELATION | 0.8705 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1388 | 见平台检查（如有） | — |
| Turnover | 0.2218 | 见平台检查（如有） | — |
| Drawdown | 0.1439 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 1YjQGqPQ
- Name: 现金流价值日内—MARKET
- Category: Hybrid
- Tags: cash_value_intraday_market_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.33},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.05},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.2218},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.2218},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.58,"value":1.22},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8705},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["O0JEoleg",null,"EQUITY","USA","TOP3000",0.8705,1.87,0.1013,0.1907,1.36,0.001062],["rKdvW261",null,"EQUITY","USA","TOP3000",0.7041,2.49,0.1017,0.1467,2.07,0.001387]],"min":null,"max":0.8705}}}
- Progress URL: https://api.worldquantbrain.com/simulations/2Iazwk7J5dVaxR1e0D4t7IZ
- Updated: 2026-10-15T05:56:16.227476+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
