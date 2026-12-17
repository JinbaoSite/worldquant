# 期权持仓情绪与日内压力

## Alpha

```
0.5*(group_rank(-ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 0.5 | ≥ 1.25 | FAIL |
| Fitness | 0.22 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1421 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1421 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.52 | ≥ 0.22 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0268 | 见平台检查（如有） | — |
| Turnover | 0.1421 | 见平台检查（如有） | — |
| Drawdown | 0.1062 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: gJWEjbgv
- Name: 期权持仓情绪与日内压力
- Category: Hybrid
- Tags: pcr_position_intraday_r12, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验新的信息来源或风险条件能否提供独立定价信息；所有指标和相关性以真实回测及提交检查为准。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/1cssS21H34JlahbBMFtktXR
- Updated: 2026-10-15T05:56:15.861697+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
