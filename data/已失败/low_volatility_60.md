# 低波动风险溢价

## Alpha

```
group_rank(-ts_std_dev(returns, 60), subindustry)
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
| Sharpe | 0.03 | ≥ 1.25 | FAIL |
| Fitness | 0.01 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0336 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0336 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | -0.03 | ≥ 0.01 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0052 | 见平台检查（如有） | — |
| Turnover | 0.0336 | 见平台检查（如有） | — |
| Drawdown | 0.5661 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: j2ebnvqE
- Name: 低波动风险溢价
- Category: Price Volume
- Tags: low_volatility_60, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业内低波动股票的风险调整表现。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/Ev24KfNl4m98ykP3c0sAOe
- Updated: 2026-10-15T05:56:12.892741+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
