# 杠杆质量与振幅归一化压力

## Alpha

```
((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(rank(-(close-open)/max(high-low,close*0.00001))))/3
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
| Sharpe | 2.82 | ≥ 1.25 | PASS |
| Fitness | 2.7 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1267 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1267 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 2.06 | ≥ 1.22 | PASS |
| SELF_CORRELATION | 0.9795 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1162 | 见平台检查（如有） | — |
| Turnover | 0.1267 | 见平台检查（如有） | — |
| Drawdown | 0.0305 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1QMe0jd
- Name: 杠杆质量与振幅归一化压力
- Category: Hybrid
- Tags: leverage_quality_range_r19, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验财务信息更新速度与经过日内振幅归一化的价格压力是否匹配；真实回测验证性能和相关性，所有探索均属样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":2.82},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":2.7},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1267},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1267},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":1.22,"value":2.06},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9795},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["A1QMGLOe",null,"EQUITY","USA","TOP3000",0.9795,2.93,0.123,0.1259,2.9,0.001954],["d5KA0xr2",null,"EQUITY","USA","TOP3000",0.9014,2.03,0.0863,0.0434,1.69,0.003976],["e76o0OPJ",null,"EQUITY","USA","TOP3000",0.8657,2.39,0.1099,0.1411,2.11,0.001557]],"min":null,"max":0.9795}}}
- Progress URL: https://api.worldquantbrain.com/simulations/HB7uPchj4k2cEch1yT1G7z
- Updated: 2026-10-15T05:56:16.403425+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
