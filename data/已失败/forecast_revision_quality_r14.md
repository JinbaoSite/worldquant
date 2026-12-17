# 盈利预期修订与质量

## Alpha

```
0.5*(group_rank(ts_delta(est_eps,63)/abs(ts_delay(est_eps,63)),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))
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
| Sharpe | 0.7 | ≥ 1.25 | FAIL |
| Fitness | 0.34 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0704 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0704 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.52 | ≥ 0.3 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0299 | 见平台检查（如有） | — |
| Turnover | 0.0704 | 见平台检查（如有） | — |
| Drawdown | 0.0559 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3Op6d
- Name: 盈利预期修订与质量
- Category: Hybrid
- Tags: forecast_revision_quality_r14, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验经营效率、融资活动或分析师信息与已有定价信号的互补性；财务和预测字段的缺失及单位由平台检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/t8Q0hemN4jFa8EYiJYuESm
- Updated: 2026-10-15T05:56:16.031322+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
