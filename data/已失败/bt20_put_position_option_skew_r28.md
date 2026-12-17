# 期权持仓与定价差异

## Alpha

```
(group_rank(ts_mean(pcr_oi_120,20),subindustry))/2+(group_rank(ts_mean(implied_volatility_call_120-implied_volatility_put_120,20),subindustry))/2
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
| Sharpe | 1.36 | ≥ 1.25 | PASS |
| Fitness | 0.87 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0816 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0816 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.43 | ≥ 0.59 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0511 | 见平台检查（如有） | — |
| Turnover | 0.0816 | 见平台检查（如有） | — |
| Drawdown | 0.0613 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: Grgpjok5
- Name: 期权持仓与定价差异
- Category: Hybrid
- Tags: bt20_put_position_option_skew_r28, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 平滑看跌持仓与日内压力的组合已通过正式检查；进一步检验对冲需求或风险补偿信息与其他来源的互补性，所有候选重新回测并接受相关性检查。
- Submission: 回测检查未通过；未正式提交
- Progress URL: https://api.worldquantbrain.com/simulations/Spa0nmn4Fg9ZJrzwxbdvn
- Updated: 2026-10-15T06:27:19.678473+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
