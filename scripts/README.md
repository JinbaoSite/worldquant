# Python 脚本目录

从项目根目录运行模块。各次研究的原始运行程序位于对应的 `private/<批次>/`，沿用该批次的本地状态和数据路径。

| 用途 | 目录 | 主要模块 |
| --- | --- | --- |
| 更新因子库与数据类别 | [catalog/](catalog/) | `organize_alphas`、`brain_categories`、`research_inventory` |
| 构造和挖掘候选 | [mining/](mining/) | `construct_diverse50`、`mine_diverse_fifty`、`survey_diverse50` |
| 执行回测 | [backtest/](backtest/) | `backtest_only`、`super_alpha_simulate` |
| 管理研究批次 | [research/](research/) | `research_round`、`research_campaign` |
| 管理提交 | [submission/](submission/) | `submit_existing_batch`、`submit_until_ten` |
| 复核结果 | [verification/](verification/) | `verify_backtests`、`verify_submissions` |
| 分析盈亏和相关性 | [analysis/](analysis/) | `analyze_pnl`、`cache_active_pnl` |

## 常用命令

```bash
# 重建 Alpha 索引和网站数据
python -m scripts.catalog.organize_alphas

# 查看 BRAIN 客户端命令
python -m worldquant.brain_client --help

# 刷新报告目录
python -m worldquant.report_paths

# 运行本地单元测试
python -m unittest discover
```

## 已提交 Alpha 详情

因子库和历史详情链接共用同一份展示数据。更新登记表时，将新增 ACTIVE 因子的 BRAIN 记录和对应的中文说明分别保存为以 Alpha ID 为键的本地 JSON。原始响应保留在 `private/`。下面的命令只提取详情页所需字段，保留之前已整理的记录。

```bash
python -m scripts.catalog.submitted_details private/active.json private/descriptions.json
python -m scripts.catalog.organize_alphas
python -m unittest tests.test_submitted_catalog
```

普通 Alpha 需要 Regular 代码，Super Alpha 同时需要 Selection 和 Combo 代码。生成时会检查描述、提交时间、参数及样本内指标。参考资料中的行号对应 `data/submitted_details.json` 内每行一条的记录，更新该文件后请重建索引。

因子库列表与下载清单按 ID 读取本地 `data/alphas.json` 中匹配的 ACTIVE 摘要。生成器将公开清单中的匹配项保存到 `data/submitted_summary.json`，供 GitHub 仓库独立重建。下载 CSV 沿用摘要字段名，`收益率` 为 BRAIN 的收益率，`Returns` 为回撤。
