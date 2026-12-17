# 预期盈利收益率趋势

## Alpha

```
group_rank(ts_rank(est_eps / close, 126), subindustry)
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
| Sharpe | 1.61 | ≥ 1.25 | PASS |
| Fitness | 1.12 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1307 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1307 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.26 | ≥ 0.7 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0633 | 见平台检查（如有） | — |
| Turnover | 0.1307 | 见平台检查（如有） | — |
| Drawdown | 0.0411 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: LL5AgaRM
- Name: 预期盈利收益率趋势
- Category: Analyst
- Tags: earnings_yield_trend_126, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 分析师预期盈利相对股价的变化，作为估值与预期修正信号。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/2zURKH8Cw4NBbnut6BXobUe
- Updated: 2026-10-15T05:56:12.708977+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
