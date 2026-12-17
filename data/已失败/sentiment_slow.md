# 社交情绪平滑

## Alpha

```
group_rank(ts_mean(scl12_sentiment, 20), subindustry)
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
| Sharpe | -0.5 | ≥ 1.25 | FAIL |
| Fitness | -0.18 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0934 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0934 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.24 | ≥ -0.22 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0168 | 见平台检查（如有） | — |
| Turnover | 0.0934 | 见平台检查（如有） | — |
| Drawdown | 0.1093 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA10PZ0b
- Name: 社交情绪平滑
- Category: Sentiment
- Tags: sentiment_slow, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 平滑短期情绪噪声后检验预期变化。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2uTsmQfEM4uHcE0rfmbnvut
- Updated: 2026-10-15T05:56:12.892639+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
