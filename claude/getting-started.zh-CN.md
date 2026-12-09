<sub>[Claude 交易](README.zh-CN.md) · [English](getting-started.md)</sub>

# 🚀 用 Claude 做交易：入门

## Claude 与 Claude Code

| | **Claude**（claude.ai、桌面、移动端） | **Claude Code**（终端、桌面、网页） |
|---|---|---|
| 最适合 | 学习、讲解、规划、快速分析 | 在项目里编写和运行代码 |
| 读取你的文件 | 你上传的附件 | 你的整个仓库 |
| 运行代码 | 在其沙箱中做分析 | 在你的机器/云环境上，经你许可 |
| 连接工具 | Connectors | MCP 服务器、技能、钩子、子代理、斜杠命令 |
| 在本仓库中 | **Ask Claude** 按钮 | **Open in Claude Code** 按钮 + `/learn` `/explain` `/backtest` `/quiz` `/critique` |

## 第 1 步：用 Claude 学习（2 分钟）

点击本仓库中任意 **Ask Claude** 按钮。它会打开一个新聊天并预填好提示词。读一读，按你的情况修改，然后发送。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=You%20are%20my%20quant%20trading%20tutor.%20Before%20teaching%20anything%2C%20ask%20me%203%20questions%20one%20at%20a%20time%20about%20my%20background.%20Then%20explain%20what%20systematic%20trading%20is%20using%20an%20example%20from%20the%20market%20I%20care%20most%20about%2C%20and%20end%20with%20a%205-question%20quiz.)

## 第 2 步：安装 Claude Code

按照 **[Claude Code 官方文档](https://code.claude.com/docs)** 操作（安装、要求和认证方式会随时间变化，务必以官方页面为准）。你也可以在网页和 Claude 桌面应用中使用 Claude Code。

## 第 3 步：打开本仓库

```bash
git clone https://github.com/RitOnchain/awesome-claude-trading
cd awesome-claude-trading
pip install -r code/requirements.txt
claude
```

然后输入 `/learn`。Claude 会读取 [CLAUDE.md](../CLAUDE.zh-CN.md)，其中要求它充当你的导师并遵守诚实回测规则。

或者跳过安装、直接用云端：

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20CLAUDE.md%2C%20README.md%20and%20learning-map%2FREADME.md.%20Act%20as%20my%20tutor%20and%20run%20the%20%2Flearn%20flow%3A%20ask%20my%20level%20one%20question%20at%20a%20time%2C%20then%20start%20Stage%201%20with%20me.&repo=RitOnchain%2Fawesome-claude-trading)

## 第 4 步：开启你自己的研究项目

1. 为你的策略研究新建一个文件夹。
2. 把 **[CLAUDE.md 模板](templates/CLAUDE.zh-CN.md)** 复制进去。它设定了 Claude 要遵守的研究规则（无前视、计入成本、留出集、只做模拟盘）。
3. 复制 `code/qtlib.py` 进去，或让 Claude 构建你自己的引擎。
4. 在连接任何券商**之前**加上护栏：[guardrails](guardrails.zh-CN.md)。
5. 加入数据工具：[MCP 服务器、技能与代理](mcp-skills-agents.zh-CN.md)。

## 第 5 步：使用工作流

遵循[研究工作流](workflows.zh-CN.md)：想法 → 规格 → 回测 → walk-forward → 怀疑者审查 → 模拟盘。

## 效果显著的技巧

- **先要计划。** 「写代码前，先写出计划并等我确认。」
- **让它自我测试。** 「运行脚本并给我看输出」，而不是「写个脚本」。
- **让它提出反驳。** 「这个策略不奏效的最有力理由是什么？」
- **维护一份规格文件。** 规则写在文件里、能被反复读取时，Claude 表现更好。
- **绝不粘贴密钥。** 使用环境变量 / `.env` 文件，以及 [api-key-leak-guard 钩子](https://quants.md/hooks/api-key-leak-guard/)。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
