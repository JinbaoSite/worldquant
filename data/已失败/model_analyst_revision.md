# 分析师修正模型变化

## Alpha

```
group_rank(ts_mean(analyst_revision_rank_derivative, 20), subindustry)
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
| Sharpe | -0.83 | ≥ 1.25 | FAIL |
| Fitness | -0.56 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0064 | ≥ 0.01 | FAIL |
| HIGH_TURNOVER | 0.0064 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.56 | ≥ -0.36 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0572 | 见平台检查（如有） | — |
| Turnover | 0.0064 | 见平台检查（如有） | — |
| Drawdown | 0.4056 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 2rjb7P95
- Name: 分析师修正模型变化
- Category: Model
- Tags: model_analyst_revision, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 平滑模型中的价格和分析师修正综合信息。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1M5Aa2emp59h8SXN0afFIMo
- Updated: 2026-10-15T05:56:14.364054+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
