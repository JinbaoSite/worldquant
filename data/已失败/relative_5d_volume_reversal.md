# 相对收益量能反转

## Alpha

```
rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)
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
| Sharpe | 1.24 | ≥ 1.25 | FAIL |
| Fitness | 0.76 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2859 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2859 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.75 | ≥ 0.54 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.106 | 见平台检查（如有） | — |
| Turnover | 0.2859 | 见平台检查（如有） | — |
| Drawdown | 0.0687 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: kqJ2KMGk
- Name: 相对收益量能反转
- Category: Price Volume
- Tags: relative_5d_volume_reversal, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 用相对价格变化替代美元价格变化，检验股票价格水平偏差。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3EUZqMxs5bNaJv1HGvlhmz
- Updated: 2026-10-15T05:56:14.363437+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
