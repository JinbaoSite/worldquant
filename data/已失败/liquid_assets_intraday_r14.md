# 短期流动资产与intraday

## Alpha

```
0.5*(group_rank(cash_st/assets,subindustry))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 0.25 | ≥ 1.25 | FAIL |
| Fitness | 0.09 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.1422 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1422 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.47 | ≥ 0.11 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.019 | 见平台检查（如有） | — |
| Turnover | 0.1422 | 见平台检查（如有） | — |
| Drawdown | 0.2331 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: LL5AM012
- Name: 短期流动资产与intraday
- Category: Hybrid
- Tags: liquid_assets_intraday_r14, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 现金缓冲或盈利现金含量可能提供独立于高杠杆风险的财务质量信息；真实回测检验组合效果。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/FWeHQfGW5bT9zasYVnogkM
- Updated: 2026-10-15T05:56:16.032400+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
