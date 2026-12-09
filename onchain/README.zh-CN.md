# 🪙 链上与加密量化

加密市场 7×24 小时运行，公开披露订单簿和交易，还有一些别处没有的工具（永续合约、AMM、链上预测市场）。这使它成为新手的绝佳试验场，也是最容易爆仓的地方。

| 页面 | 内容 |
|---|---|
| [🔄 DeFi 与 AMM](defi-and-amms.zh-CN.md) | 自动做市商如何给交易定价、无常损失、把做 LP 当作做空波动率、MEV |
| [🔎 链上数据](onchain-data.zh-CN.md) | 链上能测什么、免费数据源、哪些信号有证据 |
| [🎲 预测市场](prediction-markets.zh-CN.md) | Polymarket 与 Kalshi：把价格当概率、校准、仓位 |

## 策略库中的加密策略

- [加密趋势跟踪](../strategies/crypto/crypto-trend-following.zh-CN.md)（含[可运行代码](../code/strategies/crypto_trend.py)）
- [加密因子：规模与动量](../strategies/crypto/crypto-cross-sectional-factors.zh-CN.md)
- [资金费率套利 / 现货与合约的基差](../strategies/crypto/funding-rate-basis.zh-CN.md)
- [做市](../strategies/market-microstructure/market-making.zh-CN.md) · [订单簿失衡](../strategies/market-microstructure/order-book-imbalance.zh-CN.md) · [预测市场错价](../strategies/market-microstructure/prediction-market-mispricing.zh-CN.md)

## 加密有何不同（交易前必读）

| 差异 | 对你意味着什么 |
|---|---|
| 7×24 市场 | 按 365 天年化；周末也会跳空；你需要自动化或限价单 |
| 波动率是股票的 3–5 倍 | 同等风险下仓位必须小得多 |
| 永续合约 + 资金费 | 杠杆很容易、爆仓是自动的，你的止损可能就是交易所的强平引擎 |
| 交易所 / 对手方风险 | Mt. Gox、FTX：平台倒了，你的优势一文不值。分散到多个交易所，及时提走利润 |
| 幸存者偏差极端严重 | 成千上万的死币从今天的列表里消失了 |
| 智能合约风险 | DeFi 代码可能被攻击；审计能降低但无法消除风险 |
| 数据质量参差 | 部分交易所存在刷量和虚假成交：用信誉良好的交易所数据 |

## 面向加密的 Claude Code 工具（quants.md）

- 数据：[CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/)（无需 key）· [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/) · [Bitquery MCP](https://quants.md/mcps/bitquery-mcp/) · [0xArchive MCP](https://quants.md/mcps/0xarchive-mcp/)（Hyperliquid/Lighter 历史）
- 交易所：[CCXT](https://quants.md/brokers/ccxt/) · [Hyperliquid](https://quants.md/brokers/hyperliquid/) · [OKX](https://quants.md/brokers/okx/) · [Binance](https://quants.md/brokers/binance/) · [Kraken](https://quants.md/brokers/kraken/) · [Coinbase AgentKit](https://quants.md/brokers/coinbase/)
- 技能：[defillama-skills](https://quants.md/skills/defillama-skills/) · [onchainos-skills](https://quants.md/skills/onchainos-skills/) · [tokenomist-cli](https://quants.md/skills/tokenomist-cli/)（解锁与归属）
- 免费追踪巨鲸与聪明钱：[hft.md/insider](https://hft.md/insider/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20a%20crypto%20trader%20who%20wants%20to%20become%20systematic.%20Give%20me%20a%204-week%20plan%20to%20learn%20crypto%20quant%3A%20week%201%20data%20and%20returns%2C%20week%202%20trend%20and%20volatility%20sizing%2C%20week%203%20funding%20and%20basis%20trades%2C%20week%204%20risk%20and%20exchange%20safety.%20For%20each%20week%20list%20concepts%2C%20a%20Python%20mini-project%20using%20ccxt%20or%20free%20data%2C%20and%20one%20common%20mistake%20to%20avoid.)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
