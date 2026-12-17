# 剔除近月动量

## Alpha

```
group_rank(ts_delay(close, 20) / ts_delay(close, 252), subindustry)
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
| Sharpe | 0.0 | ≥ 1.25 | FAIL |
| Fitness | 0.0 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0404 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0404 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.11 | ≥ 0.0 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0006 | 见平台检查（如有） | — |
| Turnover | 0.0404 | 见平台检查（如有） | — |
| Drawdown | 0.2876 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0JEoKz7
- Name: 剔除近月动量
- Category: Price Volume
- Tags: momentum_skip_month, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 剔除近月反转后检验中期动量。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3v2qad8RQ4kVaobcvIaeGCK
- Updated: 2026-10-15T05:56:13.252504+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
