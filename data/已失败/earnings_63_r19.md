# 季度窗口盈利预期收益率

## Alpha

```
group_rank(ts_rank(est_eps/close,63),subindustry)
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
| Sharpe | 1.65 | ≥ 1.25 | PASS |
| Fitness | 1.01 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1745 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1745 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.31 | ≥ 0.71 | PASS |
| SELF_CORRELATION | 0.9215 | 0.7 | FAIL |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0657 | 见平台检查（如有） | — |
| Turnover | 0.1745 | 见平台检查（如有） | — |
| Drawdown | 0.0338 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 58joAZ0z
- Name: 季度窗口盈利预期收益率
- Category: Hybrid
- Tags: earnings_63_r19, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验财务信息更新速度与经过日内振幅归一化的价格压力是否匹配；真实回测验证性能和相关性，所有探索均属样本内研究。
- Submission: 提交被平台拒绝：{"is":{"checks":[{"name":"LOW_SHARPE","result":"PASS","limit":1.25,"value":1.65},{"name":"LOW_FITNESS","result":"PASS","limit":1.0,"value":1.01},{"name":"LOW_TURNOVER","result":"PASS","limit":0.01,"value":0.1745},{"name":"HIGH_TURNOVER","result":"PASS","limit":0.7,"value":0.1745},{"name":"CONCENTRATED_WEIGHT","result":"PASS"},{"name":"LOW_SUB_UNIVERSE_SHARPE","result":"PASS","limit":0.71,"value":1.31},{"name":"SELF_CORRELATION","result":"FAIL","limit":0.7,"value":0.9215},{"name":"MATCHES_COMPETITION","result":"PASS","competitions":[{"id":"challenge","name":"Challenge"}]}],"selfCorrelated":{"schema":{"name":"selfCorrelation","title":"Self Correlated","properties":[{"name":"id","title":"Id","type":"string"},{"name":"name","title":"Name","type":"string"},{"name":"instrumentType","title":"Instrument Type","type":"string"},{"name":"region","title":"Region","type":"string"},{"name":"universe","title":"Universe","type":"string"},{"name":"correlation","title":"Correlation","type":"decimal"},{"name":"sharpe","title":"Sharpe","type":"decimal"},{"name":"returns","title":"Returns","type":"percent"},{"name":"turnover","title":"Turnover","type":"percent"},{"name":"fitness","title":"Fitness","type":"decimal"},{"name":"margin","title":"Margin","type":"permyriad"}]},"records":[["LL5AgaRM",null,"EQUITY","USA","TOP3000",0.9215,1.61,0.0633,0.1307,1.12,0.000968],["gJWEmMVK",null,"EQUITY","USA","TOP3000",0.7451,1.9,0.0794,0.1311,1.48,0.001212],["6XAvGLdG",null,"EQUITY","USA","TOP3000",0.7429,1.71,0.0791,0.162,1.19,0.000977],["VkdgO6b0",null,"EQUITY","USA","TOP3000",0.7175,2.14,0.0756,0.1222,1.66,0.001238]],"min":null,"max":0.9215}}}
- Progress URL: https://api.worldquantbrain.com/simulations/3rda5NeRP5c8buH1bznxaHUS
- Updated: 2026-10-15T05:56:16.403801+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
