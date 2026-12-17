# 大盘杠杆质量日内

## Alpha

```
((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(rank(-(close/open-1))))/3
```

## Settings

| 参数 | 设置 |
|---|---|
| Type / Language | Regular / Fast Expression |
| Instrument Type | Equity |
| Region / Universe | USA / TOP500 |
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
| Fitness | 1.21 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1036 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1036 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.5 | ≥ 0.75 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0731 | 见平台检查（如有） | — |
| Turnover | 0.1036 | 见平台检查（如有） | — |
| Drawdown | 0.048 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: E5QWzWR0
- Name: 大盘杠杆质量日内
- Category: Hybrid
- Tags: leverage_quality_intraday_top500_r22, USA, TOP500, delay1
- Status: ACTIVE
- Research hypothesis: 检验不同信息来源、期权期限和股票池的经济含义差异，实际收益及独立性以重新回测和平台提交检查为准。
- Submission: 按 Sharpe 顺序正式提交成功，已确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/epcrV6xA4Sqbyr14nBIVqEH
- Updated: 2026-11-17T02:23:19.795901+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
