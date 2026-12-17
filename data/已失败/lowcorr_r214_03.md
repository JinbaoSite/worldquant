# 低相关多源组合 R214-03

## Alpha

```
(0.20051329)*scale(ts_decay_linear(group_neutralize((0.5 * group_rank(ts_mean(implied_volatility_call_120 - implied_volatility_put_120, 20), subindustry) + 0.5 * rank((vwap - close) / vwap)),subindustry),10))+(-0.10769659)*scale(ts_decay_linear(group_neutralize((rank(-ts_mean(open / ts_delay(close, 1) - 1, 5))),subindustry),10))+(0.28869651)*scale(ts_decay_linear(group_neutralize((((group_rank(-equity/assets,subindustry))+(rank(ts_rank(operating_income/equity,126)))+(group_rank(-(close/open-1),bucket(rank(ts_std_dev(returns,60)),range="0,1,0.1"))))/3),subindustry),10))+(0.04709576)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_rank(news_eps_actual/close,126),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 1.02 | ≥ 1.25 | FAIL |
| Fitness | 0.56 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 1.2209 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 1.2209 | ≤ 0.7 | FAIL |
| CONCENTRATED_WEIGHT | 0.5 | 0.1 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | 0.21 | ≥ 0.44 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.3629 | 见平台检查（如有） | — |
| Turnover | 1.2209 | 见平台检查（如有） | — |
| Drawdown | 0.4976 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: A1xkKXjl
- Name: 低相关多源组合 R214-03
- Category: Hybrid
- Tags: lowcorr_r214_03, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 使用已有信号日 PnL 估算风险配比，对全部当前 ACTIVE 的估算绝对相关系数限制为 0.63。估算仅用于提出候选，须重新回测、核查实际日 PnL 并通过平台正式提交检查；未作样本外验证。
- Submission: 新增回测指标未通过，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/3buPftbx4X5bH4eki7YRrA
- Updated: 2026-11-17T02:13:46.868185+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
