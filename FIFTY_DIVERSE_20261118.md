# 回测通过、与全部 ACTIVE 低相关且按 Sharpe 去重的 50 个 Alpha

当前保留：50 / 50；ACTIVE：194；本轮比较的当前回测通过未提交候选：632；最终核验：完成。

口径：同期累计 PnL 的日变化，完整共同区间 Pearson 绝对相关系数，每对至少 100 个区间。与全部 ACTIVE 必须严格 < 0.7；保留候选之间必须 ≤ 0.7。

先排除 ACTIVE 相关性不达标者，再将已有和新回测通过者合并，按 Sharpe 降序择优；相关性 > 0.7 的冲突者保留 Sharpe 更高者。Sharpe 相同按 Fitness 高、Alpha ID 小排序。已淘汰者不再淘汰其他候选，避免相关链过度删除。

基础回测要求平台六项基础检查 PASS、Sharpe ≥ 1.25、Fitness ≥ 1，无其他 FAIL/ERROR，仅允许提交自相关待定。仅回测与查询，未正式提交；本地相关性不替代平台提交检查，未作样本外验证。

[完整候选 CSV](FIFTY_DIVERSE_20261118.csv)

| 名称 | Alpha ID | Sharpe | Fitness | 最大 ACTIVE 绝对相关 | 最大保留候选绝对相关 | 来源 |
|---|---|---|---|---|---|---|
| 低相关多源组合 R221-01 | e7aLdmON | 2.59 | 2.08 | 0.65991125 | 0.57826644 | existing_reverified |
| 低相关多源组合 R230-06 | lealX9E8 | 2.56 | 2.24 | 0.61078239 | 0.54757779 | new_simulation |
| 低相关多源组合 R221-04 | A1xkgqbw | 2.51 | 2.15 | 0.59978187 | 0.60858244 | existing_reverified |
| 低相关多源组合 R230-02 | zqdmp8A1 | 2.5 | 1.73 | 0.68081472 | 0.53189012 | new_simulation |
| 低相关多源组合 R221-07 | 78YJadex | 2.44 | 1.69 | 0.61701181 | 0.59058961 | existing_reverified |
| 低相关多源组合 R220-07 | RRedkO70 | 2.42 | 1.65 | 0.55095040 | 0.60151158 | existing_reverified |
| 低相关多源组合 R230-19 | npa2bg8d | 2.41 | 2.01 | 0.69828103 | 0.64169836 | new_simulation |
| 低相关多源组合 R230-05 | e7a0RNqN | 2.4 | 1.76 | 0.53660185 | 0.42386644 | new_simulation |
| 低相关多源组合 R230-15 | qM7lZeN1 | 2.38 | 1.87 | 0.58043016 | 0.48928834 | new_simulation |
| 低相关多源组合 R221-06 | 1YWJan0X | 2.37 | 1.91 | 0.59394725 | 0.57367744 | existing_reverified |
| 低相关多源组合 R230-16 | A1xPdaRw | 2.35 | 1.92 | 0.60160523 | 0.63605524 | new_simulation |
| 低相关多源组合 R230-03 | YPa0qb86 | 2.34 | 1.77 | 0.59010158 | 0.65166303 | new_simulation |
| 低相关多源组合 R230-07 | vRAlgodQ | 2.34 | 1.74 | 0.58497012 | 0.49457400 | new_simulation |
| 低相关多源组合 R221-02 | KPgkXeqk | 2.34 | 1.67 | 0.54127464 | 0.56394081 | existing_reverified |
| 低相关多源组合 R230-17 | vRAlVJ6w | 2.32 | 1.29 | 0.60459631 | 0.63856719 | new_simulation |
| 低相关多源组合 R230-10 | 1YWd5ebQ | 2.3 | 1.97 | 0.60917483 | 0.64169836 | new_simulation |
| 低相关多源组合 R221-13 | zqdOPGOR | 2.28 | 1.84 | 0.55894662 | 0.62787223 | existing_reverified |
| 低相关多源组合 R221-19 | N1PAnmp8 | 2.28 | 1.79 | 0.58275317 | 0.67059295 | existing_reverified |
| 低相关多源组合 R230-01 | E5QEJvv0 | 2.28 | 1.38 | 0.58108815 | 0.50513602 | new_simulation |
| 低相关多源组合 R221-22 | KPgkn6QE | 2.27 | 1.69 | 0.63799285 | 0.64458607 | existing_reverified |
| 低相关多源组合 R221-31 | 2r5JvXXP | 2.24 | 1.56 | 0.56704514 | 0.56172353 | existing_reverified |
| 低相关多源组合 R230-08 | lealXYr5 | 2.24 | 1.56 | 0.53792322 | 0.43201077 | new_simulation |
| 低相关多源组合 R221-27 | omaVngAk | 2.23 | 1.77 | 0.57617420 | 0.55801907 | existing_reverified |
| 低相关多源组合 R221-16 | xAvReAVn | 2.22 | 1.6 | 0.59596480 | 0.53182624 | existing_reverified |
| 低相关多源组合 R230-14 | 6XM9bxK5 | 2.19 | 1.76 | 0.55543912 | 0.57567697 | new_simulation |
| 低相关多源组合 R221-11 | kqaQ1onz | 2.19 | 1.6 | 0.60453137 | 0.51138548 | existing_reverified |
| 低相关多源组合 R230-09 | wpolgdLQ | 2.18 | 1.56 | 0.58117754 | 0.53182624 | new_simulation |
| 低相关多源组合 R221-26 | QP0EnaQG | 2.17 | 1.55 | 0.45136639 | 0.55916003 | existing_reverified |
| 低相关多源组合 R230-18 | QP0VdQYQ | 2.16 | 1.73 | 0.66517624 | 0.50877760 | new_simulation |
| 低相关多源组合 R230-21 | O0WZv87Y | 2.14 | 1.63 | 0.60555655 | 0.66770416 | new_simulation |
| 低相关多源组合 R221-42 | Jj8bbXKA | 2.13 | 1.24 | 0.58625676 | 0.57826644 | existing_reverified |
| 低相关多源组合 R221-47 | wpoLLjOY | 2.12 | 1.58 | 0.56436953 | 0.53140983 | existing_reverified |
| 低相关多源组合 R221-29 | A1xknxbg | 2.12 | 1.43 | 0.56347869 | 0.66770416 | existing_reverified |
| 低相关多源组合 R221-12 | A1xkgNwl | 2.1 | 1.59 | 0.52614259 | 0.63605524 | existing_reverified |
| 低相关多源组合 R230-24 | wpolVWzp | 2.1 | 1.5 | 0.61627432 | 0.54305822 | new_simulation |
| 低相关多源组合 R221-48 | 3q0zzVd0 | 2.1 | 1.48 | 0.60747477 | 0.59633149 | existing_reverified |
| 低相关多源组合 R221-17 | gJaxRlxJ | 2.09 | 1.39 | 0.52688097 | 0.62787223 | existing_reverified |
| 低相关多源组合 R221-25 | akaoNod1 | 2.09 | 1.07 | 0.54982599 | 0.63856719 | existing_reverified |
| 低相关多源组合 R221-15 | xAvRPWKJ | 2.08 | 1.62 | 0.56439807 | 0.64101664 | existing_reverified |
| 低相关多源组合 R230-20 | E5QEAEP0 | 2.07 | 1.36 | 0.58945115 | 0.52259754 | new_simulation |
| 低相关多源组合 R230-26 | RRe8LOqo | 2.05 | 1.15 | 0.63409152 | 0.60858244 | new_simulation |
| 低相关多源组合 R230-13 | akan3vM9 | 2.03 | 1.05 | 0.59416365 | 0.64458607 | new_simulation |
| 低相关多源组合 R221-30 | akaoNKrv | 2.02 | 1.49 | 0.60535745 | 0.59633149 | existing_reverified |
| diversified_sources_r202_01 | gJe1qjNl | 1.99 | 1.3 | 0.68650973 | 0.57483095 | existing_reverified |
| 低相关多源组合 R221-38 | LLKkkW6e | 1.88 | 1.51 | 0.56053053 | 0.46135493 | existing_reverified |
| 低相关多源组合 R221-14 | ZYar2zp3 | 1.88 | 1.39 | 0.56161991 | 0.67059295 | existing_reverified |
| 低相关多源组合 R221-49 | 0mPzzjQr | 1.88 | 1.18 | 0.54290242 | 0.65166303 | existing_reverified |
| 低相关多源组合 R221-34 | P05vnLGK | 1.85 | 1.31 | 0.58734760 | 0.62948099 | existing_reverified |
| 低相关多源组合 R221-33 | A1xknXEe | 1.8 | 1.22 | 0.52234075 | 0.64101664 | existing_reverified |
| 低相关多源组合 R230-12 | vRAlV8l3 | 1.77 | 1.06 | 0.54554720 | 0.52537332 | new_simulation |

最终核验时间（UTC）：2026-11-18T01:41:22.163277+00:00。独立审计已重新计算全部交付配对，并确认 ACTIVE 集合、当前回测通过候选集合及 Sharpe 排序均未变化。

最终范围：194 个 ACTIVE、632 个当前回测通过候选。交付 50 个中，21 个为本次新回测、29 个为已有候选复核。

与 ACTIVE 共 9700 组配对，最大绝对相关系数 0.6982810291 < 0.7；候选内部 1,225 组配对，最大绝对相关系数 0.6705929534 ≤ 0.7。每对至少 1235 个共同日区间。

Sharpe：1.77–2.59；Fitness：1.05–2.24。

[全部交付配对 CSV](FIFTY_DIVERSE_20261118_PAIRWISE.csv) · [全池淘汰与保留决策 CSV](FIFTY_DIVERSE_20261118_DECISIONS.csv) · [完整核验证据 JSON](FIFTY_DIVERSE_20261118_VERIFICATION.json)
