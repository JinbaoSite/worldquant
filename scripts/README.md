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
