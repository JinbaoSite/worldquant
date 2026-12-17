# 波动标准化价格回归

## Alpha

```
group_rank(-ts_zscore(close, 20), subindustry)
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
| Sharpe | 1.0 | ≥ 1.25 | FAIL |
| Fitness | 0.65 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1889 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1889 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.68 | ≥ 0.43 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0794 | 见平台检查（如有） | — |
| Turnover | 0.1889 | 见平台检查（如有） | — |
| Drawdown | 0.0857 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: vRO3LNP3
- Name: 波动标准化价格回归
- Category: Price Volume
- Tags: price_zscore_reversal20, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 相对自身近期波动标准化价格偏离。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3DDpTzfh4IKaf8dwTrQCbM
- Updated: 2026-10-15T05:56:14.711992+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
