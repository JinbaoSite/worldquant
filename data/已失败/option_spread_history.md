# 期权隐波差历史位置

## Alpha

```
group_rank(ts_rank(implied_volatility_call_120 - implied_volatility_put_120, 60), subindustry)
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
| Sharpe | -0.33 | ≥ 1.25 | FAIL |
| Fitness | -0.06 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.368 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.368 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | 0.153846 | 0.1 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | -0.29 | ≥ -0.14 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0109 | 见平台检查（如有） | — |
| Turnover | 0.368 | 见平台检查（如有） | — |
| Drawdown | 0.121 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: JjPZp7an
- Name: 期权隐波差历史位置
- Category: Option
- Tags: option_spread_history, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 用相对自身历史位置替代股票间隐波差绝对水平，减少结构性差异。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/24Y4X69i24NW9IvgxskjOhn
- Updated: 2026-10-15T05:56:14.712053+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
