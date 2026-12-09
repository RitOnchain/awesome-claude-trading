<sub>[基础](README.zh-CN.md) · [English](options-math.md) | [简体中文](options-math.zh-CN.md)</sub>

# 🎢 面向交易者的期权数学

期权让你能交易波动率，而不只是方向。你只需要几个核心概念，不需要完整的随机微积分。

---

## 收益结构

- **看涨（Call）：** 以行权价 K 买入的权利 → 收益 max(S − K, 0)
- **看跌（Put）：** 以 K 卖出的权利 → 收益 max(K − S, 0)
- 买方的亏损有限（权利金）；卖方的收益有限、亏损可能很大。

📘 [收益图（3D）](https://hft.md/formulas/options/payoff/)

## 看跌–看涨平价

C − P = S − K·e^(−rT)（欧式期权，无分红）。若这个等式被打破，就存在套利。它也意味着：一张看涨 = 一张看跌 + 股票 − 债券。

📘 [看跌–看涨平价](https://hft.md/formulas/options/put-call-parity/) · [远期价格](https://hft.md/formulas/options/forward-price/)

## 一段话讲清 Black–Scholes

假设股票服从波动率 σ 恒定的几何布朗运动。那么一张期权可以通过连续买卖股票被完美对冲，于是它的价格不依赖预期收益，只取决于 S、K、T、r 和 σ。唯一不可观测的输入是 **σ**。

📘 [几何布朗运动](https://hft.md/formulas/options/geometric-brownian-motion/) · [Black–Scholes 看涨](https://hft.md/formulas/options/black-scholes-call/) · [看跌](https://hft.md/formulas/options/black-scholes-put/) · [二叉树](https://hft.md/formulas/options/binomial-tree/)

## 隐含波动率

把市场价格代入 Black–Scholes 反解 σ：这就是隐含波动率（IV），即市场对未来波动率的预测加上一层风险溢价。拿 IV 与实际波动率对比，就是[波动率风险溢价](../strategies/options-volatility/volatility-risk-premium.zh-CN.md)的基础。

📘 [隐含波动率](https://hft.md/formulas/options/implied-volatility/)

## 希腊字母

| 希腊字母 | 对什么敏感 | 交易者含义 |
|---|---|---|
| [Delta](https://hft.md/formulas/options/delta/) | 标的价格 | 等效持股数；对冲比率 |
| [Gamma](https://hft.md/formulas/options/gamma/) | delta 的变化 | 你的对冲过期得多快；做多 gamma 喜欢大波动 |
| [Vega](https://hft.md/formulas/options/vega/) | 隐含波动率 | 你的波动率下注 |
| [Theta](https://hft.md/formulas/options/theta/) | 时间流逝 | 期权买方每天付给卖方的「租金」 |
| [Rho](https://hft.md/formulas/options/rho/) | 利率 | 对短期期权通常很小 |

**Gamma vs theta** 是核心权衡：做多期权 = 做多 gamma、付 theta；做空期权 = 收 theta、做空 gamma。[Gamma 剥头皮](https://hft.md/formulas/options/gamma-scalping/)展示了 delta 对冲如何把实际波动率变成盈亏。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20options%20Greeks%20to%20me%20using%20one%20running%20example%3A%20a%2030-day%20at-the-money%20call%20on%20a%20%24100%20stock%20with%2020%25%20implied%20volatility.%20Show%20approximate%20delta%2C%20gamma%2C%20vega%20and%20theta%20values%2C%20what%20happens%20to%20my%20P%26L%20if%20the%20stock%20moves%205%25%20tomorrow%20vs%20stays%20flat%20for%20a%20week%2C%20and%20why%20option%20sellers%20are%20%22short%20gamma%22.%20Then%20quiz%20me.)

## 面向期权的 Claude 工具

- quants.md 上的 [trading_skills](https://quants.md/skills/trading-skills/)：把 Claude 当作期权顾问（期权链、价差、希腊字母、风险）
- [Alpha Vantage MCP](https://quants.md/mcps/alpha-vantage-mcp/)：带希腊字母的期权数据，用免费 key

---

返回 [🧮 基础](README.zh-CN.md) · 前往 [📈 策略](../strategies/README.zh-CN.md)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
