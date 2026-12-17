# 按 Sharpe 顺序提交，目标新增 10 个 ACTIVE

确认成功：10 / 10；候选总数：302。

已有回测候选耗尽后，用户已授权新增低相关研究及回测。每批实际回测完成后，按 Sharpe 降序、Fitness 降序、ID 升序提交通过检查的候选。累计新增 10 个不同 ID 确认 ACTIVE 后停止；历史已有 ACTIVE 不计入，未确认请求只恢复查询。

候选快照：2026-11-17T01:11:42.312299+00:00；最新记录：2026-11-17T02:24:09.020150+00:00；最终核验：2026-11-17T02:23:19.230897+00:00。

结果统计：ACTIVE 10；平台拒绝 292。

已确认 ACTIVE：

| Alpha ID | Sharpe | Fitness |
|---|---|---|
| [mLaZ9WLp](data/已提交/lowcorr_r214_01.md) | 3.1 | 2.8 |
| [VkNOJr3G](data/已提交/lowcorr_r214_04.md) | 2.63 | 2.37 |
| [qM7gZMdK](data/已提交/lowcorr_r214_07.md) | 2.53 | 2.1 |
| [Xga1EqKx](data/已提交/lowcorr_r214_09.md) | 2.5 | 2.12 |
| [VkNq0bxb](data/已提交/mine50_20261115_0179.md) | 2.38 | 2.0 |
| [YPaQq3rA](data/已提交/lowcorr_r214_02.md) | 2.26 | 1.92 |
| [E5QWzeGm](data/已提交/diversified_sources_r203_05.md) | 1.61 | 1.2 |
| [N1PmJ6qw](data/已提交/diversified_sources_r212_12.md) | 1.6 | 1.1 |
| [E5QWzWR0](data/已提交/leverage_quality_intraday_top500_r22.md) | 1.58 | 1.21 |
| [A1xZmzYX](data/已提交/option_leverage_market_r22.md) | 1.42 | 1.3 |

全部尝试记录：

| 顺序 | Alpha ID | Alpha | Sharpe | Fitness | 结果 |
|---|---|---|---|---|---|
| 1 | O0WPgJvq | [多源信号平滑3日-0041](data/已失败/mine50_20261112_0041.md) | 2.86 | 3.06 | 平台拒绝：SELF_CORRELATION=0.8264（阈值 0.7） |
| 2 | akaZgPzO | [多源信号平滑3日-0054](data/已失败/mine50_20261112_0054.md) | 2.84 | 2.88 | 平台拒绝：SELF_CORRELATION=0.842（阈值 0.7） |
| 3 | blav55vq | [多源信号平滑7日-0342](data/已失败/mine50_20261117_0342.md) | 2.82 | 2.55 | 平台拒绝：SELF_CORRELATION=0.9595（阈值 0.7） |
| 4 | A1xZERRw | [多源信号平滑3日-0034](data/已失败/mine50_20261112_0034.md) | 2.81 | 3.02 | 平台拒绝：SELF_CORRELATION=0.8362（阈值 0.7） |
| 5 | d5aANWz2 | [多源信号平滑3日-0073](data/已失败/mine50_20261113_0073.md) | 2.8 | 2.58 | 平台拒绝：SELF_CORRELATION=0.9869（阈值 0.7） |
| 6 | 1YWb0m8z | [多源信号平滑3日-0037](data/已失败/mine50_20261112_0037.md) | 2.78 | 2.68 | 平台拒绝：SELF_CORRELATION=0.9274（阈值 0.7） |
| 7 | 0mP3a79k | [多源信号平滑3日-0057](data/已失败/mine50_20261112_0057.md) | 2.77 | 2.69 | 平台拒绝：SELF_CORRELATION=0.807（阈值 0.7） |
| 8 | O0WElXRR | [多源信号平滑3日-0081](data/已失败/mine50_20261113_0081.md) | 2.73 | 2.4 | 平台拒绝：SELF_CORRELATION=0.9868（阈值 0.7） |
| 9 | O0WoP3vv | [多源信号平滑7日-0329](data/已失败/mine50_20261117_0329.md) | 2.71 | 2.82 | 平台拒绝：SELF_CORRELATION=0.8802（阈值 0.7） |
| 10 | wpoLMm8Y | [多源信号平滑7日-0338](data/已失败/mine50_20261117_0338.md) | 2.7 | 2.42 | 平台拒绝：SELF_CORRELATION=0.8218（阈值 0.7） |
| 11 | kqaQ2Elz | [多源信号平滑7日-0334](data/已失败/mine50_20261117_0334.md) | 2.69 | 2.83 | 平台拒绝：SELF_CORRELATION=0.8647（阈值 0.7） |
| 12 | LLKA0N8v | [多源信号平滑3日-0071](data/已失败/mine50_20261113_0071.md) | 2.69 | 2.73 | 平台拒绝：SELF_CORRELATION=0.9259（阈值 0.7） |
| 13 | WjlQxPvk | [多源信号平滑3日-0058](data/已失败/mine50_20261112_0058.md) | 2.69 | 2.69 | 平台拒绝：SELF_CORRELATION=0.8155（阈值 0.7） |
| 14 | xAvR8Zan | [多源信号平滑7日-0328](data/已失败/mine50_20261117_0328.md) | 2.69 | 2.67 | 平台拒绝：SELF_CORRELATION=0.844（阈值 0.7） |
| 15 | 3q0zZrEe | [多源信号平滑7日-0340](data/已失败/mine50_20261117_0340.md) | 2.69 | 2.38 | 平台拒绝：SELF_CORRELATION=0.9021（阈值 0.7） |
| 16 | j2aRMXrO | [多源信号平滑3日-0053](data/已失败/mine50_20261112_0053.md) | 2.68 | 2.7 | 平台拒绝：SELF_CORRELATION=0.9581（阈值 0.7） |
| 17 | RRednJWz | [多源信号平滑7日-0332](data/已失败/mine50_20261117_0332.md) | 2.68 | 2.51 | 平台拒绝：SELF_CORRELATION=0.8338（阈值 0.7） |
| 18 | KPgezaRk | [多源信号平滑3日-0133](data/已失败/mine50_20261114_0133.md) | 2.68 | 2.21 | 平台拒绝：SELF_CORRELATION=0.9833（阈值 0.7） |
| 19 | ZYa31Gwx | [多源信号平滑3日-0051](data/已失败/mine50_20261112_0051.md) | 2.67 | 2.46 | 平台拒绝：SELF_CORRELATION=0.8804（阈值 0.7） |
| 20 | RRednMVz | [多源信号平滑7日-0337](data/已失败/mine50_20261117_0337.md) | 2.66 | 2.79 | 平台拒绝：SELF_CORRELATION=0.7976（阈值 0.7） |
| 21 | leaO1gQA | [多源信号平滑3日-0043](data/已失败/mine50_20261112_0043.md) | 2.65 | 2.61 | 平台拒绝：SELF_CORRELATION=0.8363（阈值 0.7） |
| 22 | d5aL2akY | [多源信号平滑3日-0105](data/已失败/mine50_20261113_0105.md) | 2.65 | 2.44 | 平台拒绝：SELF_CORRELATION=0.9659（阈值 0.7） |
| 23 | blav5XpR | [多源信号平滑7日-0336](data/已失败/mine50_20261117_0336.md) | 2.64 | 2.24 | 平台拒绝：SELF_CORRELATION=0.8695（阈值 0.7） |
| 24 | A1xZ2Krw | [多源信号平滑3日-0050](data/已失败/mine50_20261112_0050.md) | 2.63 | 2.7 | 平台拒绝：SELF_CORRELATION=0.8644（阈值 0.7） |
| 25 | qM7rVjkv | [多源信号平滑3日-0039](data/已失败/mine50_20261112_0039.md) | 2.62 | 2.74 | 平台拒绝：SELF_CORRELATION=0.817（阈值 0.7） |
| 26 | 58JoPApn | [多源信号平滑3日-0077](data/已失败/mine50_20261113_0077.md) | 2.62 | 2.26 | 平台拒绝：SELF_CORRELATION=0.9922（阈值 0.7） |
| 27 | ZYa3N6m1 | [多源信号平滑3日-0035](data/已失败/mine50_20261112_0035.md) | 2.61 | 2.86 | 平台拒绝：SELF_CORRELATION=0.8306（阈值 0.7） |
| 28 | 58JoPeQX | [多源信号平滑3日-0078](data/已失败/mine50_20261113_0078.md) | 2.61 | 2.39 | 平台拒绝：SELF_CORRELATION=0.8374（阈值 0.7） |
| 29 | 78YJbp35 | [多源信号平滑7日-0330](data/已失败/mine50_20261117_0330.md) | 2.6 | 2.68 | 平台拒绝：SELF_CORRELATION=0.8021（阈值 0.7） |
| 30 | npaVpxGz | [多源信号平滑3日-0112](data/已失败/mine50_20261113_0112.md) | 2.6 | 2.09 | 平台拒绝：SELF_CORRELATION=0.9788（阈值 0.7） |
| 31 | LLKA0mv2 | [多源信号平滑3日-0076](data/已失败/mine50_20261113_0076.md) | 2.59 | 2.53 | 平台拒绝：SELF_CORRELATION=0.9375（阈值 0.7） |
| 32 | rK7gnqP3 | [多源信号平滑3日-0064](data/已失败/mine50_20261112_0064.md) | 2.58 | 2.67 | 平台拒绝：SELF_CORRELATION=0.8115（阈值 0.7） |
| 33 | Wjl96E0N | [多源信号平滑7日-0333](data/已失败/mine50_20261117_0333.md) | 2.58 | 2.37 | 平台拒绝：SELF_CORRELATION=0.8631（阈值 0.7） |
| 34 | npaV1qva | [多源信号平滑3日-0106](data/已失败/mine50_20261113_0106.md) | 2.58 | 2.25 | 平台拒绝：SELF_CORRELATION=0.9856（阈值 0.7） |
| 35 | d5aV6AYY | [多源信号平滑3日-0067](data/已失败/mine50_20261112_0067.md) | 2.57 | 2.58 | 平台拒绝：SELF_CORRELATION=0.8453（阈值 0.7） |
| 36 | ZYa31RXQ | [多源信号平滑3日-0047](data/已失败/mine50_20261112_0047.md) | 2.56 | 2.83 | 平台拒绝：SELF_CORRELATION=0.7931（阈值 0.7） |
| 37 | QP0eNx7r | [多源信号平滑3日-0125](data/已失败/mine50_20261114_0125.md) | 2.54 | 2.09 | 平台拒绝：SELF_CORRELATION=0.8971（阈值 0.7） |
| 38 | E5QW25K0 | [多源信号平滑3日-0049](data/已失败/mine50_20261112_0049.md) | 2.53 | 2.44 | 平台拒绝：SELF_CORRELATION=0.8634（阈值 0.7） |
| 39 | j2aRMmWO | [多源信号平滑3日-0052](data/已失败/mine50_20261112_0052.md) | 2.51 | 2.52 | 平台拒绝：SELF_CORRELATION=0.8014（阈值 0.7） |
| 40 | qM7rw3r2 | [多源信号平滑3日-0061](data/已失败/mine50_20261112_0061.md) | 2.48 | 2.46 | 平台拒绝：SELF_CORRELATION=0.8238（阈值 0.7） |
| 41 | d5adAX6j | [多源信号平滑7日-0339](data/已失败/mine50_20261117_0339.md) | 2.48 | 2.33 | 平台拒绝：SELF_CORRELATION=0.8179（阈值 0.7） |
| 42 | leaxGzrN | [多源信号平滑3日-0139](data/已失败/mine50_20261114_0139.md) | 2.48 | 1.92 | 平台拒绝：SELF_CORRELATION=0.9704（阈值 0.7） |
| 43 | MP6R2nkM | [多源信号平滑3日-0063](data/已失败/mine50_20261112_0063.md) | 2.47 | 2.5 | 平台拒绝：SELF_CORRELATION=0.8502（阈值 0.7） |
| 44 | npa0eXbl | [多源信号平滑3日-0120](data/已失败/mine50_20261114_0120.md) | 2.47 | 2.06 | 平台拒绝：SELF_CORRELATION=0.8513（阈值 0.7） |
| 45 | 0mPogdWv | [多源信号平滑3日-0138](data/已失败/mine50_20261114_0138.md) | 2.47 | 1.95 | 平台拒绝：SELF_CORRELATION=0.8741（阈值 0.7） |
| 46 | npaRXpna | [多源信号平滑3日-0048](data/已失败/mine50_20261112_0048.md) | 2.46 | 2.57 | 平台拒绝：SELF_CORRELATION=0.8629（阈值 0.7） |
| 47 | 1YW1Z2ZR | [多源信号平滑3日-0176](data/已失败/mine50_20261115_0176.md) | 2.46 | 2.21 | 平台拒绝：SELF_CORRELATION=0.9815（阈值 0.7） |
| 48 | Wjl8Ea3o | [多源信号平滑3日-0096](data/已失败/mine50_20261113_0096.md) | 2.44 | 2.1 | 平台拒绝：SELF_CORRELATION=0.8486（阈值 0.7） |
| 49 | E5QJZXP0 | [多源信号平滑3日-0090](data/已失败/mine50_20261113_0090.md) | 2.44 | 2.01 | 平台拒绝：SELF_CORRELATION=0.8412（阈值 0.7） |
| 50 | xAv0JEWm | [多源信号平滑3日-0080](data/已失败/mine50_20261113_0080.md) | 2.44 | 2.0 | 平台拒绝：SELF_CORRELATION=0.9032（阈值 0.7） |
| 51 | gJavGd6e | [多源信号平滑3日-0156](data/已失败/mine50_20261114_0156.md) | 2.44 | 1.84 | 平台拒绝：SELF_CORRELATION=0.9777（阈值 0.7） |
| 52 | O0WElN6R | [多源信号平滑3日-0069](data/已失败/mine50_20261113_0069.md) | 2.43 | 2.58 | 平台拒绝：SELF_CORRELATION=0.8（阈值 0.7） |
| 53 | gJaxOnLO | [多源信号平滑7日-0331](data/已失败/mine50_20261117_0331.md) | 2.43 | 2.57 | 平台拒绝：SELF_CORRELATION=0.7975（阈值 0.7） |
| 54 | vRAgKqnr | [多源信号平滑3日-0086](data/已失败/mine50_20261113_0086.md) | 2.43 | 2.31 | 平台拒绝：SELF_CORRELATION=0.9789（阈值 0.7） |
| 55 | xAvgKYMg | [多源信号平滑3日-0102](data/已失败/mine50_20261113_0102.md) | 2.43 | 2.13 | 平台拒绝：SELF_CORRELATION=0.9839（阈值 0.7） |
| 56 | QP0X1rm5 | [多源信号平滑3日-0092](data/已失败/mine50_20261113_0092.md) | 2.43 | 2.09 | 平台拒绝：SELF_CORRELATION=0.9332（阈值 0.7） |
| 57 | E5QJZZR0 | [多源信号平滑3日-0083](data/已失败/mine50_20261113_0083.md) | 2.43 | 2.07 | 平台拒绝：SELF_CORRELATION=0.8463（阈值 0.7） |
| 58 | VkNJvLeY | [多源信号平滑3日-0109](data/已失败/mine50_20261113_0109.md) | 2.43 | 2.0 | 平台拒绝：SELF_CORRELATION=0.9915（阈值 0.7） |
| 59 | 9qlbEP1K | [多源信号平滑3日-0193](data/已失败/mine50_20261115_0193.md) | 2.43 | 1.87 | 平台拒绝：SELF_CORRELATION=0.9683（阈值 0.7） |
| 60 | qM7vEeG1 | [多源信号平滑3日-0191](data/已失败/mine50_20261115_0191.md) | 2.43 | 1.87 | 平台拒绝：SELF_CORRELATION=0.9683（阈值 0.7） |
| 61 | GrmJqkq5 | [多源信号平滑3日-0098](data/已失败/mine50_20261113_0098.md) | 2.42 | 2.28 | 平台拒绝：SELF_CORRELATION=0.8044（阈值 0.7） |
| 62 | d5aqz20K | [多源信号平滑3日-0127](data/已失败/mine50_20261114_0127.md) | 2.42 | 1.98 | 平台拒绝：SELF_CORRELATION=0.8865（阈值 0.7） |
| 63 | A1xZ2x3d | [多源信号平滑3日-0059](data/已失败/mine50_20261112_0059.md) | 2.41 | 2.47 | 平台拒绝：SELF_CORRELATION=0.8251（阈值 0.7） |
| 64 | 58JMonxN | [多源信号平滑7日-0335](data/已失败/mine50_20261117_0335.md) | 2.41 | 2.4 | 平台拒绝：SELF_CORRELATION=0.7746（阈值 0.7） |
| 65 | d5aL2NKx | [多源信号平滑3日-0108](data/已失败/mine50_20261113_0108.md) | 2.41 | 2.1 | 平台拒绝：SELF_CORRELATION=0.915（阈值 0.7） |
| 66 | mLaJ6aP2 | [多源信号平滑3日-0171](data/已失败/mine50_20261115_0171.md) | 2.41 | 2.0 | 平台拒绝：SELF_CORRELATION=0.9852（阈值 0.7） |
| 67 | blapr00R | [多源信号平滑3日-0124](data/已失败/mine50_20261114_0124.md) | 2.41 | 1.94 | 平台拒绝：SELF_CORRELATION=0.9852（阈值 0.7） |
| 68 | leaO1Yr5 | [多源信号平滑3日-0045](data/已失败/mine50_20261112_0045.md) | 2.4 | 2.58 | 平台拒绝：SELF_CORRELATION=0.8153（阈值 0.7） |
| 69 | VkNgANJJ | [多源信号平滑3日-0074](data/已失败/mine50_20261113_0074.md) | 2.4 | 2.38 | 平台拒绝：SELF_CORRELATION=0.8667（阈值 0.7） |
| 70 | 9ql12WOq | [多源信号平滑3日-0060](data/已失败/mine50_20261112_0060.md) | 2.4 | 2.36 | 平台拒绝：SELF_CORRELATION=0.8597（阈值 0.7） |
| 71 | O0Wez6K1 | [多源信号平滑3日-0153](data/已失败/mine50_20261114_0153.md) | 2.39 | 1.94 | 平台拒绝：SELF_CORRELATION=0.9933（阈值 0.7） |
| 72 | qM7oQE2Z | [多源信号平滑3日-0072](data/已失败/mine50_20261113_0072.md) | 2.38 | 2.2 | 平台拒绝：SELF_CORRELATION=0.867（阈值 0.7） |
| 73 | VkNq0bxb | [多源信号平滑3日-0179](data/已提交/mine50_20261115_0179.md) | 2.38 | 2.0 | ACTIVE |
| 74 | KPgaKWGx | [多源信号平滑3日-0110](data/已失败/mine50_20261113_0110.md) | 2.38 | 1.93 | 平台拒绝：SELF_CORRELATION=0.9885（阈值 0.7） |
| 75 | 3q0Lq680 | [多源信号平滑3日-0117](data/已失败/mine50_20261113_0117.md) | 2.38 | 1.89 | 平台拒绝：SELF_CORRELATION=0.9796（阈值 0.7） |
| 76 | 78YJE9vL | [多源信号平滑7日-0343](data/已失败/mine50_20261117_0343.md) | 2.37 | 2.5 | 平台拒绝：SELF_CORRELATION=0.7963（阈值 0.7） |
| 77 | WjlQxNbj | [多源信号平滑3日-0055](data/已失败/mine50_20261112_0055.md) | 2.37 | 2.45 | 平台拒绝：SELF_CORRELATION=0.8（阈值 0.7） |
| 78 | omaMx01J | [多源信号平滑3日-0079](data/已失败/mine50_20261113_0079.md) | 2.37 | 2.0 | 平台拒绝：SELF_CORRELATION=0.9895（阈值 0.7） |
| 79 | YP18JdQM | [多源风险分散组合 R213-01](data/已失败/diversified_sources_r213_01.md) | 2.37 | 1.79 | 平台拒绝：SELF_CORRELATION=0.9938（阈值 0.7） |
| 80 | KPgd5e3z | [多源风险分散组合 R41-03](data/已失败/diversified_sources_r41_03.md) | 2.37 | 1.46 | 平台拒绝：SELF_CORRELATION=0.8153（阈值 0.7） |
| 81 | Jj8KVZwe | [多源信号平滑3日-0088](data/已失败/mine50_20261113_0088.md) | 2.36 | 2.23 | 平台拒绝：SELF_CORRELATION=0.8206（阈值 0.7） |
| 82 | VkNJv5E5 | [多源信号平滑3日-0107](data/已失败/mine50_20261113_0107.md) | 2.36 | 2.04 | 平台拒绝：SELF_CORRELATION=0.9881（阈值 0.7） |
| 83 | XgaqzWbz | [多源信号平滑3日-0148](data/已失败/mine50_20261114_0148.md) | 2.35 | 1.95 | 平台拒绝：SELF_CORRELATION=0.9848（阈值 0.7） |
| 84 | gJavGAEK | [多源信号平滑3日-0129](data/已失败/mine50_20261114_0129.md) | 2.35 | 1.87 | 平台拒绝：SELF_CORRELATION=0.9936（阈值 0.7） |
| 85 | pwa0GaQV | [多源信号平滑3日-0152](data/已失败/mine50_20261114_0152.md) | 2.35 | 1.83 | 平台拒绝：SELF_CORRELATION=0.7306（阈值 0.7） |
| 86 | d5agKbgX | [多源信号平滑3日-0204](data/已失败/mine50_20261115_0204.md) | 2.34 | 1.69 | 平台拒绝：SELF_CORRELATION=0.972（阈值 0.7） |
| 87 | qM7qMkY1 | [多源信号平滑3日-0119](data/已失败/mine50_20261113_0119.md) | 2.33 | 2.09 | 平台拒绝：SELF_CORRELATION=0.8648（阈值 0.7） |
| 88 | ZYaqAQXZ | [多源信号平滑3日-0170](data/已失败/mine50_20261115_0170.md) | 2.33 | 1.84 | 平台拒绝：SELF_CORRELATION=0.98（阈值 0.7） |
| 89 | 6XM3KN0G | [多源信号平滑3日-0178](data/已失败/mine50_20261115_0178.md) | 2.33 | 1.68 | 平台拒绝：SELF_CORRELATION=0.8783（阈值 0.7） |
| 90 | 3q0Z8lXN | [多源信号平滑3日-0070](data/已失败/mine50_20261113_0070.md) | 2.32 | 2.17 | 平台拒绝：SELF_CORRELATION=0.8625（阈值 0.7） |
| 91 | 0mPz0va6 | [多源信号平滑7日-0344](data/已失败/mine50_20261117_0344.md) | 2.31 | 2.32 | 平台拒绝：SELF_CORRELATION=0.8351（阈值 0.7） |
| 92 | YPaKOPY6 | [多源信号平滑3日-0066](data/已失败/mine50_20261112_0066.md) | 2.31 | 2.25 | 平台拒绝：SELF_CORRELATION=0.8358（阈值 0.7） |
| 93 | 1YWEqlrX | [多源信号平滑3日-0103](data/已失败/mine50_20261113_0103.md) | 2.31 | 1.99 | 平台拒绝：SELF_CORRELATION=0.9939（阈值 0.7） |
| 94 | 58JR5766 | [多源信号平滑3日-0137](data/已失败/mine50_20261114_0137.md) | 2.31 | 1.85 | 平台拒绝：SELF_CORRELATION=0.9919（阈值 0.7） |
| 95 | zqdaGwjR | [多源信号平滑3日-0136](data/已失败/mine50_20261114_0136.md) | 2.31 | 1.85 | 平台拒绝：SELF_CORRELATION=0.9919（阈值 0.7） |
| 96 | akavkvNv | [多源信号平滑3日-0116](data/已失败/mine50_20261113_0116.md) | 2.31 | 1.83 | 平台拒绝：SELF_CORRELATION=0.9906（阈值 0.7） |
| 97 | oma2rv5J | [多源信号平滑3日-0168](data/已失败/mine50_20261114_0168.md) | 2.31 | 1.8 | 平台拒绝：SELF_CORRELATION=0.7742（阈值 0.7） |
| 98 | RReWJLKe | [多源信号平滑3日-0091](data/已失败/mine50_20261113_0091.md) | 2.3 | 1.89 | 平台拒绝：SELF_CORRELATION=0.9877（阈值 0.7） |
| 99 | 88NAJXl7 | [多源信号平滑3日-0157](data/已失败/mine50_20261114_0157.md) | 2.3 | 1.87 | 平台拒绝：SELF_CORRELATION=0.8459（阈值 0.7） |
| 100 | E5QYRNmL | [多源信号平滑3日-0174](data/已失败/mine50_20261115_0174.md) | 2.3 | 1.79 | 平台拒绝：SELF_CORRELATION=0.9949（阈值 0.7） |
| 101 | A1xZ2wzw | [多源信号平滑3日-0056](data/已失败/mine50_20261112_0056.md) | 2.29 | 2.42 | 平台拒绝：SELF_CORRELATION=0.7788（阈值 0.7） |
| 102 | LLKJPVWv | [多源信号平滑3日-0085](data/已失败/mine50_20261113_0085.md) | 2.29 | 2.08 | 平台拒绝：SELF_CORRELATION=0.9415（阈值 0.7） |
| 103 | leaxGPrN | [多源信号平滑3日-0159](data/已失败/mine50_20261114_0159.md) | 2.29 | 1.87 | 平台拒绝：SELF_CORRELATION=0.9918（阈值 0.7） |
| 104 | npaV1Yv8 | [多源信号平滑3日-0093](data/已失败/mine50_20261113_0093.md) | 2.27 | 2.01 | 平台拒绝：SELF_CORRELATION=0.8728（阈值 0.7） |
| 105 | oma2GVzE | [多源信号平滑3日-0142](data/已失败/mine50_20261114_0142.md) | 2.27 | 2.0 | 平台拒绝：SELF_CORRELATION=0.8832（阈值 0.7） |
| 106 | leaXL0E5 | [多源信号平滑3日-0099](data/已失败/mine50_20261113_0099.md) | 2.27 | 1.99 | 平台拒绝：SELF_CORRELATION=0.9572（阈值 0.7） |
| 107 | A1x6z8Wl | [多源信号平滑3日-0155](data/已失败/mine50_20261114_0155.md) | 2.27 | 1.85 | 平台拒绝：SELF_CORRELATION=0.9841（阈值 0.7） |
| 108 | Jj8KjwME | [多源信号平滑3日-0113](data/已失败/mine50_20261113_0113.md) | 2.26 | 2.16 | 平台拒绝：SELF_CORRELATION=0.7935（阈值 0.7） |
| 109 | xAvgAwEp | [多源信号平滑3日-0118](data/已失败/mine50_20261113_0118.md) | 2.25 | 1.99 | 平台拒绝：SELF_CORRELATION=0.8897（阈值 0.7） |
| 110 | LLKJPpQm | [多源信号平滑3日-0100](data/已失败/mine50_20261113_0100.md) | 2.25 | 1.96 | 平台拒绝：SELF_CORRELATION=0.9071（阈值 0.7） |
| 111 | N1PqVLKg | [多源信号平滑3日-0173](data/已失败/mine50_20261115_0173.md) | 2.25 | 1.75 | 平台拒绝：SELF_CORRELATION=0.9786（阈值 0.7） |
| 112 | 0mPvb1W8 | [多源信号平滑3日-0111](data/已失败/mine50_20261113_0111.md) | 2.24 | 1.88 | 平台拒绝：SELF_CORRELATION=0.9886（阈值 0.7） |
| 113 | pwa0GRKx | [多源信号平滑3日-0149](data/已失败/mine50_20261114_0149.md) | 2.24 | 1.8 | 平台拒绝：SELF_CORRELATION=0.8668（阈值 0.7） |
| 114 | leakM1Ml | [多源信号平滑3日-0214](data/已失败/mine50_20261115_0214.md) | 2.24 | 1.61 | 平台拒绝：SELF_CORRELATION=0.9737（阈值 0.7） |
| 115 | QP0kgQJw | [多源风险分散组合 R121-11](data/已失败/diversified_sources_r121_11.md) | 2.24 | 1.36 | 平台拒绝：SELF_CORRELATION=0.804（阈值 0.7） |
| 116 | 88Nnd9Vz | [多源信号平滑7日-0341](data/已失败/mine50_20261117_0341.md) | 2.23 | 2.31 | 平台拒绝：SELF_CORRELATION=0.8234（阈值 0.7） |
| 117 | N1PMzw5e | [多源信号平滑3日-0131](data/已失败/mine50_20261114_0131.md) | 2.23 | 1.97 | 平台拒绝：SELF_CORRELATION=0.8937（阈值 0.7） |
| 118 | QP0XPd1g | [多源信号平滑3日-0115](data/已失败/mine50_20261113_0115.md) | 2.23 | 1.97 | 平台拒绝：SELF_CORRELATION=0.7896（阈值 0.7） |
| 119 | j2am56LQ | [多源信号平滑3日-0101](data/已失败/mine50_20261113_0101.md) | 2.23 | 1.93 | 平台拒绝：SELF_CORRELATION=0.9591（阈值 0.7） |
| 120 | P059JlWK | [多源信号平滑3日-0095](data/已失败/mine50_20261113_0095.md) | 2.23 | 1.92 | 平台拒绝：SELF_CORRELATION=0.8962（阈值 0.7） |
| 121 | kqaRWp96 | [多源信号平滑3日-0123](data/已失败/mine50_20261114_0123.md) | 2.22 | 2.06 | 平台拒绝：SELF_CORRELATION=0.8552（阈值 0.7） |
| 122 | npaRqOow | [息税折旧摊销前盈利杠杆与日内压力](data/已失败/ebitda_leverage_intraday_r22.md) | 2.22 | 2.02 | 平台拒绝：SELF_CORRELATION=0.8767（阈值 0.7） |
| 123 | d5agKn6K | [多源信号平滑3日-0198](data/已失败/mine50_20261115_0198.md) | 2.22 | 1.69 | 平台拒绝：SELF_CORRELATION=0.9795（阈值 0.7） |
| 124 | WjlnLaqo | [多源信号平滑3日-0197](data/已失败/mine50_20261115_0197.md) | 2.22 | 1.61 | 平台拒绝：SELF_CORRELATION=0.805（阈值 0.7） |
| 125 | bla5exzZ | [多源信号平滑3日-0075](data/已失败/mine50_20261113_0075.md) | 2.21 | 2.2 | 平台拒绝：SELF_CORRELATION=0.8084（阈值 0.7） |
| 126 | Jj8KVwR2 | [多源信号平滑3日-0087](data/已失败/mine50_20261113_0087.md) | 2.21 | 2.14 | 平台拒绝：SELF_CORRELATION=0.8931（阈值 0.7） |
| 127 | Xgaqz628 | [多源信号平滑3日-0132](data/已失败/mine50_20261114_0132.md) | 2.21 | 2.05 | 平台拒绝：SELF_CORRELATION=0.9099（阈值 0.7） |
| 128 | XgaqzjK0 | [多源信号平滑3日-0126](data/已失败/mine50_20261114_0126.md) | 2.21 | 2.04 | 平台拒绝：SELF_CORRELATION=0.939（阈值 0.7） |
| 129 | 6XMxo2d5 | [多源信号平滑3日-0122](data/已失败/mine50_20261114_0122.md) | 2.21 | 2.02 | 平台拒绝：SELF_CORRELATION=0.9517（阈值 0.7） |
| 130 | npaV113l | [多源信号平滑3日-0082](data/已失败/mine50_20261113_0082.md) | 2.21 | 1.98 | 平台拒绝：SELF_CORRELATION=0.8607（阈值 0.7） |
| 131 | 58J3joXk | [多源信号平滑3日-0190](data/已失败/mine50_20261115_0190.md) | 2.21 | 1.66 | 平台拒绝：SELF_CORRELATION=0.7664（阈值 0.7） |
| 132 | xAvMGzbn | [多源信号平滑3日-0140](data/已失败/mine50_20261114_0140.md) | 2.2 | 1.78 | 平台拒绝：SELF_CORRELATION=0.8659（阈值 0.7） |
| 133 | leaO537O | [多源风险分散组合 R41-12](data/已失败/diversified_sources_r41_12.md) | 2.2 | 1.56 | 平台拒绝：SELF_CORRELATION=0.7834（阈值 0.7） |
| 134 | 88NAJqom | [多源信号平滑3日-0134](data/已失败/mine50_20261114_0134.md) | 2.19 | 1.89 | 平台拒绝：SELF_CORRELATION=0.9416（阈值 0.7） |
| 135 | 1YWvKroJ | [多源信号平滑3日-0160](data/已失败/mine50_20261114_0160.md) | 2.19 | 1.83 | 平台拒绝：SELF_CORRELATION=0.8194（阈值 0.7） |
| 136 | blaEYOLK | [多源信号平滑3日-0104](data/已失败/mine50_20261113_0104.md) | 2.19 | 1.82 | 平台拒绝：SELF_CORRELATION=0.9559（阈值 0.7） |
| 137 | npaYPXA3 | [多源信号平滑3日-0177](data/已失败/mine50_20261115_0177.md) | 2.19 | 1.68 | 平台拒绝：SELF_CORRELATION=0.9882（阈值 0.7） |
| 138 | e7awVKJO | [多源风险分散组合 R41-06](data/已失败/diversified_sources_r41_06.md) | 2.19 | 1.61 | 平台拒绝：SELF_CORRELATION=0.8779（阈值 0.7） |
| 139 | VkNnmR6Y | [多源信号平滑3日-0121](data/已失败/mine50_20261114_0121.md) | 2.18 | 2.14 | 平台拒绝：SELF_CORRELATION=0.8953（阈值 0.7） |
| 140 | P05dkVoq | [多源信号平滑3日-0084](data/已失败/mine50_20261113_0084.md) | 2.18 | 2.07 | 平台拒绝：SELF_CORRELATION=0.8805（阈值 0.7） |
| 141 | d5aqzKnJ | [多源信号平滑3日-0150](data/已失败/mine50_20261114_0150.md) | 2.18 | 1.85 | 平台拒绝：SELF_CORRELATION=0.9115（阈值 0.7） |
| 142 | Xgaqernb | [多源信号平滑3日-0163](data/已失败/mine50_20261114_0163.md) | 2.18 | 1.77 | 平台拒绝：SELF_CORRELATION=0.8276（阈值 0.7） |
| 143 | pwa16r5o | [多源信号平滑3日-0226](data/已失败/mine50_20261116_0226.md) | 2.17 | 1.68 | 平台拒绝：SELF_CORRELATION=0.9181（阈值 0.7） |
| 144 | j2aLxvWZ | [多源信号平滑3日-0165](data/已失败/mine50_20261114_0165.md) | 2.16 | 1.71 | 平台拒绝：SELF_CORRELATION=0.9485（阈值 0.7） |
| 145 | N1P91m8L | [多源信号平滑3日-0114](data/已失败/mine50_20261113_0114.md) | 2.15 | 2.01 | 平台拒绝：SELF_CORRELATION=0.872（阈值 0.7） |
| 146 | YPaZzPKA | [多源信号平滑3日-0128](data/已失败/mine50_20261114_0128.md) | 2.15 | 1.98 | 平台拒绝：SELF_CORRELATION=0.8365（阈值 0.7） |
| 147 | wpoxGdA5 | [多源风险分散组合 R101-07](data/已失败/diversified_sources_r101_07.md) | 2.15 | 1.34 | 平台拒绝：SELF_CORRELATION=0.7289（阈值 0.7） |
| 148 | 3q03j30X | [多源信号平滑3日-0194](data/已失败/mine50_20261115_0194.md) | 2.14 | 1.59 | 平台拒绝：SELF_CORRELATION=0.977（阈值 0.7） |
| 149 | pwa0G9lg | [多源信号平滑3日-0162](data/已失败/mine50_20261114_0162.md) | 2.13 | 1.87 | 平台拒绝：SELF_CORRELATION=0.8396（阈值 0.7） |
| 150 | vRA0Gp0a | [多源信号平滑3日-0154](data/已失败/mine50_20261114_0154.md) | 2.13 | 1.8 | 平台拒绝：SELF_CORRELATION=0.9867（阈值 0.7） |
| 151 | pwaov92q | [多源信号平滑3日-0220](data/已失败/mine50_20261115_0220.md) | 2.13 | 1.74 | 平台拒绝：SELF_CORRELATION=0.9908（阈值 0.7） |
| 152 | 1YW1jjeK | [多源信号平滑3日-0206](data/已失败/mine50_20261115_0206.md) | 2.13 | 1.67 | 平台拒绝：SELF_CORRELATION=0.9862（阈值 0.7） |
| 153 | 58J0ejMz | [多源风险分散组合 R81-09](data/已失败/diversified_sources_r81_09.md) | 2.13 | 1.26 | 平台拒绝：SELF_CORRELATION=0.7245（阈值 0.7） |
| 154 | wpog8lAp | [多源信号平滑3日-0097](data/已失败/mine50_20261113_0097.md) | 2.12 | 2.01 | 平台拒绝：SELF_CORRELATION=0.8394（阈值 0.7） |
| 155 | KPgez0KE | [多源信号平滑3日-0130](data/已失败/mine50_20261114_0130.md) | 2.12 | 1.72 | 平台拒绝：SELF_CORRELATION=0.9933（阈值 0.7） |
| 156 | XgaPRnv0 | [多源信号平滑3日-0201](data/已失败/mine50_20261115_0201.md) | 2.12 | 1.64 | 平台拒绝：SELF_CORRELATION=0.9776（阈值 0.7） |
| 157 | 88N7vmpl | [多源信号平滑3日-0183](data/已失败/mine50_20261115_0183.md) | 2.12 | 1.46 | 平台拒绝：SELF_CORRELATION=0.9914（阈值 0.7） |
| 158 | P05ezv7p | [多源信号平滑3日-0143](data/已失败/mine50_20261114_0143.md) | 2.1 | 1.77 | 平台拒绝：SELF_CORRELATION=0.7331（阈值 0.7） |
| 159 | leaxGJ65 | [多源信号平滑3日-0135](data/已失败/mine50_20261114_0135.md) | 2.1 | 1.7 | 平台拒绝：SELF_CORRELATION=0.9895（阈值 0.7） |
| 160 | zqdQrkKX | [多源信号平滑3日-0203](data/已失败/mine50_20261115_0203.md) | 2.1 | 1.55 | 平台拒绝：SELF_CORRELATION=0.9842（阈值 0.7） |
| 161 | wpo6P6gl | [多源信号平滑3日-0169](data/已失败/mine50_20261114_0169.md) | 2.1 | 1.54 | 平台拒绝：SELF_CORRELATION=0.9826（阈值 0.7） |
| 162 | xAv8Wg8b | [多源风险分散组合 R101-08](data/已失败/diversified_sources_r101_08.md) | 2.1 | 1.39 | 平台拒绝：SELF_CORRELATION=0.7596（阈值 0.7） |
| 163 | npaYA0Ed | [多源信号平滑3日-0192](data/已失败/mine50_20261115_0192.md) | 2.09 | 1.6 | 平台拒绝：SELF_CORRELATION=0.9565（阈值 0.7） |
| 164 | pwa0ZrLj | [多源信号平滑3日-0166](data/已失败/mine50_20261114_0166.md) | 2.08 | 1.9 | 平台拒绝：SELF_CORRELATION=0.9909（阈值 0.7） |
| 165 | 0mP9rNg1 | [多源信号平滑3日-0175](data/已失败/mine50_20261115_0175.md) | 2.07 | 1.73 | 平台拒绝：SELF_CORRELATION=0.8148（阈值 0.7） |
| 166 | pwa0GKEV | [多源信号平滑3日-0146](data/已失败/mine50_20261114_0146.md) | 2.06 | 1.7 | 平台拒绝：SELF_CORRELATION=0.9842（阈值 0.7） |
| 167 | akaWd9ZO | [多源信号平滑3日-0247](data/已失败/mine50_20261116_0247.md) | 2.06 | 1.64 | 平台拒绝：SELF_CORRELATION=0.84（阈值 0.7） |
| 168 | e7aqOlYz | [多源信号平滑3日-0223](data/已失败/mine50_20261116_0223.md) | 2.06 | 1.6 | 平台拒绝：SELF_CORRELATION=0.9231（阈值 0.7） |
| 169 | qM7vEOR1 | [多源信号平滑3日-0211](data/已失败/mine50_20261115_0211.md) | 2.06 | 1.45 | 平台拒绝：SELF_CORRELATION=0.9933（阈值 0.7） |
| 170 | akaMV6w2 | [多源信号平滑3日-0185](data/已失败/mine50_20261115_0185.md) | 2.05 | 1.61 | 平台拒绝：SELF_CORRELATION=0.9804（阈值 0.7） |
| 171 | YPan1PZl | [多源信号平滑3日-0221](data/已失败/mine50_20261115_0221.md) | 2.05 | 1.38 | 平台拒绝：SELF_CORRELATION=0.992（阈值 0.7） |
| 172 | LLKqZ0Ym | [多源信号平滑3日-0182](data/已失败/mine50_20261115_0182.md) | 2.04 | 1.73 | 平台拒绝：SELF_CORRELATION=0.8051（阈值 0.7） |
| 173 | Grm3weK5 | [多源信号平滑3日-0238](data/已失败/mine50_20261116_0238.md) | 2.04 | 1.31 | 平台拒绝：SELF_CORRELATION=0.9522（阈值 0.7） |
| 174 | 88N9J90z | [短期期权定价与财务质量](data/已失败/short_option_quality_r22.md) | 2.04 | 1.19 | 平台拒绝：SELF_CORRELATION=0.7997（阈值 0.7） |
| 175 | d5aqoA6v | [多源信号平滑3日-0167](data/已失败/mine50_20261114_0167.md) | 2.03 | 1.81 | 平台拒绝：SELF_CORRELATION=0.7694（阈值 0.7） |
| 176 | Wjlneroo | [多源信号平滑3日-0181](data/已失败/mine50_20261115_0181.md) | 2.03 | 1.56 | 平台拒绝：SELF_CORRELATION=0.9855（阈值 0.7） |
| 177 | YPanxRvl | [多源信号平滑3日-0219](data/已失败/mine50_20261115_0219.md) | 2.03 | 1.46 | 平台拒绝：SELF_CORRELATION=0.9766（阈值 0.7） |
| 178 | pwa0ZY16 | [多源信号平滑3日-0164](data/已失败/mine50_20261114_0164.md) | 2.02 | 1.73 | 平台拒绝：SELF_CORRELATION=0.9185（阈值 0.7） |
| 179 | ZYaWnPrx | [多源信号平滑3日-0254](data/已失败/mine50_20261116_0254.md) | 2.02 | 1.54 | 平台拒绝：SELF_CORRELATION=0.7912（阈值 0.7） |
| 180 | wpoObop1 | [多源信号平滑3日-0172](data/已失败/mine50_20261115_0172.md) | 2.02 | 1.54 | 平台拒绝：SELF_CORRELATION=0.9887（阈值 0.7） |
| 181 | LLKq5Rmm | [多源信号平滑3日-0200](data/已失败/mine50_20261115_0200.md) | 2.01 | 1.51 | 平台拒绝：SELF_CORRELATION=0.9941（阈值 0.7） |
| 182 | d5alxmMj | [多源信号平滑3日-0231](data/已失败/mine50_20261116_0231.md) | 2.01 | 1.35 | 平台拒绝：SELF_CORRELATION=0.9867（阈值 0.7） |
| 183 | oma9l3bE | [多源信号平滑3日-0263](data/已失败/mine50_20261116_0263.md) | 2.01 | 1.25 | 平台拒绝：SELF_CORRELATION=0.9625（阈值 0.7） |
| 184 | 58JR5Gb5 | [多源信号平滑3日-0151](data/已失败/mine50_20261114_0151.md) | 2.0 | 1.83 | 平台拒绝：SELF_CORRELATION=0.8586（阈值 0.7） |
| 185 | 58J3jWZ5 | [多源信号平滑3日-0189](data/已失败/mine50_20261115_0189.md) | 2.0 | 1.38 | 平台拒绝：SELF_CORRELATION=0.9918（阈值 0.7） |
| 186 | QP05a1kp | [多源信号平滑3日-0224](data/已失败/mine50_20261116_0224.md) | 2.0 | 1.38 | 平台拒绝：SELF_CORRELATION=0.9849（阈值 0.7） |
| 187 | 78YOmaaO | [多源信号平滑3日-0141](data/已失败/mine50_20261114_0141.md) | 1.99 | 1.86 | 平台拒绝：SELF_CORRELATION=0.8578（阈值 0.7） |
| 188 | rK7rlzJj | [多源信号平滑3日-0260](data/已失败/mine50_20261116_0260.md) | 1.99 | 1.55 | 平台拒绝：SELF_CORRELATION=0.9772（阈值 0.7） |
| 189 | 6XM3AKYO | [多源信号平滑3日-0205](data/已失败/mine50_20261115_0205.md) | 1.99 | 1.46 | 平台拒绝：SELF_CORRELATION=0.9792（阈值 0.7） |
| 190 | rK7kGZOj | [多源信号平滑3日-0161](data/已失败/mine50_20261114_0161.md) | 1.98 | 1.72 | 平台拒绝：SELF_CORRELATION=0.9142（阈值 0.7） |
| 191 | MP6q3E98 | [多源信号平滑3日-0180](data/已失败/mine50_20261115_0180.md) | 1.97 | 1.65 | 平台拒绝：SELF_CORRELATION=0.7236（阈值 0.7） |
| 192 | QP0qYgmW | [多源信号平滑3日-0212](data/已失败/mine50_20261115_0212.md) | 1.97 | 1.5 | 平台拒绝：SELF_CORRELATION=0.9435（阈值 0.7） |
| 193 | ZYaWp3GQ | [多源信号平滑3日-0227](data/已失败/mine50_20261116_0227.md) | 1.97 | 1.42 | 平台拒绝：SELF_CORRELATION=0.9823（阈值 0.7） |
| 194 | e7aAGxR6 | [多源信号平滑3日-0145](data/已失败/mine50_20261114_0145.md) | 1.94 | 1.67 | 平台拒绝：SELF_CORRELATION=0.8802（阈值 0.7） |
| 195 | qM7bGJqO | [多源信号平滑3日-0158](data/已失败/mine50_20261114_0158.md) | 1.94 | 1.52 | 平台拒绝：SELF_CORRELATION=0.9287（阈值 0.7） |
| 196 | zqdQbl7E | [多源信号平滑3日-0184](data/已失败/mine50_20261115_0184.md) | 1.93 | 1.68 | 平台拒绝：SELF_CORRELATION=0.77（阈值 0.7） |
| 197 | 6XMYw8jJ | [多源信号平滑3日-0225](data/已失败/mine50_20261116_0225.md) | 1.92 | 1.44 | 平台拒绝：SELF_CORRELATION=0.9761（阈值 0.7） |
| 198 | LLKlpZ0m | [多源信号平滑3日-0239](data/已失败/mine50_20261116_0239.md) | 1.92 | 1.44 | 平台拒绝：SELF_CORRELATION=0.9778（阈值 0.7） |
| 199 | N1P5pMmL | [多源信号平滑3日-0230](data/已失败/mine50_20261116_0230.md) | 1.92 | 1.36 | 平台拒绝：SELF_CORRELATION=0.7752（阈值 0.7） |
| 200 | P05qM5jp | [多源信号平滑3日-0208](data/已失败/mine50_20261115_0208.md) | 1.91 | 1.58 | 平台拒绝：SELF_CORRELATION=0.9932（阈值 0.7） |
| 201 | pwa16Z1V | [多源信号平滑3日-0246](data/已失败/mine50_20261116_0246.md) | 1.91 | 1.38 | 平台拒绝：SELF_CORRELATION=0.7454（阈值 0.7） |
| 202 | e7aqOglM | [多源信号平滑3日-0229](data/已失败/mine50_20261116_0229.md) | 1.91 | 1.31 | 平台拒绝：SELF_CORRELATION=0.7654（阈值 0.7） |
| 203 | vRAxOPea | [多源信号平滑3日-0213](data/已失败/mine50_20261115_0213.md) | 1.9 | 1.4 | 平台拒绝：SELF_CORRELATION=0.9948（阈值 0.7） |
| 204 | zqdQrxx8 | [多源信号平滑3日-0218](data/已失败/mine50_20261115_0218.md) | 1.9 | 1.29 | 平台拒绝：SELF_CORRELATION=0.9854（阈值 0.7） |
| 205 | 9qlbEYmV | [多源信号平滑3日-0187](data/已失败/mine50_20261115_0187.md) | 1.89 | 1.62 | 平台拒绝：SELF_CORRELATION=0.8449（阈值 0.7） |
| 206 | d5aqz0lv | [多源信号平滑3日-0144](data/已失败/mine50_20261114_0144.md) | 1.89 | 1.53 | 平台拒绝：SELF_CORRELATION=0.8723（阈值 0.7） |
| 207 | KPgw96Rk | [多源信号平滑3日-0262](data/已失败/mine50_20261116_0262.md) | 1.89 | 1.48 | 平台拒绝：SELF_CORRELATION=0.9896（阈值 0.7） |
| 208 | leaRVKp7 | [多源信号平滑3日-0241](data/已失败/mine50_20261116_0241.md) | 1.89 | 1.35 | 平台拒绝：SELF_CORRELATION=0.8212（阈值 0.7） |
| 209 | 58J3jdeX | [多源信号平滑3日-0217](data/已失败/mine50_20261115_0217.md) | 1.88 | 1.33 | 平台拒绝：SELF_CORRELATION=0.9918（阈值 0.7） |
| 210 | N1P5roNe | [多源信号平滑3日-0259](data/已失败/mine50_20261116_0259.md) | 1.88 | 1.28 | 平台拒绝：SELF_CORRELATION=0.9858（阈值 0.7） |
| 211 | KPgqm78l | [多源信号平滑3日-0202](data/已失败/mine50_20261115_0202.md) | 1.87 | 1.39 | 平台拒绝：SELF_CORRELATION=0.9819（阈值 0.7） |
| 212 | wpoJR0Ld | [多源信号平滑3日-0252](data/已失败/mine50_20261116_0252.md) | 1.86 | 1.39 | 平台拒绝：SELF_CORRELATION=0.9902（阈值 0.7） |
| 213 | 2r5nLdpx | [多源信号平滑3日-0258](data/已失败/mine50_20261116_0258.md) | 1.86 | 1.28 | 平台拒绝：SELF_CORRELATION=0.9606（阈值 0.7） |
| 214 | 2r5nL5ex | [多源信号平滑3日-0266](data/已失败/mine50_20261116_0266.md) | 1.86 | 1.27 | 平台拒绝：SELF_CORRELATION=0.9739（阈值 0.7） |
| 215 | xAvMGj5g | [多源信号平滑3日-0147](data/已失败/mine50_20261114_0147.md) | 1.85 | 1.55 | 平台拒绝：SELF_CORRELATION=0.8954（阈值 0.7） |
| 216 | vRAxO83b | [多源信号平滑3日-0186](data/已失败/mine50_20261115_0186.md) | 1.85 | 1.46 | 平台拒绝：SELF_CORRELATION=0.99（阈值 0.7） |
| 217 | zqdQr101 | [多源信号平滑3日-0188](data/已失败/mine50_20261115_0188.md) | 1.85 | 1.45 | 平台拒绝：SELF_CORRELATION=0.9918（阈值 0.7） |
| 218 | Grm3wqAo | [多源信号平滑3日-0222](data/已失败/mine50_20261116_0222.md) | 1.85 | 1.39 | 平台拒绝：SELF_CORRELATION=0.9158（阈值 0.7） |
| 219 | rK7roWk8 | [多源信号平滑3日-0235](data/已失败/mine50_20261116_0235.md) | 1.85 | 1.26 | 平台拒绝：SELF_CORRELATION=0.9755（阈值 0.7） |
| 220 | mLaxbqJ5 | [多源信号平滑3日-0264](data/已失败/mine50_20261116_0264.md) | 1.84 | 1.2 | 平台拒绝：SELF_CORRELATION=0.8842（阈值 0.7） |
| 221 | 78YKw19Z | [多源信号平滑3日-0236](data/已失败/mine50_20261116_0236.md) | 1.83 | 1.21 | 平台拒绝：SELF_CORRELATION=0.9802（阈值 0.7） |
| 222 | QP0qYQLK | [多源信号平滑3日-0199](data/已失败/mine50_20261115_0199.md) | 1.82 | 1.49 | 平台拒绝：SELF_CORRELATION=0.8519（阈值 0.7） |
| 223 | LLKq5MpL | [多源信号平滑3日-0207](data/已失败/mine50_20261115_0207.md) | 1.82 | 1.4 | 平台拒绝：SELF_CORRELATION=0.9835（阈值 0.7） |
| 224 | e7aqO6Gz | [多源信号平滑3日-0242](data/已失败/mine50_20261116_0242.md) | 1.82 | 1.39 | 平台拒绝：SELF_CORRELATION=0.9913（阈值 0.7） |
| 225 | Grm3wkJO | [多源信号平滑3日-0233](data/已失败/mine50_20261116_0233.md) | 1.82 | 1.33 | 平台拒绝：SELF_CORRELATION=0.9921（阈值 0.7） |
| 226 | LLKl1WYL | [多源信号平滑3日-0255](data/已失败/mine50_20261116_0255.md) | 1.82 | 1.28 | 平台拒绝：SELF_CORRELATION=0.7184（阈值 0.7） |
| 227 | 9qlAwGMq | [多源信号平滑3日-0244](data/已失败/mine50_20261116_0244.md) | 1.81 | 1.36 | 平台拒绝：SELF_CORRELATION=0.9821（阈值 0.7） |
| 228 | akaMV8E1 | [多源信号平滑3日-0215](data/已失败/mine50_20261115_0215.md) | 1.81 | 1.27 | 平台拒绝：SELF_CORRELATION=0.975（阈值 0.7） |
| 229 | xAvmxM6w | [多源信号平滑3日-0228](data/已失败/mine50_20261116_0228.md) | 1.8 | 1.31 | 平台拒绝：SELF_CORRELATION=0.9795（阈值 0.7） |
| 230 | VkNYPq35 | [多源信号平滑3日-0261](data/已失败/mine50_20261116_0261.md) | 1.8 | 1.16 | 平台拒绝：SELF_CORRELATION=0.9929（阈值 0.7） |
| 231 | oma9KJEE | [多源信号平滑3日-0245](data/已失败/mine50_20261116_0245.md) | 1.79 | 1.33 | 平台拒绝：SELF_CORRELATION=0.983（阈值 0.7） |
| 232 | Grm3LdRJ | [多源信号平滑3日-0270](data/已失败/mine50_20261116_0270.md) | 1.78 | 1.18 | 平台拒绝：SELF_CORRELATION=0.7255（阈值 0.7） |
| 233 | WjlQznOj | [息税折旧摊销前盈利与日内压力](data/已失败/ebitda_intraday_r22.md) | 1.78 | 1.18 | 平台拒绝：SELF_CORRELATION=0.8815（阈值 0.7） |
| 234 | qM7mAzpv | [多源信号平滑3日-0232](data/已失败/mine50_20261116_0232.md) | 1.77 | 1.31 | 平台拒绝：SELF_CORRELATION=0.9704（阈值 0.7） |
| 235 | pwa16pK3 | [多源信号平滑3日-0248](data/已失败/mine50_20261116_0248.md) | 1.77 | 1.23 | 平台拒绝：SELF_CORRELATION=0.994（阈值 0.7） |
| 236 | akaWdNEv | [多源信号平滑3日-0234](data/已失败/mine50_20261116_0234.md) | 1.76 | 1.28 | 平台拒绝：SELF_CORRELATION=0.9882（阈值 0.7） |
| 237 | QP0kgq0X | [多源风险分散组合 R101-11](data/已失败/diversified_sources_r101_11.md) | 1.76 | 1.19 | 平台拒绝：SELF_CORRELATION=0.7359（阈值 0.7） |
| 238 | 2r5QjG2Z | [多源信号平滑3日-0209](data/已失败/mine50_20261115_0209.md) | 1.75 | 1.44 | 平台拒绝：SELF_CORRELATION=0.8771（阈值 0.7） |
| 239 | P05X3WQE | [多源信号平滑3日-0256](data/已失败/mine50_20261116_0256.md) | 1.75 | 1.13 | 平台拒绝：SELF_CORRELATION=0.982（阈值 0.7） |
| 240 | YPaW0aG6 | [多源信号平滑3日-0271](data/已失败/mine50_20261116_0271.md) | 1.74 | 1.37 | 平台拒绝：SELF_CORRELATION=0.9895（阈值 0.7） |
| 241 | mLaxbmW2 | [多源信号平滑3日-0269](data/已失败/mine50_20261116_0269.md) | 1.74 | 1.26 | 平台拒绝：SELF_CORRELATION=0.7406（阈值 0.7） |
| 242 | oma9lOYJ | [多源信号平滑3日-0257](data/已失败/mine50_20261116_0257.md) | 1.74 | 1.24 | 平台拒绝：SELF_CORRELATION=0.9905（阈值 0.7） |
| 243 | blaWqqLq | [多源信号平滑3日-0267](data/已失败/mine50_20261116_0267.md) | 1.73 | 1.25 | 平台拒绝：SELF_CORRELATION=0.9815（阈值 0.7） |
| 244 | 1YWn73am | [多源信号平滑3日-0249](data/已失败/mine50_20261116_0249.md) | 1.73 | 1.2 | 平台拒绝：SELF_CORRELATION=0.9846（阈值 0.7） |
| 245 | npaOg6bz | [多源信号平滑3日-0243](data/已失败/mine50_20261116_0243.md) | 1.73 | 1.2 | 平台拒绝：SELF_CORRELATION=0.9876（阈值 0.7） |
| 246 | N1P5pQ1L | [多源信号平滑3日-0240](data/已失败/mine50_20261116_0240.md) | 1.72 | 1.26 | 平台拒绝：SELF_CORRELATION=0.7335（阈值 0.7） |
| 247 | vRAJLQzv | [多源信号平滑3日-0251](data/已失败/mine50_20261116_0251.md) | 1.72 | 1.24 | 平台拒绝：SELF_CORRELATION=0.8983（阈值 0.7） |
| 248 | A1xYQOrQ | [多源信号平滑3日-0196](data/已失败/mine50_20261115_0196.md) | 1.71 | 1.52 | 平台拒绝：SELF_CORRELATION=0.7439（阈值 0.7） |
| 249 | d5alxJbj | [多源信号平滑3日-0250](data/已失败/mine50_20261116_0250.md) | 1.7 | 1.13 | 平台拒绝：SELF_CORRELATION=0.9915（阈值 0.7） |
| 250 | Grm3LqE3 | [多源信号平滑3日-0253](data/已失败/mine50_20261116_0253.md) | 1.69 | 1.11 | 平台拒绝：SELF_CORRELATION=0.9898（阈值 0.7） |
| 251 | leakMEnN | [多源信号平滑3日-0210](data/已失败/mine50_20261115_0210.md) | 1.64 | 1.28 | 平台拒绝：SELF_CORRELATION=0.8728（阈值 0.7） |
| 252 | npaO28qw | [多源信号平滑3日-0268](data/已失败/mine50_20261116_0268.md) | 1.64 | 1.09 | 平台拒绝：SELF_CORRELATION=0.9895（阈值 0.7） |
| 253 | 78YK1Jz8 | [多源信号平滑3日-0265](data/已失败/mine50_20261116_0265.md) | 1.64 | 1.07 | 平台拒绝：SELF_CORRELATION=0.9708（阈值 0.7） |
| 254 | E5QWzeGm | [多源风险分散组合 R203-05](data/已提交/diversified_sources_r203_05.md) | 1.61 | 1.2 | ACTIVE |
| 255 | N1PmJ6qw | [多源风险分散组合 R212-12](data/已提交/diversified_sources_r212_12.md) | 1.6 | 1.1 | ACTIVE |
| 256 | E5QWzWR0 | [大盘杠杆质量日内](data/已提交/leverage_quality_intraday_top500_r22.md) | 1.58 | 1.21 | ACTIVE |
| 257 | wpoJRlr2 | [多源信号平滑3日-0237](data/已失败/mine50_20261116_0237.md) | 1.56 | 1.16 | 平台拒绝：SELF_CORRELATION=0.9828（阈值 0.7） |
| 258 | A1xZmzYX | [市场中性期权与杠杆风险](data/已提交/option_leverage_market_r22.md) | 1.42 | 1.3 | ACTIVE |
| 259 | zqdO1ma8 | [多源信号平滑7日-0364](data/已失败/mine50_20261117_0364.md) | 2.81 | 2.3 | 平台拒绝：SELF_CORRELATION=0.9669（阈值 0.7） |
| 260 | N1PmG198 | [平台已有 Alpha N1PmG198](data/已失败/account_existing_N1PmG198.md) | 2.75 | 2.74 | 平台拒绝：SELF_CORRELATION=0.9439（阈值 0.7） |
| 261 | gJaxEQag | [多源信号平滑7日-0369](data/已失败/mine50_20261117_0369.md) | 2.73 | 2.49 | 平台拒绝：SELF_CORRELATION=0.9391（阈值 0.7） |
| 262 | d5adA822 | [多源信号平滑7日-0350](data/已失败/mine50_20261117_0350.md) | 2.64 | 2.53 | 平台拒绝：SELF_CORRELATION=0.8115（阈值 0.7） |
| 263 | O0WP2g7g | [平台已有 Alpha O0WP2g7g](data/已失败/account_existing_O0WP2g7g.md) | 2.63 | 2.67 | 平台拒绝：SELF_CORRELATION=0.8071（阈值 0.7） |
| 264 | kqaQ2bNL | [多源信号平滑7日-0353](data/已失败/mine50_20261117_0353.md) | 2.56 | 2.34 | 平台拒绝：SELF_CORRELATION=0.7482（阈值 0.7） |
| 265 | LLKkAk3e | [多源信号平滑7日-0361](data/已失败/mine50_20261117_0361.md) | 2.55 | 2.38 | 平台拒绝：SELF_CORRELATION=0.9225（阈值 0.7） |
| 266 | 58JMoGq1 | [多源信号平滑7日-0373](data/已失败/mine50_20261117_0373.md) | 2.54 | 2.15 | 平台拒绝：SELF_CORRELATION=0.9608（阈值 0.7） |
| 267 | ZYareZ2n | [多源信号平滑7日-0347](data/已失败/mine50_20261117_0347.md) | 2.49 | 2.2 | 平台拒绝：SELF_CORRELATION=0.8504（阈值 0.7） |
| 268 | gJaxE7ZO | [多源信号平滑7日-0349](data/已失败/mine50_20261117_0349.md) | 2.47 | 2.34 | 平台拒绝：SELF_CORRELATION=0.9006（阈值 0.7） |
| 269 | rK7AvbXd | [多源信号平滑7日-0358](data/已失败/mine50_20261117_0358.md) | 2.46 | 2.36 | 平台拒绝：SELF_CORRELATION=0.7914（阈值 0.7） |
| 270 | kqaQ2n38 | [多源信号平滑7日-0354](data/已失败/mine50_20261117_0354.md) | 2.44 | 2.28 | 平台拒绝：SELF_CORRELATION=0.742（阈值 0.7） |
| 271 | omaVM2lJ | [多源信号平滑7日-0346](data/已失败/mine50_20261117_0346.md) | 2.41 | 2.35 | 平台拒绝：SELF_CORRELATION=0.8188（阈值 0.7） |
| 272 | KPgkj7ap | [多源信号平滑7日-0367](data/已失败/mine50_20261117_0367.md) | 2.41 | 2.24 | 平台拒绝：SELF_CORRELATION=0.9004（阈值 0.7） |
| 273 | ZYaregKQ | [多源信号平滑7日-0374](data/已失败/mine50_20261117_0374.md) | 2.38 | 2.29 | 平台拒绝：SELF_CORRELATION=0.7792（阈值 0.7） |
| 274 | O0WoEZ9v | [多源信号平滑7日-0363](data/已失败/mine50_20261117_0363.md) | 2.38 | 2.25 | 平台拒绝：SELF_CORRELATION=0.8198（阈值 0.7） |
| 275 | d5adAaxv | [多源信号平滑7日-0372](data/已失败/mine50_20261117_0372.md) | 2.37 | 2.28 | 平台拒绝：SELF_CORRELATION=0.8874（阈值 0.7） |
| 276 | mLaZMZa2 | [多源信号平滑7日-0360](data/已失败/mine50_20261117_0360.md) | 2.34 | 2.34 | 平台拒绝：SELF_CORRELATION=0.7999（阈值 0.7） |
| 277 | KPgkjezz | [多源信号平滑7日-0348](data/已失败/mine50_20261117_0348.md) | 2.34 | 2.26 | 平台拒绝：SELF_CORRELATION=0.7901（阈值 0.7） |
| 278 | npa3MbwE | [多源信号平滑7日-0345](data/已失败/mine50_20261117_0345.md) | 2.33 | 2.14 | 平台拒绝：SELF_CORRELATION=0.8358（阈值 0.7） |
| 279 | gJaxEo5l | [多源信号平滑7日-0357](data/已失败/mine50_20261117_0357.md) | 2.3 | 2.2 | 平台拒绝：SELF_CORRELATION=0.8309（阈值 0.7） |
| 280 | vRAd3d5Q | [多源信号平滑7日-0359](data/已失败/mine50_20261117_0359.md) | 2.28 | 2.2 | 平台拒绝：SELF_CORRELATION=0.8136（阈值 0.7） |
| 281 | d5adA0Gv | [多源信号平滑7日-0365](data/已失败/mine50_20261117_0365.md) | 2.27 | 2.3 | 平台拒绝：SELF_CORRELATION=0.7684（阈值 0.7） |
| 282 | LLKkAqdv | [多源信号平滑7日-0351](data/已失败/mine50_20261117_0351.md) | 2.22 | 2.21 | 平台拒绝：SELF_CORRELATION=0.7674（阈值 0.7） |
| 283 | zqdO1oZV | [多源信号平滑7日-0356](data/已失败/mine50_20261117_0356.md) | 2.21 | 2.09 | 平台拒绝：SELF_CORRELATION=0.8439（阈值 0.7） |
| 284 | 9qlJL6mq | [多源信号平滑7日-0355](data/已失败/mine50_20261117_0355.md) | 2.2 | 2.15 | 平台拒绝：SELF_CORRELATION=0.8091（阈值 0.7） |
| 285 | kqaQ2ogz | [多源信号平滑7日-0370](data/已失败/mine50_20261117_0370.md) | 2.19 | 2.07 | 平台拒绝：SELF_CORRELATION=0.8502（阈值 0.7） |
| 286 | pwa8Axwv | [多源信号平滑7日-0375](data/已失败/mine50_20261117_0375.md) | 2.19 | 1.78 | 平台拒绝：SELF_CORRELATION=0.9539（阈值 0.7） |
| 287 | j2a1bYRQ | [多源信号平滑7日-0368](data/已失败/mine50_20261117_0368.md) | 2.18 | 1.91 | 平台拒绝：SELF_CORRELATION=0.8317（阈值 0.7） |
| 288 | Jj8bZv9O | [多源信号平滑7日-0366](data/已失败/mine50_20261117_0366.md) | 2.16 | 1.93 | 平台拒绝：SELF_CORRELATION=0.8436（阈值 0.7） |
| 289 | Wjl96nPP | [多源信号平滑7日-0352](data/已失败/mine50_20261117_0352.md) | 2.15 | 2.2 | 平台拒绝：SELF_CORRELATION=0.7581（阈值 0.7） |
| 290 | QP0ELaVM | [多源信号平滑7日-0362](data/已失败/mine50_20261117_0362.md) | 2.14 | 2.01 | 平台拒绝：SELF_CORRELATION=0.8456（阈值 0.7） |
| 291 | 9qEwrAg1 | [平台已有 Alpha 9qEwrAg1](data/已失败/account_existing_9qEwrAg1.md) | 2.08 | 1.72 | 平台拒绝：SELF_CORRELATION=0.7806（阈值 0.7） |
| 292 | e75NGw1l | [平台已有 Alpha e75NGw1l](data/已失败/account_existing_e75NGw1l.md) | 2.07 | 1.64 | 平台拒绝：SELF_CORRELATION=0.9856（阈值 0.7） |
| 293 | QP0ELYPp | [多源信号平滑7日-0371](data/已失败/mine50_20261117_0371.md) | 2.04 | 1.94 | 平台拒绝：SELF_CORRELATION=0.7781（阈值 0.7） |
| 294 | 58Er2NXz | [平台已有 Alpha 58Er2NXz](data/已失败/account_existing_58Er2NXz.md) | 1.37 | 1.08 | 平台拒绝：SELF_CORRELATION=0.7171（阈值 0.7） |
| 295 | vR1ZPJea | [平台已有 Alpha vR1ZPJea](data/已失败/account_existing_vR1ZPJea.md) | 1.27 | 1.08 | 平台拒绝：SELF_CORRELATION=0.8094（阈值 0.7） |
| 296 | LLKkAm0n | [多源信号平滑7日-0377](data/已失败/mine50_20261117_0377.md) | 2.64 | 2.32 | 平台拒绝：SELF_CORRELATION=0.9379（阈值 0.7） |
| 297 | O0WoEMr1 | [多源信号平滑7日-0376](data/已失败/mine50_20261117_0376.md) | 2.19 | 1.67 | 平台拒绝：SELF_CORRELATION=0.8442（阈值 0.7） |
| 298 | mLaZ9WLp | [低相关多源组合 R214-01](data/已提交/lowcorr_r214_01.md) | 3.1 | 2.8 | ACTIVE |
| 299 | VkNOJr3G | [低相关多源组合 R214-04](data/已提交/lowcorr_r214_04.md) | 2.63 | 2.37 | ACTIVE |
| 300 | qM7gZMdK | [低相关多源组合 R214-07](data/已提交/lowcorr_r214_07.md) | 2.53 | 2.1 | ACTIVE |
| 301 | Xga1EqKx | [低相关多源组合 R214-09](data/已提交/lowcorr_r214_09.md) | 2.5 | 2.12 | ACTIVE |
| 302 | YPaQq3rA | [低相关多源组合 R214-02](data/已提交/lowcorr_r214_02.md) | 2.26 | 1.92 | ACTIVE |

停止原因：累计 10 个不同 Alpha ID 已独立查询确认 ACTIVE，已停止新增研究及提交
