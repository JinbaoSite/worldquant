# WorldQuant BRAIN Python 客户端

支持表达式回测、恢复回测查询、获取 Alpha 详情、正式提交与 ACTIVE 状态验证。
Python 3.10+，无交互输入。参考以下项目的接口模式独立实现：

- https://github.com/QuantML-Research/wq-alpha-research
- https://github.com/nutdnuy/Simulation_World_Quant_with_Python

## 项目目录

| 路径 | 内容 |
| --- | --- |
| [worldquant/](worldquant/) | BRAIN 客户端、相关性计算、组合筛选公共逻辑和报告路径 |
| [scripts/](scripts/) | 挖掘、回测、研究、提交、核验、分析和因子库生成脚本 |
| [tests/](tests/) | 本地单元测试，从项目根目录运行 `python -m unittest discover` |
| [reports/](reports/README.md) | 按主题与批次日期存放报告及配套 CSV、JSON，无批次日期的汇总位于对应主题的 `summary/` |
| [data/](data/) | Alpha 登记表、详情卡、分类证据及 `catalogs/` 下的数据集目录 |
| [docs/](docs/) | 任务说明及原始图片 |
| [archive/](archive/) | 待复核的历史中间文件 |
| `private/` | 本地运行记录、缓存及任务状态 |
| `assets/`、`_layouts/` 和根目录页面 | GitHub Pages 资源、页面模板、首页和因子库入口 |

项目命令从根目录以 `python -m 模块名` 运行。常用命令和各类脚本的位置见[脚本目录](scripts/README.md)。

## 文档导航

- [Alpha 因子库](alpha.md) 和 [研究报告目录](reports/README.md)
- [普通 Alpha 挖掘任务](docs/tasks/REGULAR_ALPHA_MINING_TASK.txt)、[普通 Alpha 提交任务](docs/tasks/REGULAR_ALPHA_SUBMISSION_TASK.txt) 和 [Super Alpha 任务](docs/tasks/SUPER_ALPHA_TASK.txt)

新增报告后运行 `python -m worldquant.report_paths` 可刷新报告目录。

## 配置

```bash
python -m pip install -r requirements.txt
```

在 CloudInk 的运行环境中注入 `WQ_BRAIN_USERNAME` 和 `WQ_BRAIN_PASSWORD`。
也可以在项目根目录的 `.env` 文件中配置这两个变量。程序自动读取该文件，已有环境变量优先，不会询问密码。`.env` 已被 Git 忽略，不要把真实凭据写入源码。
如账户要求额外验证，请完成 BRAIN 官方验证；本客户端不绕过验证。

## 使用

仅回测（示例表达式不代表有效策略）：

```bash
python -m worldquant.brain_client simulate --expression='-rank(ts_delta(close, 5))'
```

正式提交已有 Alpha：

```bash
python -m worldquant.brain_client submit YOUR_ALPHA_ID
```

回测后正式提交：

```bash
python -m worldquant.brain_client simulate --expression='-rank(ts_delta(close, 5))' --submit
```

复杂表达式可以通过 `--expression-file alpha.txt` 读取。
通过 `--settings settings.json` 覆盖设置，例如 `{"decay": 20, "neutralization": "INDUSTRY"}`。
默认 USA / TOP3000 / Delay=1 / Decay=10，字段、参数和提交资格以账户实际权限及 BRAIN 当前规则为准。

查询和恢复（不会重新发送提交请求）：

```bash
python -m worldquant.brain_client status YOUR_ALPHA_ID
python -m worldquant.brain_client resume https://api.worldquantbrain.com/simulations/YOUR_TASK_ID
python -m worldquant.brain_client wait-submit YOUR_ALPHA_ID
```

全局参数需放在子命令之前：

```bash
python -m worldquant.brain_client --timeout 900 --log private/run.jsonl submit YOUR_ALPHA_ID
```

## 行为与限制

- 创建回测后立即把进度地址和配置写入 `private/brain_events.jsonl`。
- 已有 FAIL 检查或缺少检查结果时拒绝正式提交；本地预检不替代服务端资格检查。
- 提交成功响应只表示请求被接受；持续轮询提交接口及 Alpha 状态，只有 ACTIVE 才报告成功。
- 对 429 有限重试并遵守 Retry-After；GET 的连接异常、超时和 5xx 可重试。
- POST 的网络异常和 5xx 不自动重发：服务器是否接受可能未知，应先查平台记录。
- 超时退出不取消服务器任务。使用日志中的任务地址或 Alpha ID 恢复查询。
- 不自动重新登录；认证失败会明确退出。所有请求限制超时，整个轮询阶段也有限时；在途请求可能略超阶段时限。
- 私有日志包含表达式、Alpha ID 和结果，已通过 `.gitignore` 排除。
- 核心客户端不负责自动因子生成或样本外验证；研究脚本另行提供候选调度与相关性分析。

## 验证

```bash
python -m unittest -v
```

测试使用模拟 HTTP 响应，不连接 BRAIN、不消耗回测额度。实际接口兼容性仍需账户联调。

## 首轮研究记录

[research_round.py](scripts/research/research_round.py) 定义四个候选并逐个回测，在 `data/` 为每个候选生成独立 Markdown。
平台基础回测检查通过后自动尝试正式提交；只有确认 ACTIVE 才写入成功。
原始结果与事件保存在 `private/`。名称、类别和标签是本地研究信息。

```bash
python -m scripts.research.research_round
```

该命令会实际创建回测并可能正式提交。已有 `private/<候选名>.json` 的候选会跳过。
若上次任务超时或中断，应先使用 Markdown 中的任务地址恢复查询，避免重复创建。
本轮使用 Truncation=0.01，基本面、分析师和混合候选 Decay=4，反转候选 Decay=30。

## 持续研究

[research_campaign.py](scripts/research/research_campaign.py) 读取候选 JSON，逐项保存状态、回测与 Markdown，回测通过后逐个正式提交。
成功数按不同 Alpha ID 且状态为 ACTIVE 统计，包含首轮两个成功 Alpha，不包含账户原先已有的其他 Alpha。

```bash
python -m scripts.research.research_campaign private/candidates_to50_a.json --target 100 --workers 3
```

同一时间只运行一个 campaign 进程。状态保存在 `private/campaign.json`，已完成条目不会重复创建。
达到目标后停止新建任务和新增提交，已在运行的回测会完成并记录。
提交检查默认等待 120 秒，可用 `--submission-timeout` 调整；超时条目标记为 `submission_pending`，保留已发送请求标记，后续运行在提交其他候选前只查询已有提交，不重复 POST；未确认提交预留目标名额。
提交限流时按 5、10、20、30 分钟逐步延长冷却时间，达标候选保存为 `awaiting_submission_capacity`；冷却记录在 `private/submission_gate.json`。原提交已被接受但查询限流时保持待确认，不重新发送。
断线后有任务地址的条目可以恢复；创建请求结果未知的条目不会自动重发。

[analyze_pnl.py](scripts/analysis/analyze_pnl.py) 按日期区间对齐累计 PnL 的差分，输出本地日 PnL 相关性，不能替代平台自相关检查。
在调度进程结束后运行 `python -m scripts.verification.verify_submissions --target 100`，可重新查询所有研究中成功提交的 Alpha，更新各自 Markdown，并生成[正式提交汇总](reports/submissions/summary/ALPHA_RESULTS.md)。

### 仅回测：累计 100 个达标候选

当前用户要求暂停正式提交。`private/submissions_paused` 存在时，客户端拒绝正式提交 POST。
运行 `python -u -m scripts.backtest.backtest_only --target 100` 可恢复本轮，仅调用回测与查询接口。
独立状态保存在 `private/backtest_only_state.json`，通过结果见 [回测汇总](reports/backtests/summary/BACKTEST_RESULTS.md)，每个已运行候选的实际设置、检查和结果见 `data/未提交/`、`data/已失败/` 和 `data/待回测/`。
目标是累计 100 个实际回测达标候选（含此前已验证的 50 个），不计之前已正式提交者；自相关等提交阶段检查未验证，样本内通过不代表样本外表现。

使用 `python -m scripts.verification.verify_backtests --target 100` 从平台重新核验全部通过候选，使用 `python -m scripts.catalog.organize_alphas` 重建四个目录的 `alpha.md` 索引。

### 回测通过后的本地相关性筛选

启用 `--correlation-filter` 后，相关性筛选是计入“回测通过且未提交”数量的必要条件。启动时先检查已有候选，之后每个新候选回测通过时再次筛选：

```bash
python -m scripts.backtest.backtest_only --correlation-filter --correlation-threshold 0.7 --target 100
```

只清理已有候选、不创建新回测：

```bash
python -m scripts.backtest.backtest_only --correlation-filter --filter-only --correlation-threshold 0.7
```

规则：

- 分页读取账户全部 ACTIVE Alpha；候选范围为本地 `data/未提交` 卡片及当前回测任务通过的候选，并重新查询候选状态及回测检查。
- 对累计 PnL 差分，按共同日期区间计算 Pearson。默认至少 100 个区间，可用 `--correlation-min-intervals` 调整。
- 先与全部 ACTIVE 比较。任意 **正相关系数 > 阈值** 即本地淘汰；等于阈值不淘汰，不取绝对值。
- 通过 ACTIVE 检查后，与全部本地未提交候选计算相关系数。按 Fitness 高、Sharpe 高、Returns 高、Drawdown 低、Turnover 低的顺序择优，完全相同时按 Alpha ID 排序。按优先顺序保留候选，与已经保留的更优候选冲突者淘汰；已淘汰者不会再淘汰其他候选，避免相关链导致过度删除。
- 淘汰记录保存到 `private/correlation_filter.json`，记录阈值、时间、比较对象、系数和区间数；卡片移入 `data/已失败`，标记为本地筛选失败，平台状态仍为 UNSUBMITTED。重新生成卡片也会保留该标记。
- 查询失败、PnL 缺失、共同区间不足、方差为零时停止，不把未完成筛选计为通过。可使用相同命令重试。

0.7 是本项目参考历史 SELF_CORRELATION 检查值采用的**本地预筛默认值**，不是平台提交规则的复刻，不能保证正式提交通过。PnL 使用已有缓存，缺失时才下载；ACTIVE 集合每轮重新查询。不启用此选项时沿用原回测流程，但已有本地淘汰记录仍然生效，不自动恢复。请在其他研究、提交和状态同步进程停止后执行筛选，以避免同时改写候选状态。

## 多市场因子索引

首页的市场计数包含归档记录。列表的「主列表」筛除归档，选择「全部」即可与首页计数对照。「已回测」表示有可识别的回测结果，提交状态和提交资格以单条记录的证据为准。

运行 `python -m scripts.catalog.organize_alphas` 可从详情卡、批次结果 CSV、提交日报和仓库内的快照摘要重建列表。平台 ID 相同的结果合并，尚未取得 ID 的历史详情卡按本地编号保留。配对相关性表中的对照 ID 不单独作为研究成果。多市场详情页列出对应的研究批次或文件名。

拥有本地运行档案时，可先运行 `python -m scripts.catalog.research_inventory` 更新 `data/research_snapshots.csv`。该步骤只提取市场、股票池、Delay、分类、检查结果和绩效等列表字段。仅在已有公开清单提供表达式时，多市场详情页才展示表达式。

列表的「BRAIN 数据类别」采用 BRAIN 数据目录里的类别名称。单数据集 Alpha 优先按已确认的数据集 ID 查询目录。其余因子按表达式中能与同市场字段目录匹配的输入字段归类，可同时属于多个类别。缺少证据时显示「未核验」，Other 专指平台分类 Other。更新本地字段或回测快照后，运行 `python -m scripts.catalog.brain_categories` 刷新分类依据，再运行 `python -m scripts.catalog.organize_alphas` 生成索引。
