# 期权变化与盈利质量

## Alpha

```
0.5 * group_rank(ts_rank(implied_volatility_call_120 - implied_volatility_put_120, 60), subindustry) + 0.5 * rank(ts_rank(operating_income / equity, 126))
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
| Sharpe | 0.76 | ≥ 1.25 | FAIL |
| Fitness | 0.25 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2437 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2437 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | 0.153846 | 0.1 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | 0.74 | ≥ 0.33 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0271 | 见平台检查（如有） | — |
| Turnover | 0.2437 | 见平台检查（如有） | — |
| Drawdown | 0.0519 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zqr19rlK
- Name: 期权变化与盈利质量
- Category: Hybrid
- Tags: option_change_quality, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 将期权需求变化与慢速盈利质量结合。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/E3QAwa5t4tj9HkK8k4PBp3
- Updated: 2026-10-15T05:56:14.712112+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
