# 振幅标准化日内压力

## Alpha

```
rank((open - close) / (high - low + 0.001))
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
| Sharpe | 1.68 | ≥ 1.25 | PASS |
| Fitness | 0.87 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.5444 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.5444 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.26 | ≥ 0.73 | PASS |
| UNITS | — | 平台检查 | WARNING |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1476 | 见平台检查（如有） | — |
| Turnover | 0.5444 | 见平台检查（如有） | — |
| Drawdown | 0.0726 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: kqJ2KzR8
- Name: 振幅标准化日内压力
- Category: Price Volume
- Tags: range_normalized_intraday, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 比较日内回落占交易区间的比例，检验收盘位置效应。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4ikaBGgVv4MX8XFQYVgxQSU
- Updated: 2026-10-15T05:56:14.363544+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
