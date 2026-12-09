<div align="center">

<a href="https://github.com/RitOnchain/awesome-claude-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome Claude Trading：以 Claude 为导师、程序员和风控，从零学习量化交易" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-claude-trading)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&logo=github&color=D97757)](https://github.com/RitOnchain/awesome-claude-trading/stargazers)
[![Strategies](https://img.shields.io/badge/strategies-44-D97757?style=flat-square)](strategies/README.zh-CN.md)
[![Backtests](https://img.shields.io/badge/runnable_backtests-13-D97757?style=flat-square&logo=python&logoColor=white)](code/README.zh-CN.md)
[![Prompts](https://img.shields.io/badge/Claude_prompts-100-D97757?style=flat-square&logo=claude&logoColor=white)](claude/prompts.zh-CN.md)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🗺️ 学习地图](learning-map/README.zh-CN.md)** &nbsp;·&nbsp;
**[📈 策略库](strategies/README.zh-CN.md)** &nbsp;·&nbsp;
**[🧪 代码](code/README.zh-CN.md)** &nbsp;·&nbsp;
**[🤖 Claude](claude/README.zh-CN.md)** &nbsp;·&nbsp;
**[🧯 回测](backtesting/README.zh-CN.md)** &nbsp;·&nbsp;
**[🪙 链上](onchain/README.zh-CN.md)** &nbsp;·&nbsp;
**[🎯 面试](interview-prep/README.zh-CN.md)**

<sub>⭐ 如果这个仓库对你有帮助，请点 Star 让更多人找到它，并在 <a href="https://x.com/RitOnchain">@RitOnchain</a> 关注——几乎每天更新一个免费资源。</sub>

</div>

---

## ⚡ 这是什么？

一门免费、开源的**课程 + 工具包**，带你从「什么是夏普比率？」一路走到能设计、测试并安全运行系统化交易策略，**全程都在 GitHub 里完成**，每一页都有一键可用的 **Claude**。

- 🗺️ **一张学习地图**：7 个阶段、30 天计划和检查点，让你始终知道下一步该学什么
- 📈 **44 个策略**：取自已发表的研究，用大白话重写：想法 → 为什么 → 规则 → 如何失效 → 原始论文
- 🧪 **13 个可运行的 Python 回测**：无前视偏差、计入真实成本、保留样本外数据（甚至可离线运行）
- 🤖 **用 Claude 做交易**：提示词、工作流、Claude Code 配置、MCP 服务器、技能、Agent 与安全护栏
- 🧯 **诚实的回测与风控**：防止自我欺骗、防止爆仓的那些关键
- 🪙 **链上与加密量化**：资金费率、基差、AMM、MEV、预测市场
- 📘 **在交互式 3D 中讲数学**（见 **[hft.md](https://hft.md)**），在你需要的地方精准链接

> [!TIP]
> 每个 **Ask Claude** 按钮都会打开 [claude.ai](https://claude.ai) 并带上现成的提示词：读一读、按需修改、回车即可。每个 **Open in Claude Code** 按钮都会在 Claude Code 中打开本仓库，并预填任务。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20just%20found%20the%20GitHub%20repo%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%20.%20Read%20its%20README%20and%20learning%20map%2C%20then%20ask%20me%204%20quick%20questions%20%28my%20maths%20level%2C%20coding%20level%2C%20markets%20I%20care%20about%2C%20hours%20per%20week%29%20one%20at%20a%20time.%20Based%20on%20my%20answers%2C%20build%20me%20a%20personalised%20week-by-week%20learning%20plan%20that%20links%20to%20the%20exact%20pages%20of%20the%20repo%20and%20to%20hft.md%20lessons.)

---

## 🧭 从这里开始：选择你的路径

| 我是…… | 从这里开始 | 然后 |
|---|---|---|
| 🌱 **纯新手** | [学习地图 → 阶段 0](learning-map/README.md#stage-0--orientation-day-1) | [30 天计划](learning-map/30-day-plan.zh-CN.md) |
| 🧑‍💻 **会编程、但不懂市场** | [基础](foundations/README.zh-CN.md) | [跑通第一个回测](code/README.zh-CN.md) |
| 📊 **懂交易、但不懂量化** | [策略库](strategies/README.zh-CN.md) | [回测陷阱](backtesting/pitfalls.zh-CN.md) |
| 🤖 **为 Claude + 交易而来** | [用 Claude 做交易](claude/README.zh-CN.md) | [Claude Code 配置](claude/getting-started.zh-CN.md) |
| 🎯 **准备量化面试** | [面试准备](interview-prep/README.zh-CN.md) | [hft.md 题库](https://hft.md/questions/) |
| 🪙 **加密 / 链上玩家** | [链上量化](onchain/README.zh-CN.md) | [加密策略](strategies/crypto/README.zh-CN.md) |

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20README.md%20and%20learning-map%2FREADME.md.%20Then%20run%20python%20code%2Fstrategies%2Ftime_series_momentum.py%20--synthetic%20and%20walk%20me%20through%20what%20the%20code%20does%20line%20by%20line%2C%20as%20my%20personal%20quant%20tutor.%20Keep%20explanations%20short%20and%20ask%20me%20a%20question%20after%20each%20step.&repo=RitOnchain%2Fawesome-claude-trading)

<sub>☝️ 在 Claude Code 中打开整个仓库并附带导师提示词。Claude 可以阅读每一页、运行每一个脚本。</sub>

---

## 🗺️ 地图

```mermaid
flowchart LR
    A[0 · 入门] --> B[1 · 数学<br/>概率与统计]
    B --> C[2 · 市场<br/>与数据]
    C --> D[3 · 策略<br/>44 个想法]
    D --> E[4 · 回测<br/>不自欺]
    E --> F[5 · 风险与<br/>仓位管理]
    F --> G[6 · Claude Code<br/>研究台]
    G --> H[7 · 模拟 → 实盘<br/>带护栏]
    B -.-> I[🎯 面试准备]
    D -.-> J[🪙 链上量化]
```

完整细节、检查点与链接：**[🗺️ learning-map/README.md](learning-map/README.zh-CN.md)**

---

## 📚 仓库全部内容

### 🗺️ 学习
- [学习地图](learning-map/README.zh-CN.md)：7 个阶段，学什么、去哪儿学、怎样才算学会
- [30 天计划](learning-map/30-day-plan.zh-CN.md)：每天专注一小时
- [基础](foundations/README.zh-CN.md)：[概率](foundations/probability.zh-CN.md) · [统计](foundations/statistics.zh-CN.md) · [时间序列](foundations/time-series.zh-CN.md) · [机器学习](foundations/machine-learning.zh-CN.md) · [期权数学](foundations/options-math.zh-CN.md)
- [术语表](glossary.zh-CN.md)：90+ 个用大白话解释的术语，每个都链接到它在 hft.md 上的公式

### 📈 策略（[完整库](strategies/README.zh-CN.md)）
| | | |
|---|---|---|
| [📊 股票](strategies/equities/README.zh-CN.md)（20） | [🌍 多资产](strategies/multi-asset/README.zh-CN.md)（7） | [🛢️ 商品](strategies/commodities/README.zh-CN.md)（3） |
| [💱 外汇](strategies/currencies/README.zh-CN.md)（4） | [🎢 期权与波动率](strategies/options-volatility/README.zh-CN.md)（3） | [🪙 加密](strategies/crypto/README.zh-CN.md)（3） |
| [⚡ 市场微观结构 & 高频](strategies/market-microstructure/README.zh-CN.md)（4） | [🧪 可运行代码](code/README.zh-CN.md)（13） | |

### 🧯 别骗自己
- [回测](backtesting/README.zh-CN.md)：[12 个陷阱](backtesting/pitfalls.zh-CN.md) · [真正重要的指标](backtesting/metrics.zh-CN.md) · [起飞前检查清单](backtesting/checklist.zh-CN.md)
- [风险](risk/README.zh-CN.md)：[仓位管理](risk/position-sizing.zh-CN.md) · [凯利公式](risk/kelly.zh-CN.md) · [回撤与崩盘](risk/drawdowns-and-crashes.zh-CN.md)

### 🤖 用 Claude 做交易
- [总览](claude/README.zh-CN.md) · [Claude Code 入门](claude/getting-started.zh-CN.md) · [100 条可复制提示词](claude/prompts.zh-CN.md)
- [研究工作流](claude/workflows.zh-CN.md)：想法 → 规格 → 回测 → 前向滚动 → 模拟 → 实盘
- [MCP 服务器、技能与 Agent](claude/mcp-skills-agents.zh-CN.md) · [安全护栏](claude/guardrails.zh-CN.md) · [CLAUDE.md 模板](claude/templates/CLAUDE.zh-CN.md)
- 在 Claude Code 中打开本仓库时内置的斜杠命令：`/learn` `/explain` `/backtest` `/quiz` `/critique`

### 🪙 链上与加密
- [链上量化总览](onchain/README.zh-CN.md) · [DeFi 与 AMM](onchain/defi-and-amms.zh-CN.md) · [链上数据](onchain/onchain-data.zh-CN.md) · [预测市场](onchain/prediction-markets.zh-CN.md)

### 🧰 工具与资源
- [开源库](tools/README.zh-CN.md) · [数据源](tools/data-sources.zh-CN.md) · [券商与 API](tools/brokers-and-apis.zh-CN.md) · [付费终端的免费替代品](tools/free-alternatives.zh-CN.md)
- [书籍](learn/books.zh-CN.md) · [课程与视频](learn/courses-and-videos.zh-CN.md) · [博客、Newsletter 与播客](learn/blogs-and-podcasts.zh-CN.md)
- [🎯 量化面试准备](interview-prep/README.zh-CN.md)

---

## 🌐 配套站点

| | 是什么 | 推荐页面 |
|---|---|---|
| **[hft.md](https://hft.md)** | 交互式 3D 量化金融：概率 → 高频交易，21 节课、94 个公式、面试题库 | [课程](https://hft.md/learn/) · [公式](https://hft.md/formulas/) · [题库](https://hft.md/questions/) · [量化书架（216 本书）](https://hft.md/quant-books/) · [Quant Tube](https://hft.md/quant-tube/) · [1,569 条 AI 交易提示词](https://hft.md/prompts/) |
| **[quants.md](https://quants.md)** | 面向交易者的 Claude Code 组件库：MCP 服务器、技能、Agent、Hooks、命令，每一项都标注是否能动用真实资金 | [MCP 服务器](https://quants.md/mcps/) · [技能](https://quants.md/skills/) · [Agent](https://quants.md/agents/) · [Hooks](https://quants.md/hooks/) · [起步组合](https://quants.md/collections/) · [券商](https://quants.md/brokers/) |
| **[The Claude Quant Playbook](https://hft.md/claude-quant/)** | 电子书 + 代码：用 Claude 构建、测试并运行交易系统。118 页、一个经过测试的 Python 项目、150 条提示词、3 个 Claude 技能、一本交易日志 | [获取](https://hft.md/claude-quant/) |

> [!TIP]
> **觉得有用？** 我几乎每天都会在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

## 🙌 参与贡献

发现了好的论文、工具或错误？见 [CONTRIBUTING.md](CONTRIBUTING.zh-CN.md)。非常欢迎添加策略页、修正事实或补充可运行示例的 PR。

## ⭐ 支持

如果它帮到了你，请**给仓库点 Star**（能帮更多人找到它），并在 **𝕏 上[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**，几乎每天一个免费资源。

## ⚖️ 许可与免责声明

代码：MIT。文字内容：CC BY 4.0。可以分享、二次创作，只需注明 **@RitOnchain** 并附上回链。见 [LICENSE](LICENSE) 与 [DISCLAIMER.md](DISCLAIMER.zh-CN.md)。**这里的一切都不构成投资建议。** 交易有亏损风险，请先模拟盘。

<sub>非官方社区项目，与 Anthropic 无隶属或背书关系。Claude 及 Claude 标志是 Anthropic, PBC 的商标。</sub>

---

<div align="center">

**[🗺️ 学习地图](learning-map/README.zh-CN.md)** · **[🏠 首页](README.zh-CN.md)** · **[📈 策略](strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
