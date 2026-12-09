<sub>[Claude 交易](README.zh-CN.md) · [English](guardrails.md)</sub>

# 🛡️ 护栏：在你发话之前，让 Claude 只做模拟盘

连接券商的 AI 代理很强大，也可能迅速犯下昂贵的错误。在连接任何能下单的工具**之前**，先设好护栏。

## 原则

1. **先只读。** 从只有数据的 MCP 服务器开始，之后再加交易工具。
2. **默认模拟。** 实盘交易应当需要一个刻意的、明确的开关。
3. **硬限制写在代码里，不是提示词里。** 提示词可能被忽略或误解；阻止下单的钩子不会。
4. **每次券商调用前先询问。** 至少在你信任这套配置之前如此。
5. **记录一切。** Claude 发出的每一个订单、券商的每一次回复，都以只追加方式记录。
6. **代码或聊天里不放密钥。** 使用环境变量。
7. **独立账户。** 如果转实盘，用一个专用的小余额子账户，API key 不给提币权限。

## 现成的护栏（quants.md 原创）

| 组件 | 作用 |
|---|---|
| [paper-only-guard](https://quants.md/hooks/paper-only-guard/) | 阻止所有下单 MCP 工具，除非你用明确的实盘标志启动 Claude Code |
| [max-order-size](https://quants.md/hooks/max-order-size/) | 阻止任何超过你设定名义上限的单笔订单 |
| [market-hours-guard](https://quants.md/hooks/market-hours-guard/) | 在你交易所的正常交易时段之外不下单 |
| [api-key-leak-guard](https://quants.md/hooks/api-key-leak-guard/) | 阻止券商/交易所/钱包密钥被写进代码或命令 |
| [trade-audit-log](https://quants.md/hooks/trade-audit-log/) | 把每个订单和券商回复追加到日志文件 |
| [lookahead-bias-check](https://quants.md/hooks/lookahead-bias-check/) | 标出可能把未来信息泄漏进回测的代码行 |
| [broker-ask-first](https://quants.md/settings/broker-ask-first/) | Claude 每次调用券商/交易所 MCP 前必须先询问 |
| [quant-sandbox](https://quants.md/settings/quant-sandbox/) | 研究默认配置：允许安全命令，禁用密钥相关和破坏性命令 |
| [trading-guardrails](https://quants.md/settings/trading-guardrails/) | 上述所有钩子在一个配置文件里接好 |
| [pre-trade-checker 代理](https://quants.md/agents/pre-trade-checker/) | 对规格、仓位、止损、单日亏损、模拟 vs 实盘做最终 GO / NO-GO 检查 |

一站式配置：quants.md 上的 **[Safe start stack](https://quants.md/collections/#safe-start)**。

## 搞清楚一个工具能拿你的钱做什么

quants.md 给每个资源打上 **Read-only（只读）**、**Paper first（模拟优先）** 或 **Can trade live（可实盘交易）** 标签。安装任何东西前先看标签，并阅读其源码。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20about%20to%20connect%20Claude%20Code%20to%20a%20broker%20through%20an%20MCP%20server.%20Give%20me%20a%20security%20checklist%3A%20API%20key%20scopes%2C%20withdrawal%20permissions%2C%20IP%20allow-listing%2C%20sub-accounts%2C%20paper%20vs%20live%20endpoints%2C%20hooks%20that%20block%20orders%2C%20logging%2C%20and%20what%20to%20test%20before%20enabling%20live%20trading.%20Then%20list%20the%205%20most%20likely%20ways%20an%20AI%20agent%20could%20lose%20me%20money%20and%20the%20guardrail%20for%20each.)

> [!WARNING]
> 没有哪种护栏是完美的。绝不要把承受不起损失的账户连到自主代理上。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
