# 50 个回测通过且与全部 ACTIVE 低相关的 Alpha

实际双重通过：50 / 50；ACTIVE 比较数量：194；最终复核：完成。

口径：累计 PnL 的日变化，按完整共同日期区间计算 Pearson，逐对至少 100 个区间；与每个 ACTIVE 的绝对相关系数严格 < 0.7（等于 0.7 也淘汰）。基础回测须满足平台六项检查全部 PASS、Sharpe ≥ 1.25、Fitness ≥ 1，无其他 FAIL/ERROR，仅允许提交自相关待定。

已成功提交以平台 ACTIVE 状态为准，分页读取完整集合，并在最终核验前后复查集合一致。仅回测和查询，未正式提交；本地 Pearson 不替代平台提交检查；未作样本外验证，候选之间未施加相关性限制。

[完整 CSV：表达式、参数、指标、最大绝对相关系数](FIFTY_LOWCORR_20261117.csv)

| 名称 | Alpha ID | Sharpe | Fitness | 最大绝对相关系数 | 最相关 ACTIVE | 最少共同区间 | 来源 |
|---|---|---|---|---|---|---|---|
| 低相关多源组合 R220-07 | RRedkO70 | 2.42 | 1.65 | 0.55095040 | A1QMGLOe | 1235 | new_simulation |
| diversified_sources_r202_01 | gJe1qjNl | 1.99 | 1.3 | 0.68650973 | GrW0RwzO | 1235 | existing_reverified |
| 低相关多源组合 R221-01 | e7aLdmON | 2.59 | 2.08 | 0.65991125 | A1QM2YlR | 1235 | new_simulation |
| 低相关多源组合 R221-02 | KPgkXeqk | 2.34 | 1.67 | 0.54127464 | WjLv3l3o | 1235 | new_simulation |
| 低相关多源组合 R221-03 | E5Qkg1jm | 2.16 | 1.5 | 0.50397527 | KPmjZ9zp | 1235 | new_simulation |
| 低相关多源组合 R221-04 | A1xkgqbw | 2.51 | 2.15 | 0.59978187 | A1QMGLOe | 1235 | new_simulation |
| 低相关多源组合 R221-05 | 88NnakK7 | 2.09 | 1.39 | 0.53030768 | 0mjrkKA6 | 1235 | new_simulation |
| 低相关多源组合 R221-06 | 1YWJan0X | 2.37 | 1.91 | 0.59394725 | qM7gZMdK | 1235 | new_simulation |
| 低相关多源组合 R221-07 | 78YJadex | 2.44 | 1.69 | 0.61701181 | JjPZd8GW | 1235 | new_simulation |
| 低相关多源组合 R221-08 | GrmkMo2Z | 1.99 | 1.46 | 0.58106883 | 9qEn28K1 | 1235 | new_simulation |
| 低相关多源组合 R221-09 | 88NnazGv | 1.84 | 1.16 | 0.51511370 | 0mjrkKA6 | 1235 | new_simulation |
| 低相关多源组合 R221-10 | 9qlJaxAq | 2.04 | 1.35 | 0.49550164 | LL5p1Pd9 | 1235 | new_simulation |
| 低相关多源组合 R221-11 | kqaQ1onz | 2.19 | 1.6 | 0.60453137 | RRAlLEXg | 1235 | new_simulation |
| 低相关多源组合 R221-12 | A1xkgNwl | 2.1 | 1.59 | 0.52614259 | qM7gZMdK | 1235 | new_simulation |
| 低相关多源组合 R221-13 | zqdOPGOR | 2.28 | 1.84 | 0.55894662 | A1QMGLOe | 1235 | new_simulation |
| 低相关多源组合 R221-14 | ZYar2zp3 | 1.88 | 1.39 | 0.56161991 | VkNOJr3G | 1235 | new_simulation |
| 低相关多源组合 R221-15 | xAvRPWKJ | 2.08 | 1.62 | 0.56439807 | VkNOJr3G | 1235 | new_simulation |
| 低相关多源组合 R221-16 | xAvReAVn | 2.22 | 1.6 | 0.59596480 | 58jod9gJ | 1235 | new_simulation |
| 低相关多源组合 R221-17 | gJaxRlxJ | 2.09 | 1.39 | 0.52688097 | 0mjrkKA6 | 1235 | new_simulation |
| 低相关多源组合 R221-18 | N1PAgYne | 1.59 | 1.07 | 0.60679391 | YPaQq3rA | 1235 | new_simulation |
| 低相关多源组合 R221-19 | N1PAnmp8 | 2.28 | 1.79 | 0.58275317 | mLaZ9WLp | 1235 | new_simulation |
| 低相关多源组合 R221-20 | Jj8bnEXA | 2.23 | 1.61 | 0.50627284 | 58jo5ZjJ | 1235 | new_simulation |
| 低相关多源组合 R221-21 | P05vnewW | 1.92 | 1.23 | 0.48920854 | KPmjZ9zp | 1235 | new_simulation |
| 低相关多源组合 R221-22 | KPgkn6QE | 2.27 | 1.69 | 0.63799285 | e76orVeM | 1235 | new_simulation |
| 低相关多源组合 R221-23 | 2r5Jvqab | 2.23 | 1.48 | 0.60231128 | qM7gZMdK | 1235 | new_simulation |
| 低相关多源组合 R221-24 | O0Won5Vd | 2.32 | 1.66 | 0.58097850 | qM7gZMdK | 1235 | new_simulation |
| 低相关多源组合 R221-25 | akaoNod1 | 2.09 | 1.07 | 0.54982599 | JjPZd8GW | 1235 | new_simulation |
| 低相关多源组合 R221-26 | QP0EnaQG | 2.17 | 1.55 | 0.45136639 | 0mjrkKA6 | 1235 | new_simulation |
| 低相关多源组合 R221-27 | omaVngAk | 2.23 | 1.77 | 0.57617420 | JjPZd8GW | 1235 | new_simulation |
| 低相关多源组合 R221-28 | P05vngmJ | 2.06 | 1.39 | 0.56688921 | rKdvW261 | 1235 | new_simulation |
| 低相关多源组合 R221-29 | A1xknxbg | 2.12 | 1.43 | 0.56347869 | YPxEdp9w | 1235 | new_simulation |
| 低相关多源组合 R221-30 | akaoNKrv | 2.02 | 1.49 | 0.60535745 | VkNOJr3G | 1235 | new_simulation |
| 低相关多源组合 R221-31 | 2r5JvXXP | 2.24 | 1.56 | 0.56704514 | JjPZd8GW | 1235 | new_simulation |
| 低相关多源组合 R221-32 | blavNzgp | 2.02 | 1.35 | 0.54363288 | 58jod9gJ | 1235 | new_simulation |
| 低相关多源组合 R221-33 | A1xknXEe | 1.8 | 1.22 | 0.52234075 | 58jojRr5 | 1235 | new_simulation |
| 低相关多源组合 R221-34 | P05vnLGK | 1.85 | 1.31 | 0.58734760 | j2ebOrd5 | 1235 | new_simulation |
| 低相关多源组合 R221-36 | P05vvQ2x | 1.87 | 1.36 | 0.57847034 | XgRkq30z | 1235 | new_simulation |
| 低相关多源组合 R221-37 | mLaZZpe5 | 2.09 | 1.29 | 0.60589073 | e76orVeM | 1235 | new_simulation |
| 低相关多源组合 R221-38 | LLKkkW6e | 1.88 | 1.51 | 0.56053053 | 6XApknNY | 1235 | new_simulation |
| 低相关多源组合 R221-39 | gJaxxzMg | 1.92 | 1.3 | 0.53014291 | YPxEdp9w | 1235 | new_simulation |
| 低相关多源组合 R221-40 | 9qlJJgQV | 1.96 | 1.26 | 0.59607042 | 1YjQaVYz | 1235 | new_simulation |
| 低相关多源组合 R221-41 | 1YWJJvYm | 2.04 | 1.38 | 0.55704786 | KPmjZ9zp | 1235 | new_simulation |
| 低相关多源组合 R221-42 | Jj8bbXKA | 2.13 | 1.24 | 0.58625676 | WjLv3l3o | 1235 | new_simulation |
| 低相关多源组合 R221-43 | akaooAO2 | 2.21 | 1.63 | 0.61787647 | 2rjY2YQ5 | 1235 | new_simulation |
| 低相关多源组合 R221-44 | 2r5JJajZ | 1.79 | 1.29 | 0.57764675 | 9qx1do3o | 1235 | new_simulation |
| 低相关多源组合 R221-45 | akaoonWv | 1.71 | 1.1 | 0.39605015 | j2ebOrd5 | 1235 | new_simulation |
| 低相关多源组合 R221-46 | GrmkkeXo | 1.97 | 1.28 | 0.49482701 | LL5p1Pd9 | 1235 | new_simulation |
| 低相关多源组合 R221-47 | wpoLLjOY | 2.12 | 1.58 | 0.56436953 | A1QMGLOe | 1235 | new_simulation |
| 低相关多源组合 R221-48 | 3q0zzVd0 | 2.1 | 1.48 | 0.60747477 | 2rjX88Wb | 1235 | new_simulation |
| 低相关多源组合 R221-49 | 0mPzzjQr | 1.88 | 1.18 | 0.54290242 | E5VXx9NK | 1235 | new_simulation |

最终核验时间（UTC）：2026-11-17T04:42:12.700151+00:00。独立复查 ACTIVE 集合无变化。

共核验 9700 组配对；所有配对绝对相关系数严格 < 0.7，最大值 0.6865097324，每对至少 1235 个共同日区间。

来源：49 个本次新建回测，1 个已有候选重新核验。Sharpe：1.59–2.59；Fitness：1.07–2.15。

[全部配对明细 CSV](FIFTY_LOWCORR_20261117_PAIRWISE.csv) · [完整核验证据 JSON](FIFTY_LOWCORR_20261117_VERIFICATION.json)
