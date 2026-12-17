# 按 Sharpe 顺序提交，目标新增 10 个 ACTIVE

确认成功：10 / 10；候选总数：85。

按 Sharpe 降序，同分按 Fitness 降序、ID 升序。跳过此前明确失败者；仅使用已有回测，不创建新回测。初始清单耗尽后，补充核查发现的遗漏候选及运行期间完成的回测，每批继续按同一规则排序。达到 10 个不同 ID 的新增 ACTIVE 后停止。未确认的提交先恢复查询，不重复发送。

候选快照：2026-11-19T08:40:04.276814+00:00；最新记录：2026-11-19T08:41:25.668500+00:00；最终核验：2026-11-19T08:41:25.236891+00:00。

结果统计：ACTIVE 10；平台拒绝 1；未处理 74。

已确认 ACTIVE：

| Alpha ID | Sharpe | Fitness |
|---|---|---|
| [Wjl7Ae3O](../../../data/已提交/lowcorr_r231_03.md) | 2.73 | 1.88 |
| [9qlXp27e](../../../data/已提交/lowcorr_r231_07.md) | 2.61 | 2.17 |
| [e7aLdmON](../../../data/已提交/lowcorr_r221_01.md) | 2.59 | 2.08 |
| [lealX9E8](../../../data/已提交/lowcorr_r230_06.md) | 2.56 | 2.24 |
| [O0W7GJ2Y](../../../data/已提交/lowcorr_r231_02.md) | 2.54 | 1.67 |
| [A1xkgqbw](../../../data/已提交/lowcorr_r221_04.md) | 2.51 | 2.15 |
| [zqdmp8A1](../../../data/已提交/lowcorr_r230_02.md) | 2.5 | 1.73 |
| [78YJadex](../../../data/已提交/lowcorr_r221_07.md) | 2.44 | 1.69 |
| [RRedkO70](../../../data/已提交/lowcorr_r220_07.md) | 2.42 | 1.65 |
| [npa2bg8d](../../../data/已提交/lowcorr_r230_19.md) | 2.41 | 2.01 |

全部尝试记录：

| 顺序 | Alpha ID | Alpha | Sharpe | Fitness | 结果 |
|---|---|---|---|---|---|
| 1 | Wjl7Ae3O | [低相关多源组合 R231-03](../../../data/已提交/lowcorr_r231_03.md) | 2.73 | 1.88 | ACTIVE |
| 2 | 9qlXp27e | [低相关多源组合 R231-07](../../../data/已提交/lowcorr_r231_07.md) | 2.61 | 2.17 | ACTIVE |
| 3 | e7aLdmON | [低相关多源组合 R221-01](../../../data/已提交/lowcorr_r221_01.md) | 2.59 | 2.08 | ACTIVE |
| 4 | lealX9E8 | [低相关多源组合 R230-06](../../../data/已提交/lowcorr_r230_06.md) | 2.56 | 2.24 | ACTIVE |
| 5 | O0W7GJ2Y | [低相关多源组合 R231-02](../../../data/已提交/lowcorr_r231_02.md) | 2.54 | 1.67 | ACTIVE |
| 6 | A1xkgqbw | [低相关多源组合 R221-04](../../../data/已提交/lowcorr_r221_04.md) | 2.51 | 2.15 | ACTIVE |
| 7 | zqdmp8A1 | [低相关多源组合 R230-02](../../../data/已提交/lowcorr_r230_02.md) | 2.5 | 1.73 | ACTIVE |
| 8 | npa7Nqqx | [低相关多源组合 R231-05](../../../data/已失败/lowcorr_r231_05.md) | 2.48 | 1.99 | 平台拒绝：SELF_CORRELATION=0.7117（阈值 0.7） |
| 9 | 78YJadex | [低相关多源组合 R221-07](../../../data/已提交/lowcorr_r221_07.md) | 2.44 | 1.69 | ACTIVE |
| 10 | RRedkO70 | [低相关多源组合 R220-07](../../../data/已提交/lowcorr_r220_07.md) | 2.42 | 1.65 | ACTIVE |
| 11 | npa2bg8d | [低相关多源组合 R230-19](../../../data/已提交/lowcorr_r230_19.md) | 2.41 | 2.01 | ACTIVE |

停止原因：已确认新增 10 个不同 Alpha ID 均为 ACTIVE
