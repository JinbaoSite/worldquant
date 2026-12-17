# 相对估值模型变化

## Alpha

```
group_rank(ts_mean(relative_valuation_rank_derivative, 20), subindustry)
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
| Sharpe | -0.82 | ≥ 1.25 | FAIL |
| Fitness | -0.56 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0064 | ≥ 0.01 | FAIL |
| HIGH_TURNOVER | 0.0064 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.54 | ≥ -0.36 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0573 | 见平台检查（如有） | — |
| Turnover | 0.0064 | 见平台检查（如有） | — |
| Drawdown | 0.4079 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2ebZLPZ
- Name: 相对估值模型变化
- Category: Model
- Tags: model_relative_valuation, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 多估值指标综合变化提供不同于单一EPS的估值信息。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/SgGx5b5X53Wa5vglVqWrj4
- Updated: 2026-10-15T05:56:14.363999+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
