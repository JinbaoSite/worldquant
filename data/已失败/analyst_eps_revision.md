# 分析师盈利修正

## Alpha

```
group_rank(ts_delta(est_eps, 60) / (abs(ts_delay(est_eps, 60)) + 0.1), subindustry)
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
| Sharpe | 0.02 | ≥ 1.25 | FAIL |
| Fitness | 0.0 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0527 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0527 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.1 | ≥ 0.01 | FAIL |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0007 | 见平台检查（如有） | — |
| Turnover | 0.0527 | 见平台检查（如有） | — |
| Drawdown | 0.0858 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: rKdvAvO8
- Name: 分析师盈利修正
- Category: Analyst
- Tags: analyst_eps_revision, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 预期盈利上修的漂移效应，独立于股价分母。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3ExOXE4FP4hgaEpk3ipM0VM
- Updated: 2026-10-15T05:56:13.252259+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
