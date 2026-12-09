<sub>[链上量化](README.zh-CN.md) · [English](prediction-markets.md)</sub>

# 🎲 预测市场

一份当事件发生就支付 1 美元的合约，价格在 0 到 1 美元之间交易。它的价格就是人群隐含的概率。Polymarket（基于加密）和 Kalshi（美国受监管）是最大的两个场所。

## 唯一重要的问题

> 我的概率估计是否**校准得比市场更好**，且优势超过手续费 + 点差？

当你认为概率是 p、以价格 q 买入 1 美元合约时，每份的期望值：**EV = p − q**（未计费用）。

## 一个有纪律的流程

1. **先写下你的概率**，在看价格之前（避免锚定）。
2. 从**基准概率**出发（这类事件多久发生一次？），再用证据更新。这就是[贝叶斯](../foundations/probability.md#bayes-theorem)。
3. 只在 |p − q| 超过成本加上安全边际时才交易。
4. 用**分数凯利**定仓：对二元合约，买入「是」时 f\* = (p − q) / (1 − q)。用其中的四分之一到一半。见[凯利公式](../risk/kelly.zh-CN.md)。
5. **追踪校准**：你判断为 70% 的所有事件里，是否约 70% 真的发生了？没有这一步，你不知道自己是否有能力。
6. 阅读**结算规则**；很多亏损源于误解什么算命中。

## 已知规律

- **热门–冷门偏差：** 在博彩式市场里，冷门往往被高估。
- 消息出现后，冷清市场的**更新缓慢**。
- 同一事件在**不同场所之间的价差**（纯套利，前提是结算规则完全一致）。

📘 [第 01 课 · 贝叶斯](https://hft.md/learn/bayes/) · [第 02 课 · 期望值](https://hft.md/learn/expectation/) · [第 20 课 · 凯利](https://hft.md/learn/kelly/)

## Claude Code 工具（quants.md）

[Polymarket 工具](https://quants.md/brokers/polymarket/) · [Kalshi 工具](https://quants.md/brokers/kalshi/) · [kalshi-ai-trading-bot](https://quants.md/agents/kalshi-ai-trading-bot/)（先衡量优势是否真实） · [prediction-market-mcp](https://quants.md/mcps/prediction-market-mcp/)（多个场所的赔率） · [DepthFeed MCP](https://quants.md/mcps/depthfeed-mcp/)（订单簿深度）

策略页：[预测市场错误定价](../strategies/market-microstructure/prediction-market-mispricing.zh-CN.md)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20forecasting%20coach%20for%20prediction%20markets.%20Give%20me%20a%20forecasting%20worksheet%3A%20base%20rate%2C%20key%20evidence%20for%20and%20against%2C%20my%20probability%2C%20the%20market%20price%2C%20edge%20after%20a%202%25%20fee%2C%20and%20quarter-Kelly%20size%20for%20a%20%241%2C000%20bankroll.%20Then%20walk%20me%20through%20it%20with%20a%20hypothetical%20event%20of%20your%20choice%20and%20score%20my%20calibration%20over%205%20practice%20questions.)

> [!CAUTION]
> 请确认预测市场在你所在地是否合法。绝不要用你不被允许使用的信息交易。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
