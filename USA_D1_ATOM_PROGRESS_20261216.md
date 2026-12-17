# USA / D1 单数据集 Alpha 研究进度

截至北京时间 2026-12-16 15:46:46，共发起 7356 条回测，取得 7047 个不同的 Alpha ID（另有 5 条重复、304 条出错或取消、0 条待取回），337 条通过基础检查并获平台单数据集分类。最近一次相关性复核覆盖其中 337 条，保留 32/42 条。

| 主题 | 回测完成 | 基础通过 | 已保留 | 缺口 | Alpha ID（Sharpe） |
|---|---:|---:|---:|---:|---|
| Analyst | 248 | 13 | 3 | 0 | 78vA63bQ（2.87）、MPeW1gd8（2.15）、mL03YkoW（1.91） |
| Earnings | 180 | 15 | 3 | 0 | 2rX0QLxZ（3.42）、akQYNMb6（2.55）、vRpqxlXG（1.92） |
| Fundamental | 76 | 8 | 3 | 0 | O0MYmOKd（2.17）、1Yl9L5Kk（1.78）、3qkb6w36（1.73） |
| Insiders | 1323 | 15 | 2 | 1 | blrkAA6p（1.99）、MPeRMENn（1.78） |
| Institutions | 460 | 22 | 3 | 0 | rKN390K9（2.54）、RRl39Lbg（2.09）、xA26o72W（2.00） |
| Model | 893 | 113 | 2 | 1 | xA26mpAw（3.49）、P0YWA8ww（2.14） |
| News | 1188 | 0 | 0 | 3 |  |
| Option | 381 | 16 | 3 | 0 | P0YW5n3x（2.50）、xA26veNl（2.41）、RRl35WVd（2.27） |
| Other | 25 | 11 | 3 | 0 | 88EogqWW（3.09）、YPErXd3q（2.36）、rKN3EEb8（2.05） |
| Price Volume | 200 | 35 | 3 | 0 | le5q6AKn（3.30）、ZYd5axQj（2.63）、1Yl9VNX6（1.96） |
| Risk | 376 | 60 | 3 | 0 | akQZ3bax（2.91）、pwMXRZRo（2.58）、78vAZKvx（1.65） |
| Sentiment | 691 | 26 | 1 | 2 | qMYreb91（2.09） |
| Short Interest | 50 | 3 | 3 | 0 | LLmjbbGM（2.33）、e7VpgJgg（2.06）、le5qxgL8（1.89） |
| Social Media | 956 | 0 | 0 | 3 |  |

平台标记为 Single Data Set Alpha，六项基础检查全部 PASS，任一 FAIL 或 ERROR 均剔除。以累计盈亏的一阶差分作为日盈亏，在完全相同的起止日期上计算 Pearson 相关系数，至少需要 100 个共同区间。

复核覆盖 321 个已提交 Alpha。与已提交池的绝对相关系数必须低于 0.7。与其他已通过回测的普通 Alpha 绝对相关系数超过 0.7 时，按 Sharpe、Fitness 从高到低排序，平局按 ID 选择。每个主题列出最多 3 个。

[入选结果及表达式](USA_D1_ATOM_SELECTED_20261216.csv) · [筛选记录](USA_D1_ATOM_DECISIONS_20261216.csv) · [回测明细](USA_D1_ATOM_TRIALS_20261216.csv)

按先后顺序排除与已提交池冲突的 7 条、与排序更高的通过项冲突的 295 条、相关性资料不足的 0 条。另有 3 条满足要求的同主题备选。

含同主题备选在内，35 条合格结果与已提交池最大绝对相关系数为 0.665262，这 35 条之间共 595 对，最大绝对相关系数为 0.671295（3qkb6w36 和 O0MYmOKd）。[逐对核验明细](USA_D1_ATOM_PAIRWISE_20261216.csv)

超过每主题 3 条的备选为 Option A1rWxn7Y（Sharpe 1.97）、Option npeJan8x（Sharpe 1.94）、Earnings Wjoq9EgZ（Sharpe 1.88）。这些结果没有计入其他主题的缺口。

已逐条回查平台状态、USA/D1 主题、单数据集分类、表达式、参数及两年 Sharpe。相关性比较池含 321 条已提交记录和 1700 条达到本次筛选门槛的未提交记录（含本轮通过项）。核验时间为 2026-12-16T07:46:37.385111+00:00。

[全部合格项、表达式及参数](USA_D1_ATOM_VERIFIED_20261216.csv) · [与已提交池的逐对核验明细](USA_D1_ATOM_SUBMITTED_CORR_20261216.csv)

仅统计样本内回测。已使用回测结果反复筛选及调参，未进行独立样本外验证。未提交任何 Alpha，平台提交环节的自相关、生产相关性等检查未计为通过。
