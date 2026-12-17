# 期权信息与低权重杠杆风险

## Alpha

```
0.65*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.35*(group_rank(-equity/assets,subindustry))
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
| Sharpe | 2.12 | ≥ 1.25 | PASS |
| Fitness | 1.66 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0853 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0853 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.79 | ≥ 0.92 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.077 | 见平台检查（如有） | — |
| Turnover | 0.0853 | 见平台检查（如有） | — |
| Drawdown | 0.0331 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: zqr1kPRR
- Name: 期权信息与低权重杠杆风险
- Category: Hybrid
- Tags: option_leverage_balanced_r12, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验新的信息来源或风险条件能否提供独立定价信息；所有指标和相关性以真实回测及提交检查为准。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1hunEJ99t52CcdAJhVFihOA
- Updated: 2026-10-15T05:56:15.860913+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
