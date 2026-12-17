# 看跌交易风险补偿与intraday

## Alpha

```
0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 1.58 | ≥ 1.25 | PASS |
| Fitness | 0.93 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.2013 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.2013 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 0.79 | ≥ 0.68 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0691 | 见平台检查（如有） | — |
| Turnover | 0.2013 | 见平台检查（如有） | — |
| Drawdown | 0.0619 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: P0Md8nkw
- Name: 看跌交易风险补偿与intraday
- Category: Hybrid
- Tags: put_flow_intraday_r18, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验成长投入或风险补偿信息的互补性。对稀疏财务信息仅使用历史值有限回填，剩余缺失取中性秩。方向选择属于样本内研究，结果需实际回测并接受平台相关性检查。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4AAIYM1D8591cfaEE6UDxbz
- Updated: 2026-10-15T05:56:16.405949+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
