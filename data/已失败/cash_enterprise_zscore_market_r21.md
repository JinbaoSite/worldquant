# 经营现金流企业价值比标准化变化市场中性

## Alpha

```
winsorize(ts_zscore(cashflow_op/enterprise_value,60),std=4)
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Market |
| Decay | 4 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.01 | ≥ 1.25 | FAIL |
| Fitness | 0.78 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.153 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.153 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.11 | ≥ 0.44 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0908 | 见平台检查（如有） | — |
| Turnover | 0.153 | 见平台检查（如有） | — |
| Drawdown | 0.1008 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: xA10V6Vg
- Name: 经营现金流企业价值比标准化变化市场中性
- Category: Hybrid
- Tags: cash_enterprise_zscore_market_r21, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 参考官方公开研究示例中的美元价格压力和现金流收益率变化，独立构造本候选并以当前账户重新回测。来源：https://worldquantbrain.com/vi/alpha-examples；公开示例成绩不作为本候选成绩。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4lY4oOdBd4ZE8YLlHpfPXHU
- Updated: 2026-10-15T05:56:16.402602+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
