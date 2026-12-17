# 期权隐波差大盘加权

## Alpha

```
(group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) - 0.5) * rank(cap)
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
| Sharpe | 1.11 | ≥ 1.25 | FAIL |
| Fitness | 0.59 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0864 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0864 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.17 | ≥ 0.48 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0354 | 见平台检查（如有） | — |
| Turnover | 0.0864 | 见平台检查（如有） | — |
| Drawdown | 0.043 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: E5VXqYGR
- Name: 期权隐波差大盘加权
- Category: Option
- Tags: option_spread_largecap_weight, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 隐波差已过 Sharpe 和 Fitness，按市值强调较大股票以检验子股票池失败是否改善。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1yGa5ceG4WabgfyVU6RHtC
- Updated: 2026-10-15T05:56:12.892931+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
