# 期权多空隐波差

## Alpha

```
group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)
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
| Sharpe | 1.62 | ≥ 1.25 | PASS |
| Fitness | 1.05 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0866 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0866 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.26 | ≥ 0.7 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0521 | 见平台检查（如有） | — |
| Turnover | 0.0866 | 见平台检查（如有） | — |
| Drawdown | 0.0288 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: bl85o0np
- Name: 期权多空隐波差
- Category: Option
- Tags: option_call_put_spread, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 看涨与看跌期权隐含波动差反映方向性需求。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/vmhdg6R45h69Oe6RbfrKQl
- Updated: 2026-10-15T05:56:12.892584+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
