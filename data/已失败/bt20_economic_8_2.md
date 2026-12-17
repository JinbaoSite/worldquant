# 经济信号组合 8-2

## Alpha

```
0.2*(group_rank(sales/assets,subindustry))+0.5*(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))+0.3*(rank(-(close/open-1)))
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
| Sharpe | 2.29 | ≥ 1.25 | PASS |
| Fitness | 1.92 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1117 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1117 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.78 | ≥ 0.99 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0878 | 见平台检查（如有） | — |
| Turnover | 0.1117 | 见平台检查（如有） | — |
| Drawdown | 0.0287 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: WjL81Vxo
- Name: 经济信号组合 8-2
- Category: Hybrid
- Tags: bt20_economic_8_2, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 组合估值、盈利质量或期权信息与价格反转；比较固定经济权重下的真实回测结果，仅样本内研究。
- Submission: 回测检查未通过；未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/V5FA2fpS4uobRLYilz2e5t
- Updated: 2026-10-15T07:08:43.498179+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
