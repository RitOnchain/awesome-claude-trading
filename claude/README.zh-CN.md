# 🤖 用 Claude 做交易

如何把 Claude（聊天）和 Claude Code（智能编码 Agent）当作你的**导师**、**研究助手**、**量化开发者**和**严格的風控经理**，安全地使用。

| 页面 | 内容 |
|---|---|
| [🚀 入门](getting-started.zh-CN.md) | Claude 与 Claude Code 的区别、安装、第一次会话、项目搭建 |
| [💬 100 条可复制提示词](prompts.zh-CN.md) | 学习、研究、编程、回测、风险、复盘，每条一键使用 |
| [🔁 研究工作流](workflows.zh-CN.md) | 想法 → 规格 → 回测 → 前向滚动 → 怀疑者 → 模拟盘 → 实盘 |
| [🧩 MCP 服务器、技能与 Agent](mcp-skills-agents.zh-CN.md) | 最好的数据、券商与研究工具，精选自 [quants.md](https://quants.md) |
| [🛡️ 安全护栏](guardrails.zh-CN.md) | 在*你*明确放行前，让 Claude 始终停留在模拟盘 |
| [📄 CLAUDE.md 模板](templates/CLAUDE.zh-CN.md) | 可直接放进交易研究仓库的项目说明 |

## Claude 擅长什么（以及不擅长什么）

| ✅ 很擅长 | ⚠️ 要小心 | ❌ 不要 |
|---|---|---|
| 按你的水平解释概念、给你出题 | 它凭记忆说出的数字：用代码或数据核实 | 在没有护栏时让它下真实订单 |
| 把论文和想法变成精确规则 | 市场「预测」：它没有水晶球 | 未经复看就把它产出的回测当真 |
| 编写、调试、审查回测代码 | 最近发生的事：用联网搜索或数据工具 | 把 API 密钥粘进聊天 |
| 扮演敌意的评审者挑你结果的刺 | 过度自信的策略结论，主动让它反驳自己 | 因为代码「看着对」就跳过模拟盘 |
| 搭建看板、日志、报告 | | |

## 本仓库已为 Claude 准备好

- **每一页**都有 **Ask Claude** 按钮，点击即打开 claude.ai 并带上现成提示词。
- **在 Claude Code 中打开本仓库**，即可获得自定义斜杠命令：

| 命令 | 作用 |
|---|---|
| `/learn` | 私人导师：评估你的水平，带你走完学习地图 |
| `/explain <strategy>` | 用简单方式讲清任意策略页，配一个数值例子和小测验 |
| `/backtest <idea>` | 把想法变成规格，并用 `code/qtlib.py` 做一次诚实的回测 |
| `/quiz <topic>` | 任意主题的面试式测验，一次一题 |
| `/critique <file>` | 对回测或策略做严格的量化评审 |

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20CLAUDE.md%20and%20claude%2FREADME.md%2C%20then%20run%20%2Flearn%20with%20me.%20Start%20by%20asking%20my%20current%20level%20in%20maths%2C%20coding%20and%20markets%2C%20one%20question%20at%20a%20time.&repo=RitOnchain%2Fawesome-claude-trading)

## 更进一步

- **[The Claude Quant Playbook](https://hft.md/claude-quant/)**：电子书：118 页、一个经过测试的 Python 项目、150 条提示词、3 个 Claude 技能和一本交易日志
- **[1,569 条 AI 交易提示词](https://hft.md/prompts/)**：收录于 hft.md，附许可证与资金风险标签
- **[quants.md](https://quants.md)**：面向交易者的全套 Claude Code 组件，按只读 / 模拟优先 / 可实盘 标注

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
