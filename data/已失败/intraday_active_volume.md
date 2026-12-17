# 放量日内压力更新

## Alpha

```
trade_when(volume > adv20, rank(-(close / open - 1)), -1)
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
| Sharpe | 1.25 | ≥ 1.25 | PASS |
| Fitness | 0.62 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2441 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2441 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.13 | ≥ 0.54 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0608 | 见平台检查（如有） | — |
| Turnover | 0.2441 | 见平台检查（如有） | — |
| Drawdown | 0.0533 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: pwvA6aEb
- Name: 放量日内压力更新
- Category: Price Volume
- Tags: intraday_active_volume, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 仅放量日更新日内压力仓位，检验事件信息持续性。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1ChCXH9qz5jO99K1dP3K3D7i
- Updated: 2026-10-15T05:56:14.712191+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
