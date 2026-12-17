# 杠杆质量—MARKET

## Alpha

```
0.5*(rank(-equity/assets))+0.5*(rank(ts_rank(operating_income/equity,126)))
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP3000 |
| Delay | 1 |
| Neutralization | Market |
| Decay | 10 |
| Truncation | 0.01 |
| Pasteurization | On |
| NaN Handling | Off |
| Unit Handling | Verify |

## Result

| 指标 | 结果 | 平台要求 | 是否通过 |
| --- | --- | --- | --- |
| Sharpe | 1.2 | ≥ 1.25 | FAIL |
| Fitness | 1.19 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.0343 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0343 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.18 | ≥ 0.52 | PASS |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.1234 | 见平台检查（如有） | — |
| Turnover | 0.0343 | 见平台检查（如有） | — |
| Drawdown | 0.1035 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: d5KAa1ZJ
- Name: 杠杆质量—MARKET
- Category: Hybrid
- Tags: leverage_quality_market_r13, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 检验行业之间与行业内部的定价信息差异，保留实际中性化参数，并依靠平台检查检验风险和独立性。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/4s0L4Tgz056v8JccSmkFDDg
- Updated: 2026-10-15T05:56:16.033105+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
