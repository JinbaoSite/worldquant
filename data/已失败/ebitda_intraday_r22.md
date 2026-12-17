# 息税折旧摊销前盈利与日内压力

## Alpha

```
0.5*(rank(ts_rank(ebitda/equity,126)))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 1.78 | ≥ 1.25 | PASS |
| Fitness | 1.18 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1862 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1862 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.4 | ≥ 0.77 | PASS |
| SELF_CORRELATION | 0.8815 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0813 | 见平台检查（如有） | — |
| Turnover | 0.1862 | 见平台检查（如有） | — |
| Drawdown | 0.0361 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: WjlQznOj
- Name: 息税折旧摊销前盈利与日内压力
- Category: Hybrid
- Tags: ebitda_intraday_r22, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验不同信息来源、期权期限和股票池的经济含义差异，实际收益及独立性以重新回测和平台提交检查为准。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.78},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.18},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1862},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1862},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.77,"value":1.4},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.8815},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["vRO3m59d",null,"EQUITY","USA","TOP3000",0.8815,1.83,0.0662,0.1554,1.19,0.000852],["KPmao3lE",null,"EQUITY","USA","TOP3000",0.7973,2.11,0.0732,0.1511,1.47,0.000969],["6XApknNY",null,"EQUITY","USA","TOP3000",0.7301,2.22,0.0831,0.1378,1.72,0.001207]],"min":null,"max":0.8815}}}
- Progress URL: https://api.worldquantbrain.com/simulations/RVG8y7Kr4pxadtrWSWo3m1
- Updated: 2026-11-17T02:23:19.775235+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
