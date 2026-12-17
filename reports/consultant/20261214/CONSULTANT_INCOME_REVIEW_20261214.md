# 顾问 Alpha 收入复盘 · 2026-12-14

核对范围为 BRAIN 全账号，日期取平台美东记账日。ACTIVE 提交通至 12 月 13 日，收入通至 12 月 12 日。金额均为 USD。下表中的空缺表示平台没有返回当日金额。

| 12 月记账日 | 普通 ACTIVE | Super ACTIVE | 普通 Alpha 地区 | Base Payment |
|---|---:|---:|---|---:|
| 1 | 3 | 0 | USA×2、HKG | 1.89 |
| 2 | 0 | 1 | — | — |
| 3 | 4 | 1 | USA×4 | 1.67 |
| 4 | 2 | 1 | USA×2 | 1.48 |
| 5 | 4 | 1 | USA×4 | 1.68 |
| 6 | 4 | 1 | USA×4 | 1.71 |
| 7 | 4 | 1 | USA×2、ASI、GLB | 1.77 |
| 8 | 2 | 1 | CHN×2 | 1.72 |
| 9 | 4 | 1 | USA×4 | 1.68 |
| 10 | 4 | 1 | USA、ASI、GLB、CHN | 1.75 |
| 11 | 4 | 1 | USA×3、CHN | 1.74 |
| 12 | 4 | 1 | USA×4 | 1.66 |
| 13 | 4 | 1 | CHN×4 | — |

Base Payment 合计 18.75，有金额的 11 天日均 1.70，同期 Other Payment 为 0。每天 4 个普通加 1 个 Super 的 8 个有金额日，均值为 1.71。其间 5 个纯 USA 日均 1.68，3 个跨地区日均 1.75。3 个跨地区日同时集中在样本后段，日期、信号质量、主题和权重变化都可能影响比较。

## 存量和近期研究方向

311 个 ACTIVE 包含 299 个普通和 12 个 Super。普通 Alpha 中 USA 286、CHN 8、ASI 2、GLB 2、HKG 1。所有 Alpha 都是 Delay 1，12 个 Super 都是 USA。在 12 月的 43 个普通 Alpha 中，30 个是 USA，29 个 USA 表达式包含相同的衰减和中性化嵌套，22 个包含 `sales/assets`。字段出现次数不能衡量该字段在组合中的实际贡献。

| 12 月已提交普通 Alpha | 数量 | 样本内 Sharpe 中位数 | 样本内 Fitness 中位数 | 样本内最大回撤中位数 | 平台生产相关性中位数 |
|---|---:|---:|---:|---:|---:|
| USA/D1 | 30 | 2.00 | 1.40 | 3.68% | 0.675 |
| CHN/D1 | 8 | 3.12 | 3.16 | 7.64% | 0.668 |
| ASI/D1 | 2 | 3.02 | 2.15 | 3.35% | 0.688 |

优先补 CHN/D1 与 ASI/D1，同时用现有 USA 信号作对照。CHN 的 O0RmXnKq 原始 Sharpe 3.15、风险中性化后 3.75，P0xXJz8K 原始 3.84、风险中性化后 1.78。下轮应检验不同研究假设、最弱年份、实际可投资约束和回撤共振。ASI 的 vRZ5bvQz 以盈利预测修正筛选价量模型信号，样本内 Sharpe 3.40、生产相关性 0.627、本地与此前 ACTIVE 最大绝对日盈亏相关性 0.367。可从分析师修正的独立贡献入手做拆分对照。[12 月 10 日提交明细](../20261210/CONSULTANT_ALPHA_DAILY_2026-12-10.md)

## 收入机制与优先顺序

1. **建立可用的 Osmosis 组合。** 当前所有范围的已配置积分均为 0。官方指南要求至少 3 个获准的地区与 Delay 组合，每组至少 10 个 Alpha 且恰好分配 100,000 分。按已提交数量初筛，USA/D1 已达到数量要求，CHN/D1 还差 2 个，ASI/D1 和 GLB/D1 各差 8 个。可优先选择 CHN 和 ASI，逐项核对平台可分配状态。候选按日盈亏相关性、回撤是否同步、加入后成本后组合表现挑选。平台按周锁定，有效组合的相对表现参与日基础报酬的 1–2 倍质量乘数计算，形成组合仅代表取得参与条件。[官方 Osmosis 指南](https://platform.worldquantbrain.com/learn/documentation/consultant-information/osmosis-allocation-guide-consultants)
2. **兼顾季度 Genius 进度。** 当前季度面板为 Gold、55 个信号、3 个完整金字塔，组合样本外表现尚无数值。按 ACTIVE 记录中有效金字塔标签，CHN/D1/OTHER 和 ASI/D1/OTHER 都有 2 个，官方成塔条件是至少 3 个。若在两个方向各新增 1 个有独立思路、平台计入对应类别的 Alpha，可同时推进两个金字塔，最终以 Genius 面板为准。组合表现每 4–6 周刷新，季度末提交的 Alpha 对组合表现的贡献可能体现于下季度。[Genius 状态](https://platform.worldquantbrain.com/genius/status)
3. **用同条件的日收入复核。** 每周跟踪 Value Factor、实际 Base Payment、有效 Osmosis 范围和完整金字塔数。当前顾问榜快照的 Value Factor 为 0.5、Weight Factor 为 0。将普通和 Super 成功数相同的日期分组，按地区组合和 Osmosis 是否已生效比较。至少观察数周，同时保留无金额记录的日期。账号只有日级收入，无法从该样本拆出每个 Alpha 的报酬。[账号基础报酬明细](https://api.worldquantbrain.com/users/self/activities/base-payment)
