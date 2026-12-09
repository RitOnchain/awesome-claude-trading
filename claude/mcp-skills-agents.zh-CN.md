<sub>[Claude 交易](README.zh-CN.md) · [English](mcp-skills-agents.md)</sub>

# 🧩 用于交易的 MCP 服务器、技能与代理

Claude Code 通过 **MCP 服务器**（实时数据和券商连接）、**技能**（打包好的专业知识）、**子代理**（专家审查者）、**钩子**（每个动作都会运行的代码）和**斜杠命令**获得超能力。这一页是一份简短的入门包。完整、持续更新的目录（**100+ MCP 服务器、59 个技能、55 个代理**，每个都按它能对你的钱做什么打了标签）在 **[quants.md](https://quants.md)**。

**资金标签：** 🟢 只读 · 🟡 模拟优先 · 🔴 可实盘交易

> [!IMPORTANT]
> 在安装任何标为 🔴 的东西**之前**，先装好[护栏](guardrails.zh-CN.md)。

---

## 📡 数据（从这里开始：全部只读）

| 工具 | 你能得到什么 | 标签 |
|---|---|---|
| [Alpha Vantage MCP](https://quants.md/mcps/alpha-vantage-mcp/) | 股票、含希腊字母的期权、基本面、外汇、加密、指标、宏观；免费密钥 | 🟢 |
| [Financial Datasets MCP](https://quants.md/mcps/financial-datasets-mcp-server/) | 3 万+ 股票的代码、财报和申报文件 | 🟢 |
| [Massive（原 Polygon）MCP](https://quants.md/mcps/mcp-massive/) | 股票、期权、外汇、加密、期货、新闻 | 🟢 |
| [yahoo-finance-mcp](https://quants.md/mcps/yahoo-finance-mcp/) | 免费 Yahoo 数据：价格、财报、期权、新闻 | 🟢 |
| [FRED MCP](https://quants.md/mcps/fred-mcp-server/) | 80 万+ 宏观序列，用于市况和利率研究 | 🟢 |
| [SEC EDGAR MCP](https://quants.md/mcps/sec-edgar-mcp/) | 申报文件、XBRL 财务数据、内部人交易 | 🟢 |
| [CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/) | 免密钥加密价格和市场，最简单的加密入门 | 🟢 |
| [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/) | 30+ 条链上的 DEX 交易、资金池、代币，无需密钥 | 🟢 |
| [Bitquery MCP](https://quants.md/mcps/bitquery-mcp/) | 链上交易分析，含 Hyperliquid 与 Polymarket 资金流 | 🟢 |
| [0xArchive MCP](https://quants.md/mcps/0xarchive-mcp/) | 历史 Hyperliquid/Lighter 订单簿、交易和资金费率 | 🟢 |
| [hedge-fund-tracker](https://quants.md/mcps/hedge-fund-tracker/) | 13F/13D 申报文件及摘要 | 🟢 |

## 🏦 券商与交易场所（先模拟！）

| 场所 | quants.md 页面 | 备注 |
|---|---|---|
| Alpaca（美国） | [Alpaca 工具](https://quants.md/brokers/alpaca/) | 免费模拟账户：最佳起点 |
| Interactive Brokers（全球） | [IBKR 工具](https://quants.md/brokers/interactive-brokers/) | 官方连接器 + 社区服务器 |
| Zerodha（印度） | [Zerodha 工具](https://quants.md/brokers/zerodha/) | Kite MCP：持仓、订单、报价 |
| QuantConnect | [QuantConnect 工具](https://quants.md/brokers/quantconnect/) | 从 Claude 运行 LEAN 回测 |
| TradingView | [TradingView 工具](https://quants.md/brokers/tradingview/) | 编译 Pine Script、运行指标 |
| CCXT（100+ 加密交易所） | [CCXT 工具](https://quants.md/brokers/ccxt/) | 密钥留在本地；实盘需主动选择且有限额 |
| Hyperliquid | [Hyperliquid 工具](https://quants.md/brokers/hyperliquid/) | 链上永续 |
| Polymarket / Kalshi | [Polymarket](https://quants.md/brokers/polymarket/) · [Kalshi](https://quants.md/brokers/kalshi/) | 预测市场 |
| 所有券商 | [quants.md/brokers](https://quants.md/brokers/) | 24 个场所 |

## 🧠 技能（打包好的专业知识）

| 技能 | 用来做什么 | 标签 |
|---|---|---|
| [honest-backtest](https://quants.md/skills/honest-backtest/) | 强制下一根 K 线成交、成本、时点股票池、留出集 | 🟢 |
| [strategy-from-paper](https://quants.md/skills/strategy-from-paper/) | 把论文或帖子变成精确规则和复现计划 | 🟢 |
| [position-sizing](https://quants.md/skills/position-sizing/) | 固定比例、ATR、凯利、波动率目标，带硬限制 | 🟢 |
| [paper-trading-runbook](https://quants.md/skills/paper-trading-runbook/) | 回测 → 带熔断和退出标准的模拟账户 | 🟢 |
| [ML4T 技能](https://quants.md/skills/ml4t-skills/) | 来自《ML for Trading》一书的防泄漏 ML 验证 | 🟢 |
| [defillama-skills](https://quants.md/skills/defillama-skills/) | TVL、收益率、手续费和稳定币数据 | 🟢 |
| [pine-script-v6-skill](https://quants.md/skills/pine-script-v6-skill/) | Pine Script，内置查询和编译循环 | 🟢 |
| [claude-trading-skills-india](https://quants.md/skills/claude-trading-skills-india/) | NSE/BSE 分析和 F&O 策略 | 🟢 |
| [全部 59 个技能 →](https://quants.md/skills/) | | |

## 🕵️ 代理（专家审查者与交易台）

| 代理 | 角色 | 标签 |
|---|---|---|
| [backtest-skeptic](https://quants.md/agents/backtest-skeptic/) | 审查回测并给出通过、修复或拒绝 | 🟢 |
| [pre-trade-checker](https://quants.md/agents/pre-trade-checker/) | 订单发出前的 GO / NO-GO | 🟢 |
| [post-trade-reviewer](https://quants.md/agents/post-trade-reviewer/) | 收盘复盘：计划 vs 现实，一条教训 | 🟢 |
| [TradingAgents](https://quants.md/agents/tradingagents/) | 参考多代理交易台（分析师、研究员、交易员、风控） | 🟡 |
| [ai-hedge-fund](https://quants.md/agents/virattt-ai-hedge-fund/) | 投资者人格代理投票。仅供教育 | 🟡 |
| [全部 55 个代理 →](https://quants.md/agents/) | | |

## ⌨️ 斜杠命令

[/strategy-spec](https://quants.md/commands/strategy-spec/) · [/backtest](https://quants.md/commands/backtest/) · [/walkforward](https://quants.md/commands/walkforward/) · [/position-size](https://quants.md/commands/position-size/) · [/risk-report](https://quants.md/commands/risk-report/) · [/premarket-brief](https://quants.md/commands/premarket-brief/) · [/trade-journal](https://quants.md/commands/trade-journal/) · [/pine-port](https://quants.md/commands/pine-port/)

## 📦 入门组合

[quants.md/collections](https://quants.md/collections/) 上预先装配好的组合：**Safe start**、**Research → backtest**、**US paper desk**、印度市场、加密量化、Pine Script、研究和预测市场。

## 更多

- **Anthropic 自家的金融插件**：[financial-services](https://quants.md/plugins/financial-services/)（股票研究、投行、PE 和财富管理工作流）
- 315 个给 Grok 用的交易机器人，供对比：[hft.md/grok-bots](https://hft.md/grok-bots/)
- 来自 GitHub 的 1,569 条 AI 交易提示词与技能：[hft.md/prompts](https://hft.md/prompts/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20set%20up%20Claude%20Code%20for%20trading%20research.%20My%20market%20is%20%5BUS%20stocks%20%2F%20Indian%20stocks%20%2F%20crypto%20%2F%20prediction%20markets%5D%20and%20I%20want%20%5Bresearch%20only%20%2F%20paper%20trading%5D.%20Using%20the%20catalogue%20at%20https%3A%2F%2Fquants.md%2Fllms.txt%2C%20recommend%20a%20minimal%20stack%20of%20at%20most%206%20components%20%28MCP%20servers%2C%20skills%2C%20agents%2C%20hooks%29%2C%20explain%20what%20each%20does%2C%20its%20money-risk%20tag%2C%20and%20give%20me%20the%20install%20order%20with%20the%20guardrails%20first.)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
