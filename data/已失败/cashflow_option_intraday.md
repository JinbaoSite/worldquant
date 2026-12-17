# 现金流期权与日内三源组合

## Alpha

```
(group_rank(ts_rank(cashflow_op / equity, 126), subindustry)) / 3 + (group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry)) / 3 + (rank(-(close / open - 1))) / 3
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
| Sharpe | 1.85 | ≥ 1.25 | PASS |
| Fitness | 1.38 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.138 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.138 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.61 | ≥ 0.8 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0764 | 见平台检查（如有） | — |
| Turnover | 0.138 | 见平台检查（如有） | — |
| Drawdown | 0.049 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 3qjZAjaQ
- Name: 现金流期权与日内三源组合
- Category: Hybrid
- Tags: cashflow_option_intraday, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 以等权方式组合不同经济信息来源，检验分散能否带来足够性能提升；不假定线性PnL估算等于实际回测。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3JGkeQ1G45cPblxFqW9EE9P
- Updated: 2026-10-15T05:56:13.968140+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
