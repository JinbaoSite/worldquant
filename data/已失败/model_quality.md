# 模型质量分数

## Alpha

```
group_rank(ts_mean(fscore_quality, 20), subindustry)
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
| Sharpe | -0.5 | ≥ 1.25 | FAIL |
| Fitness | -0.22 | ≥ 1.0 | FAIL |
| LOW_TURNOVER | 0.0598 | ≥ 0.01 | PASS |
| HIGH_TURNOVER | 0.0598 | ≤ 0.7 | PASS |
| CONCENTRATED_WEIGHT | — | 平台检查 | FAIL |
| LOW_SUB_UNIVERSE_SHARPE | -0.49 | ≥ -0.22 | FAIL |
| SELF_CORRELATION | — | 平台检查 | PENDING |
| MATCHES_COMPETITION | — | 平台检查 | PASS |
| Returns | -0.0245 | 见平台检查（如有） | — |
| Turnover | 0.0598 | 见平台检查（如有） | — |
| Drawdown | 0.2109 | 见平台检查（如有） | — |

## Preperties

- Aplah ID: 9qELJLlq
- Name: 模型质量分数
- Category: Model
- Tags: model_quality, USA, TOP3000, delay1
- Status: UNSUBMITTED
- Research hypothesis: 复合质量评分的行业内优势。
- Submission: 回测未达到提交条件，未提交
- Progress URL: https://api.worldquantbrain.com/simulations/2Ips3haBP4XgbXeUHhshG90
- Updated: 2026-10-15T05:56:13.252309+00:00

注：收益率、换手率、回撤为小数比例。Name、Category、Tags 是本地研究标签。样本内通过不代表样本外有效。
