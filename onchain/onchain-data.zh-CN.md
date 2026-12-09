<sub>[链上量化](README.zh-CN.md) · [English](onchain-data.md)</sub>

# 🔎 链上数据

区块链是公共数据库：每一笔转账、兑换和清算都被记录下来。这是独一无二的数据源，但你在网上看到的大多数「链上 alpha」都是未经检验的故事。要像对待任何其他信号一样对待它：假设 → 诚实的回测。

## 可以衡量的东西

| 类别 | 例子 | 典型用途 |
|---|---|---|
| 资金流 | 交易所流入/流出、稳定币铸造、跨链桥流量 | 供需压力、风险偏好/避险 |
| 持有者 | 巨鲸钱包余额、持有者集中度、聪明钱钱包 | 持仓、拥挤度 |
| 衍生品 | 资金费率、未平仓量、清算、基差 | 杠杆与拥挤度；套利交易 |
| DeFi | TVL、DEX 成交量、借贷利用率、收益率 | 板块轮动、套利 |
| 供应 | 代币解锁、归属计划、增发 | 可预测的抛压 |
| 网络 | 活跃地址、手续费、交易笔数 | 长周期估值叙事（证据弱） |

## 证据核查

- **有一些证据 / 机制清晰：** 资金费率与基差（carry）、清算级联（短期）、代币解锁（供应事件）、稳定币流量（流动性）。
- **弱或结果不一：** 「活跃地址预测价格」、大多数链上「估值比率」、单一巨鲸追踪。
- 永远要检查：数据在**当时**是否可获得（有无修订）？标签（如「交易所钱包」）是否是**事后**才指派的？

## 免费数据源

- DEX/资金池数据：[DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/)（无需密钥）
- 市场数据：[CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/)（无需密钥）
- DeFi 指标：[defillama-skills](https://quants.md/skills/defillama-skills/)
- 跨链分析：[Bitquery MCP](https://quants.md/mcps/bitquery-mcp/)
- 永续历史：[0xArchive MCP](https://quants.md/mcps/0xarchive-mcp/)
- 原始合约状态：[onchain-mcp](https://quants.md/mcps/onchain-mcp/)
- 巨鲸与聪明钱追踪（含加密）：[hft.md/insider](https://hft.md/insider/)

更多见[数据源](../tools/data-sources.md#crypto--on-chain)。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Help%20me%20test%20one%20on-chain%20signal%20honestly%3A%20%22large%20stablecoin%20inflows%20to%20exchanges%20predict%20higher%20BTC%20returns%20over%20the%20next%207%20days%22.%20Write%20the%20research%20plan%20%28data%20source%2C%20how%20to%20avoid%20look-ahead%20in%20wallet%20labels%2C%20the%20exact%20signal%2C%20the%20test%2C%20the%20baseline%2C%20and%20what%20result%20would%20reject%20it%29%2C%20then%20the%20Python%20skeleton.)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
