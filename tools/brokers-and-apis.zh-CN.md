<sub>[工具](README.zh-CN.md) · [English](brokers-and-apis.md)</sub>

# 🏦 面向系统化交易者的券商与 API

根据 **API**、**模拟交易**、**成本**和**你需要的市场**来选券商。然后只有在设好[护栏](../claude/guardrails.zh-CN.md)之后，才把它接到 Claude Code。

| 场所 | 市场 | 模拟交易 | Claude Code 工具 |
|---|---|---|---|
| **Alpaca** | 美股、ETF、期权、加密 | ✅ 免费 | [quants.md/brokers/alpaca](https://quants.md/brokers/alpaca/) |
| **Interactive Brokers**（盈透） | 全球股票、期货、期权、外汇、债券 | ✅ | [quants.md/brokers/interactive-brokers](https://quants.md/brokers/interactive-brokers/) |
| **tastytrade** | 美股期权、期货、股票 | 沙箱 | [quants.md/brokers/tastytrade](https://quants.md/brokers/tastytrade/) |
| **Charles Schwab**（嘉信） | 美股、期权 | 视情况 | [schwab-mcp](https://quants.md/mcps/schwab-mcp/) |
| **Public / Webull / Robinhood** | 美国多资产 | 视情况 | [Public](https://quants.md/brokers/public/) · [Webull](https://quants.md/brokers/webull/) · [Robinhood](https://quants.md/brokers/robinhood/) |
| **Zerodha（Kite）** | 印度 NSE/BSE、F&O | 经第三方 | [quants.md/brokers/zerodha](https://quants.md/brokers/zerodha/) |
| **Trading 212** | 欧盟/英国股票与 ETF | 演示 | [quants.md/brokers/trading212](https://quants.md/brokers/trading212/) |
| **MetaTrader 5** | 外汇、CFD | 演示 | [quants.md/brokers/metatrader](https://quants.md/brokers/metatrader/) |
| **Binance / OKX / Kraken / Bitget / Coinbase** | 加密现货与衍生品 | 测试网 | [Binance](https://quants.md/brokers/binance/) · [OKX](https://quants.md/brokers/okx/) · [Kraken](https://quants.md/brokers/kraken/) · [Bitget](https://quants.md/brokers/bitget/) · [Coinbase](https://quants.md/brokers/coinbase/) |
| **CCXT**（100+ 交易所） | 加密 | 交易所测试网 | [quants.md/brokers/ccxt](https://quants.md/brokers/ccxt/) |
| **Hyperliquid** | 链上永续 | 测试网 | [quants.md/brokers/hyperliquid](https://quants.md/brokers/hyperliquid/) |
| **Polymarket / Kalshi** | 预测市场 | — | [Polymarket](https://quants.md/brokers/polymarket/) · [Kalshi](https://quants.md/brokers/kalshi/) |
| **QuantConnect** | 研究 + 经多家券商实盘 | ✅ | [quants.md/brokers/quantconnect](https://quants.md/brokers/quantconnect/) |
| **TradingView** | 图表、Pine Script、提醒 | 模拟 | [quants.md/brokers/tradingview](https://quants.md/brokers/tradingview/) |

> 功能、费用和可用性会变化，且因国家而异。开户前请查看各场所自己的网站。

## 选择前要检查的

- [ ] API 是否有文档、稳定、对速率限制友好？
- [ ] 是否有与实盘相同 API 的**模拟/沙箱**环境？
- [ ] API key 能否受限（禁止提币、IP 白名单、子账户）？
- [ ] 真实成本：手续费、点差、外汇转换、借券、资金费率、数据费
- [ ] 在你所在地是否受监管，客户资产如何保护？

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20live%20in%20%5Bcountry%5D%20and%20want%20to%20trade%20%5Bmarkets%5D%20systematically%20with%20a%20%5Bsize%5D%20account.%20Compare%20suitable%20brokers%20on%20API%20quality%2C%20paper%20trading%2C%20costs%2C%20regulation%20and%20Claude%2FMCP%20integration%2C%20and%20recommend%20a%20setup%20that%20starts%20on%20paper.%20Remind%20me%20to%20verify%20current%20fees%20and%20availability%20on%20their%20official%20sites.)

全部 24 个场所及其 MCP 服务器和技能：**[quants.md/brokers](https://quants.md/brokers/)**

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
