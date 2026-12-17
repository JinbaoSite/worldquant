# 模型价值分数

## Alpha

```
group_rank(ts_mean(fscore_value, 20), subindustry)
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
| Sharpe | 0.46 | ≥ 1.25 | FAIL |
| Fitness | 0.23 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0591 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0591 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | 0.48 | ≥ 0.2 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0325 | 见平台检查（如有） | — |
| Turnover | 0.0591 | 见平台检查（如有） | — |
| Drawdown | 0.1033 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEowJv
- Name: 模型价值分数
- Category: Model
- Tags: model_value, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 复合价值评分提供不同于单一盈利收益率的信息。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3qNlhD9No4D0cbm1d6avGGdk
- Updated: 2026-10-15T05:56:13.252403+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
