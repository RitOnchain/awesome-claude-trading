<sub>[链上量化](README.zh-CN.md) · [English](defi-and-amms.md)</sub>

# 🔄 面向量化交易者的 DeFi 与 AMM

## 恒定乘积 AMM（x · y = k）

Uniswap v2 风格的资金池持有两种代币，储备量为 x 和 y，并保持其乘积恒定。价格是 y / x。买入代币 X 会取走 X、加入 Y，于是价格沿曲线移动：大额交易会大幅推动价格（**价格冲击**）。

**例子：** 一个含 100 ETH 和 300,000 USDC 的资金池（k = 30,000,000，价格 3,000）。买入 10 ETH：新 x = 90，新 y = 30,000,000 / 90 ≈ 333,333 → 你支付约 33,333 USDC，平均**每 ETH 3,333**，比起始价格高约 11%（还未算资金池手续费）。

## 无常损失（LP 是在做空波动率）

流动性提供者赚取手续费，但当价格变动时，他们的收益会逊于单纯持有代币，因为资金池会自动卖出涨的、买入跌的。

价格变动 r 倍时：**IL = 2√r / (1 + r) − 1**

| 价格变动 | 无常损失 |
|---|---|
| ±25%（r = 1.25） | −0.6% |
| 2 倍（r = 2） | −5.7% |
| 4 倍（r = 4） | −20% |

做 LP 在经济上类似于**卖出期权**：稳定的手续费收入，大行情时亏损。集中流动性 AMM（Uniswap v3 风格）会同时放大手续费和这种事实上的做空波动率敞口。

📘 同样的数学以期权形式呈现：[Gamma](https://hft.md/formulas/options/gamma/) · [Gamma 剥头皮](https://hft.md/formulas/options/gamma-scalping/) · 以及[波动率风险溢价](../strategies/options-volatility/volatility-risk-premium.zh-CN.md)

## MEV（最大可提取价值）

由于待处理交易在被打包进区块前是可见的，区块构建者和机器人可以通过排序获利：
- **套利：** 让 DEX 价格与 CEX 价格对齐（有益，保持市场有效）
- **三明治攻击：** 在一笔大额兑换前买入、紧接着卖出（对受害者造成损失）
- **清算：** 抢先清算抵押不足的贷款以获取奖金

用严格的滑点上限、私有交易中继和拆分大额兑换来保护自己。

## 借贷市场与资金费率

DeFi 中的借/贷利率和永续资金费率，是加密版的利率套利（carry），也是[资金费率策略](../strategies/crypto/funding-rate-basis.zh-CN.md)的基础。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20Python%20that%20simulates%20a%20constant-product%20AMM%20liquidity%20position%20over%20a%20random%20price%20path%3A%20track%20pool%20reserves%2C%20fees%20earned%20at%200.3%25%20per%20swap%20from%20simulated%20volume%2C%20impermanent%20loss%20vs%20holding%2C%20and%20net%20P%26L.%20Then%20explain%20when%20providing%20liquidity%20is%20profitable%20and%20how%20it%20resembles%20selling%20options.)

🧰 quants.md 上的 [defillama-skills](https://quants.md/skills/defillama-skills/)（TVL、收益率、手续费）· [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/)（资金池与 DEX 交易）

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
