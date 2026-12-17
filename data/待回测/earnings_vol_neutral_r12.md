# 盈利预期与波动率组内日内压力

## Alpha

```
0.5*(group_rank(ts_rank(est_eps/close,126),subindustry))+0.5*group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))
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
| Sharpe | 1.93 | ≥ 1.25 | PASS |
| Fitness | 1.36 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1762 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1762 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.31 | ≥ 0.84 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0879 | 见平台检查（如有） | — |
| Turnover | 0.1762 | 见平台检查（如有） | — |
| Drawdown | 0.0524 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: bl85Rmwp
- Name: 盈利预期与波动率组内日内压力
- Category: Hybrid
- Tags: earnings_vol_neutral_r12, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验新的信息来源或风险条件能否提供独立定价信息；所有指标和相关性以真实回测及提交检查为准。
- Submission: 已发出提交请求，平台尚未确认；保留原ID继续查询，不重复POST
- Progress URL: https://api.worldquantbrain.com/simulations/yhZA58FL4kqcLvJoXsJIW
- Updated: 2026-10-15T05:56:15.862655+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
