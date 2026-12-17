# 资产负债表稳健与日内反转

## Alpha

```
0.5 * group_rank(equity / assets, subindustry) + 0.5 * rank(-(close / open - 1))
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
| Sharpe | -0.38 | ≥ 1.25 | FAIL |
| Fitness | -0.15 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.14 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.14 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.09 | ≥ -0.16 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0207 | 见平台检查（如有） | — |
| Turnover | 0.14 | 见平台检查（如有） | — |
| Drawdown | 0.2048 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 58joOoz1
- Name: 资产负债表稳健与日内反转
- Category: Hybrid
- Tags: balance_quality_intraday, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 用较高股本缓冲的低杠杆质量，降低价格压力信号的财务风险暴露。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/16kAkm5Y24jfcy6wDy2K4Qs
- Updated: 2026-10-15T05:56:14.899322+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
