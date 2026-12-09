<sub>[基础](README.zh-CN.md) · [English](time-series.md) | [简体中文](time-series.zh-CN.md)</sub>

# ⏱️ 面向交易者的时间序列

价格是时间上的一个序列，几乎每个量化概念都在讲「今天」与「昨天」的关系。

---

## 收益：简单 vs 对数

- 简单收益：rₜ = Pₜ / Pₜ₋₁ − 1（在组合中可跨**资产**相加）
- 对数收益：ln(Pₜ / Pₜ₋₁)（可跨**时间**相加）

组合计算用简单收益，复利/统计用对数收益。永远使用**复权**价格（拆股、分红）。

📘 [简单 vs 对数收益](https://hft.md/formulas/time-series/simple-vs-log-returns/) · [对数收益近似](https://hft.md/formulas/mental-math/log-return-approx/)

## 随机游走

如果价格是纯粹的随机游走，过去的涨跌对未来的涨跌毫无信息，大多数交易规则就都是噪声。每个策略本质上都在声称：价格在某个具体意义上**不是**完美的随机游走。

📘 [随机游走（3D）](https://hft.md/formulas/time-series/random-walk/)

## 自相关：动量 vs 均值回归

自相关 = 一个序列与其自身过去的相关系数。

- 某个时间尺度上**正**自相关 → 趋势持续 → [动量](../strategies/multi-asset/time-series-momentum.zh-CN.md)
- **负**自相关 → 走势反转 → [反转](../strategies/equities/short-term-reversal.zh-CN.md)、[配对](../strategies/equities/pairs-trading.zh-CN.md)

📘 [自相关](https://hft.md/formulas/time-series/autocorrelation/) · [AR(1)](https://hft.md/formulas/time-series/ar1/)

## 均值回归与半衰期

对服从 sₜ = φ·sₜ₋₁ + ε 的价差，**半衰期**（差距缩小一半所需时间）为 ln(0.5) / ln(φ)。它告诉你一笔配对交易大概该持多久；如果半衰期比你能持有的时间还长，就别做。

📘 [均值回归半衰期](https://hft.md/formulas/time-series/mean-reversion-half-life/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20Python%20that%20takes%20two%20price%20series%2C%20builds%20a%20log-price%20spread%20with%20a%20rolling%20hedge%20ratio%2C%20tests%20it%20for%20stationarity%20with%20an%20ADF%20test%2C%20estimates%20the%20AR%281%29%20coefficient%20and%20half-life%2C%20and%20tells%20me%20in%20plain%20English%20whether%20it%27s%20tradeable%20as%20a%20pair.)

## 波动率聚集

平静的时期之后还是平静，狂野之后还是狂野。这就是为什么近期的波动率能预测近期的未来波动率，也是[波动率目标](../strategies/multi-asset/volatility-targeting.zh-CN.md)和大多数仓位管理的基础。

- **EWMA 波动率：** σ²ₜ = λ·σ²ₜ₋₁ + (1 − λ)·r²ₜ₋₁（RiskMetrics 用 λ = 0.94）
- **GARCH(1,1)：** 增加一个长期平均波动率，估计值会向其回归

📘 [EWMA 波动率](https://hft.md/formulas/time-series/ewma-volatility/) · [GARCH](https://hft.md/formulas/time-series/garch/) · [波动率缩放](https://hft.md/formulas/time-series/volatility-scaling/)

## 平稳性

大多数统计假设过程不随时间改变。价格不平稳；收益大致平稳；价差可能平稳也可能不。市场还会切换**状态（regime）**（低利率 vs 高利率时代、十进制报价前后）。来自某个状态的结果未必能延续。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20stationarity%2C%20regimes%20and%20structural%20breaks%20to%20me%20as%20a%20trader%2C%20with%203%20historical%20examples%20where%20a%20strategy%20stopped%20working%20because%20the%20regime%20changed.%20Then%20show%20me%20Python%20to%20detect%20a%20structural%20break%20in%20a%20strategy%27s%20returns.)

---

**下一页：** [🤖 机器学习 →](machine-learning.zh-CN.md)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
