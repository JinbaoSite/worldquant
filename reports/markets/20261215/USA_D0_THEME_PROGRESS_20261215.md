# USA / D0 分主题 Alpha 回测结果

14 个主题各有 3 个 Alpha，共 42 个。最终入选股票池为 TOP3000。BRAIN 账户复核时间为 2026-12-15T07:55:22.575749+00:00。

每个候选均通过平台基础回测检查，并与账户按提交日期查得的 316 个已提交 Alpha 逐一比较。所有入选项与已提交池的最大绝对相关为 **0.477740**。42 个入选项之间共 861 对，最大绝对相关为 **0.691825**。

| 主题 | Alpha ID | Sharpe | Fitness | 最大已提交绝对相关 | 最大入选项绝对相关 |
|---|---|---:|---:|---:|---:|
| Analyst | vRpKLvpd | 4.25 | 2.72 | 0.408840 | 0.668243 |
| Analyst | 1Ylq7z2Q | 4.20 | 2.59 | 0.442938 | 0.668243 |
| Analyst | N1JXpR87 | 4.15 | 2.50 | 0.235783 | 0.628176 |
| Earnings | 3qkMRlaP | 6.06 | 4.18 | 0.191253 | 0.658978 |
| Earnings | akQrn7Ox | 5.48 | 3.14 | 0.185510 | 0.613136 |
| Earnings | 78vk1jab | 5.28 | 3.37 | 0.357050 | 0.658978 |
| Fundamental | xA2Kx7vn | 4.58 | 2.78 | 0.449512 | 0.657136 |
| Fundamental | 58AZwKJ5 | 4.53 | 2.73 | 0.344552 | 0.631992 |
| Fundamental | A1rRwXeY | 4.36 | 2.41 | 0.434798 | 0.657136 |
| Insiders | j2P5ZPb5 | 4.36 | 2.47 | 0.224265 | 0.636421 |
| Insiders | mL0P809X | 4.07 | 2.37 | 0.150197 | 0.636421 |
| Insiders | le5LV5ZO | 3.43 | 1.85 | 0.372232 | 0.569162 |
| Institutions | VkmvpW8b | 5.22 | 3.18 | 0.255223 | 0.636043 |
| Institutions | O0M1GWx7 | 4.70 | 2.91 | 0.436947 | 0.636043 |
| Institutions | blrYQaLm | 4.46 | 2.46 | 0.336183 | 0.686466 |
| Model | omJ1lQKk | 5.55 | 3.44 | 0.388625 | 0.663770 |
| Model | 58AZpE36 | 5.33 | 3.05 | 0.212531 | 0.633701 |
| Model | KP5K9xEE | 4.87 | 2.84 | 0.250193 | 0.663770 |
| News | omJ1lLkv | 5.33 | 2.75 | 0.231071 | 0.691825 |
| News | JjWVGaQn | 5.30 | 2.50 | 0.381919 | 0.691825 |
| News | 2rX1LwXx | 4.92 | 2.83 | 0.326902 | 0.580798 |
| Option | LLmP1Gz6 | 4.63 | 2.63 | 0.435760 | 0.664906 |
| Option | 3qkMjrpe | 4.30 | 1.59 | 0.405668 | 0.674086 |
| Option | WjoEeZVQ | 3.89 | 1.63 | 0.366349 | 0.674086 |
| Other | qMYKAaxV | 5.86 | 2.68 | 0.190826 | 0.556893 |
| Other | QPN1Vx6p | 5.80 | 3.28 | 0.324806 | 0.619425 |
| Other | P0YJ3R8K | 5.60 | 3.55 | 0.455644 | 0.664906 |
| Price Volume | E58ZRakL | 4.72 | 2.21 | 0.211795 | 0.510186 |
| Price Volume | 3qkMjq9e | 4.15 | 1.96 | 0.470545 | 0.657923 |
| Price Volume | omJ1gneb | 3.76 | 1.85 | 0.477740 | 0.686466 |
| Risk | N1JXrd57 | 4.95 | 2.78 | 0.440046 | 0.632874 |
| Risk | rKN1lqzm | 4.85 | 2.79 | 0.345705 | 0.599389 |
| Risk | P0YJ3RXw | 4.58 | 2.28 | 0.386251 | 0.566449 |
| Sentiment | LLmPdeo6 | 5.01 | 2.84 | 0.410270 | 0.603755 |
| Sentiment | WjoEVkrZ | 4.89 | 2.69 | 0.220933 | 0.606094 |
| Sentiment | P0YJOemM | 4.48 | 2.52 | 0.161878 | 0.606094 |
| Short Interest | 3qkMepOz | 5.29 | 3.53 | 0.358274 | 0.685003 |
| Short Interest | akQrx7q9 | 4.26 | 2.19 | 0.264932 | 0.685003 |
| Short Interest | P0YJg7Ex | 3.97 | 1.74 | 0.259573 | 0.423414 |
| Social Media | Xgvj7vK0 | 5.53 | 2.96 | 0.316319 | 0.603755 |
| Social Media | 9qdzE97x | 4.78 | 1.87 | 0.275294 | 0.571273 |
| Social Media | 88Emjekq | 4.26 | 2.27 | 0.162250 | 0.422923 |

## 核验口径

以 BRAIN 的 Sharpe、Fitness、换手率上下限、持仓集中度、子股票池 Sharpe 六项均 PASS 为基础。任何 FAIL 或 ERROR 均排除。最终逐个读取了 42 条平台记录，核对表达式、配置及回测指标。所有入选项的平台状态均为 UNSUBMITTED。

按相同起止交易日对齐累计盈亏的一阶差分，每对至少 100 个共同区间，计算 Pearson 相关系数的绝对值。已提交池的门槛为严格小于 0.7。与已通过回测的候选绝对相关大于 0.7 时保留 Sharpe 较高者，同 Sharpe 按 Fitness、ID 排序。最大值与筛选均使用原始精度，表格数字仅为显示而舍入。

每个 Alpha 仅按主信号的数据类别计入一个主题，部分表达式也使用其他类别的辅助信号。指标为平台样本内回测结果。

[表达式、参数与最相关对象](USA_D0_THEME_SELECTED_20261215.csv) · [入选项全部两两相关](USA_D0_THEME_PAIRWISE_20261215.csv) · [回测明细](USA_D0_THEME_TRIALS_20261215.csv) · [候选筛选明细](../../../private/usa_d0_topics_20261215/correlation_audit.json) · [历史候选冲突与 Sharpe 择优记录](../../../private/usa_d0_topics_20261215/independent_check.json) · [最终平台复核](../../../private/usa_d0_topics_20261215/final_platform_confirmation.json)
