# 显著放量三日反转

## Alpha

```
trade_when(volume > 1.5 * adv20, rank(-(close / ts_delay(close, 3) - 1)), -1)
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
| Sharpe | 0.85 | ≥ 1.25 | FAIL |
| Fitness | 0.49 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.114 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.114 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.61 | ≥ 0.37 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0419 | 见平台检查（如有） | — |
| Turnover | 0.114 | 见平台检查（如有） | — |
| Drawdown | 0.0602 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: RRAnrKOg
- Name: 显著放量三日反转
- Category: Price Volume
- Tags: volume_shock_3d_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 只在明显放量时更新短期回归信号。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3OtfrS6k14Flc5l12ytGMnNf
- Updated: 2026-10-15T05:56:14.363324+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
