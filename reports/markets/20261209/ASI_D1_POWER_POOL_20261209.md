# ASI/D1 Power Pool 回测清单

共完成 642 个新 Alpha 的回测，143 个通过回测指标。截止出表时，60 个获得本期主题及 Power Pool 检查通过，去重后保留 50 个新 Alpha。BRAIN 的正式状态复核时间为 2026-12-09T05:03:25.220159+00:00（UTC）。所有清单条目的状态均为 `UNSUBMITTED`，平台的本期主题检查和 Power Pool 相关性检查均为 `PASS`。

筛选比较了开始挖掘时账号中 6,452 个既有 Alpha，其中 286 个为 ACTIVE。对每条累计 PnL 取相邻交易日之差，用起止日期都相同的区间计算 Pearson 相关系数。仅当正相关系数严格大于 0.70 时才触发剔除。比较样本内 Sharpe，Sharpe 相等时先保留既有 Alpha。新候选之间 Sharpe 相等时依次比较 Fitness 和 Alpha ID。

已对保留清单的 1,225 对组合重新计算相关系数，最高为 0.688192。新候选与历史 Alpha 进行了 322,600 次比对。无法定义 Pearson 相关系数的对数为 300，涉及 6 个历史 Alpha。0 个既有 Alpha 在与保留清单比较时因 Sharpe 较低被标记为本地替换。历史记录保持原状态。

- [ASI_D1_POWER_POOL_20261209.csv](ASI_D1_POWER_POOL_20261209.csv) 提供表达式、仿真设置、样本内指标、主题状态和逐条平台链接。收益、换手和回撤均以小数表示。
- [ASI_D1_POWER_POOL_20261209_pairwise.csv](ASI_D1_POWER_POOL_20261209_pairwise.csv) 提供每对入选 Alpha 的相关系数和共同 PnL 区间数。
- [ASI_D1_POWER_POOL_20261209_correlation_decisions.csv](ASI_D1_POWER_POOL_20261209_correlation_decisions.csv) 提供触发阈值的实测相关系数、双方 Sharpe 及本地取舍。`exclude_new` 表示剔除新候选，`prefer_new_locally` 表示优先保留新候选，`exclude_new_before_platform_check` 表示与历史高 Sharpe 候选重复，提前剔除。`exclude_provisional` 表示通过回测指标的候选在主题核验前因高相关而退出预选，对手的主题核验状态以最终清单为准。
