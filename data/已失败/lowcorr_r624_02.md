# 低相关多源组合 R624-02

## Alpha

```
(0.38207539)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(free_cash_flow_reported_value / equity, 126), subindustry)),subindustry),4))+(0.26722803)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))+(0.16721752)*scale(ts_decay_linear(group_neutralize((group_rank(ts_rank(operating_income / equity, 252), subindustry)),subindustry),4))+(-0.24492589)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(-cash/assets, subindustry))+0.5*(rank(ts_rank(operating_income / equity, 126)))),subindustry),4))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Subindustry |
| Decay | 0 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.48 | ≥ 1.25 | PASS |
| Fitness | 0.91 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.098 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.098 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.89 | ≥ 0.64 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0469 | 见平台检查（如有） | — |
| Turnover | 0.098 | 见平台检查（如有） | — |
| Drawdown | 0.0388 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: O0W39WaY
- Name: 低相关多源组合 R624-02
- Category: Hybrid
- Tags: lowcorr_r624_02, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 对全部 ACTIVE 的预估绝对相关系数限制为 0.61，对已有择优保留候选限制为 0.66。仅用于提出候选，须实际回测及重新核验；最终候选间冲突按 Sharpe 高者保留，未作样本外验证。
- Submission: 新增回测未通过平台基础检查
- Progress URL: https://api.worldquantbrain.com/simulations/4uAAqU8LH5bubedTtgbK9vC
- Updated: 2026-11-24T04:01:46.870378+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
