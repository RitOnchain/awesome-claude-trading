# 🧮 基础知识

本仓库每个策略背后的数学，为交易者而写，而不是为数学家。每页都给你**直觉**、**唯一真正重要的公式**、**交易者为什么在乎**、一个指向 **[hft.md](https://hft.md) 上交互式 3D 版本**的链接，以及一个 **Ask Claude** 按钮供你反复练习。

| 页面 | 涵盖内容 | 交互式 |
|---|---|---|
| [🎲 概率](probability.zh-CN.md) | 贝叶斯、期望值、方差、厚尾、相关性 | [hft.md 第 1–5 课](https://hft.md/learn/) |
| [📊 统计](statistics.zh-CN.md) | 大数定律与中心极限定理、置信区间、t 统计量、回归、多重检验 | [第 6–7、10 课](https://hft.md/learn/) |
| [⏱️ 时间序列](time-series.zh-CN.md) | 收益率、自相关、均值回归、波动率聚集、GARCH | [时间序列公式](https://hft.md/formulas/time-series/) |
| [🤖 机器学习](machine-learning.zh-CN.md) | 过拟合、偏差–方差、正则化、PCA、正确的验证方法 | [第 8–12 课](https://hft.md/learn/) |
| [🎢 期权数学](options-math.zh-CN.md) | 收益结构、Black–Scholes、希腊字母、隐含波动率 | [期权公式](https://hft.md/formulas/options/) |

> [!TIP]
> 更喜欢读书？hft.md 的 **[量化书架](https://hft.md/quant-books/)** 有 216 本数学与量化书，按阅读地图排列。你甚至可以用一个链接把整架书交给 Claude：**[hft.md/books/llms](https://hft.md/books/llms/)**。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20learn%20the%20maths%20for%20quantitative%20trading.%20Ask%20me%205%20diagnostic%20questions%20%28one%20at%20a%20time%29%20covering%20algebra%2C%20probability%2C%20statistics%2C%20linear%20algebra%20and%20calculus.%20Based%20on%20my%20answers%20tell%20me%20exactly%20which%20topics%20I%20can%20skip%20and%20which%20I%20must%20study%20first%2C%20with%20a%203-week%20plan.)

## 速查表

| 概念 | 公式 | 一句话含义 |
|---|---|---|
| 期望值 | E[X] = Σ pᵢ·xᵢ | 若永远重复下注，长期的平均结果 |
| 方差 | Var(X) = E[(X − μ)²] | 结果有多分散 |
| 波动率缩放 | σ_T = σ_daily · √T | 风险随时间平方根增长 |
| 夏普比率 | (mean return − risk-free) / volatility | 每单位风险换来的收益 |
| 策略的 t 统计量 | ≈ Sharpe × √years | 你能有多确定优势不是运气 |
| 相关性 | ρ = Cov(X,Y) / (σₓσᵧ) | 两个东西是否同涨同跌（−1 到 +1） |
| 组合方差（两资产） | w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂ | 为什么分散化有效 |
| Beta | Cov(stock, market) / Var(market) | 对市场的敏感度 |
| 凯利比例 | f* = edge / odds = p − q/b | 增长最优的下注规模（建议用一半） |
| 亏损回本 | 需要的涨幅 = 1/(1 − loss) − 1 | −50% 需要 +100% 才能回本 |

全部配实时 3D 模型：**[hft.md/formulas](https://hft.md/formulas/)**

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
