# 多源风险分散组合 R140-09

## Alpha

```
(0.22139298)*scale(ts_decay_linear(group_neutralize((group_rank(-equity / assets, subindustry)),subindustry),4))+(-0.08829277)*scale(ts_decay_linear(group_neutralize((0.5*(if_else(is_nan(group_rank(ts_backfill(goodwill,126)/assets,subindustry)),0.5,group_rank(ts_backfill(goodwill,126)/assets,subindustry)))+0.5*(rank(-(close/open-1)))),subindustry),10))+(0.18506761)*scale(ts_decay_linear(group_neutralize((trade_when(volume > adv20, rank(-returns), -1)),subindustry),10))+(0.11344999)*scale(ts_decay_linear(group_neutralize((rank(-(close / ts_delay(close, 5) - 1)) * rank(volume / adv20)),subindustry),10))+(0.27043844)*scale(ts_decay_linear(group_neutralize((0.5*(group_rank(ts_mean(pcr_vol_30,10),subindustry))+0.5*(rank(ts_rank(operating_income/equity,126)))),subindustry),4))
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
| Sharpe | 2.09 | ≥ 1.25 | PASS |
| Fitness | 1.53 | ≥ 1.0 | PASS |
| LOW_TURNOVER | 0.1823 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.1823 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | PASS |
| LOW_SUB_UNIVERSE_SHARPE | 1.42 | ≥ 0.9 | PASS |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | 0.0972 | 见平台检查（如有） | — |
| Turnover | 0.1823 | 见平台检查（如有） | — |
| Drawdown | 0.0432 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: YPxoM11w
- Name: 多源风险分散组合 R140-09
- Category: Hybrid
- Tags: diversified_sources_r140_09, USA, TOP3000, delay1
- Status: ACTIVE
- Research hypothesis: 组合价格、期权和财务信号，使用粗粒度风险权重及有限对冲项抵消共同风险；先按总暴露归一化各来源，再按历史波动换算组合系数。权重由已有样本内日收益筛选；估算仅用于提出候选，必须重新回测并通过平台检查，不代表样本外验证。
- Submission: 本轮新增正式提交成功；最终重新查询确认 ACTIVE
- Progress URL: https://api.worldquantbrain.com/simulations/1jvvnRc4Y4ITavWH64lW3z6
- Updated: 2026-10-24T23:52:14.701223+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
