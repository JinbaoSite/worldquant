# 看跌持仓风险补偿与intraday

## Alpha

```
0.5*(group_rank(ts_mean(pcr_oi_120,20),subindustry))+0.5*(rank(-(close/open-1)))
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
| Sharpe | 1.6 | ≥ 1.25 | PASS |
| Fitness | 1.06 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1435 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1435 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.4 | ≥ 0.69 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0627 | 见平台检查（如有） | — |
| Turnover | 0.1435 | 见平台检查（如有） | — |
| Drawdown | 0.0677 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 0mj066k6
- Name: 看跌持仓风险补偿与intraday
- Category: Hybrid
- Tags: put_position_risk_intraday_r17, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 以较高看跌持仓度量对冲需求和风险补偿，检验其与盈利质量或短期压力的互补性；与偏多情绪方向作样本内对照，独立性仍由正式提交检查。
- Submission: 重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/7fpEPfKW4TSaIcCgFs9JJX
- Updated: 2026-10-15T05:56:16.817742+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
