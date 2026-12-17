# 隐含波动期限结构

## Alpha

```
group_rank(ts_mean(implied_volatility_call_30 - implied_volatility_call_180, 20), subindustry)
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
| Sharpe | -0.47 | ≥ 1.25 | FAIL |
| Fitness | -0.23 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0726 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0726 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.17 | ≥ -0.2 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0293 | 见平台检查（如有） | — |
| Turnover | 0.0726 | 见平台检查（如有） | — |
| Drawdown | 0.2381 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 88vdnQv7
- Name: 隐含波动期限结构
- Category: Option
- Tags: option_term_risk, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 短长隐含波动差反映事件风险定价。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4hChJh4w14CybtqRfzLgj2A
- Updated: 2026-10-15T05:56:13.252670+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
