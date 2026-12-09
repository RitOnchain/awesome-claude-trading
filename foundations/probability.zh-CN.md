<sub>[基础](README.zh-CN.md) · [English](probability.md) | [简体中文](probability.zh-CN.md)</sub>

# 🎲 面向交易者的概率

交易就是在不确定性下反复下注。概率就是描述它的语言。

---

## 贝叶斯定理

**直觉：** 新证据到来时更新你的信念，更新的幅度取决于「如果你错了，这条证据会有多意外」。

P(A | B) = P(B | A) · P(A) / P(B)

**交易者为什么在乎：** 一个「有效」的回测也是证据，但如果你测试的想法里有 95% 本来就是垃圾，那么大部分通过测试的仍然是假的（基准率问题）。贝叶斯也是预测市场交易、以及数据发布后更新预测的基础。

**算例：** 每 20 个策略想法里有 1 个真有优势。你的测试对真优势的通过率 80%，对假优势的通过率 10%。若某策略通过，它是真的概率 = 0.05·0.8 / (0.05·0.8 + 0.95·0.1) ≈ **30%**。大多数「赢」的回测仍是假阳性。

📘 [第 01 课 · 贝叶斯（3D）](https://hft.md/learn/bayes/) · [条件概率](https://hft.md/formulas/probability/conditional-probability/) · [贝叶斯公式](https://hft.md/formulas/probability/bayes-theorem/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20Bayes%27%20theorem%20using%20the%20example%20of%20testing%20trading%20strategies%20where%20only%205%25%20of%20ideas%20have%20a%20real%20edge.%20Then%20give%20me%203%20practice%20problems%20about%20base%20rates%20in%20trading%2C%20one%20at%20a%20time.)

---

## 期望值

**直觉：** 每次下注的长期平均结果。

E[X] = Σ pᵢ · xᵢ

**交易者为什么在乎：** 胜率 40% 的交易如果赢时赚 3 倍亏损，也可能是好交易；胜率 90% 的交易如果那 10% 亏得很惨，也可能很糟。永远计算**扣除成本后**的 EV。

**算例：** 40% 概率赚 $300，60% 概率亏 $100，每笔成本 $10 → EV = 0.4·300 − 0.6·100 − 10 = **+$50**。

📘 [第 02 课 · 期望值](https://hft.md/learn/expectation/) · [期望的线性](https://hft.md/formulas/probability/linearity-of-expectation/) · [盈亏平衡胜率](https://hft.md/formulas/mental-math/breakeven-win-rate/)

---

## 方差与波动率

**直觉：** 方差衡量结果围绕平均值有多分散；波动率（σ）是它的平方根，单位与收益相同。

Var(X) = E[(X − μ)²],  σ_annual ≈ σ_daily · √252

**交易者为什么在乎：** 波动率是风险的默认单位，决定了仓位、夏普比率和期权价格。又因为 σ 按 √时间 增长，短期结果基本被噪声主导。

📘 [第 03 课 · 方差](https://hft.md/learn/variance/) · [和的方差](https://hft.md/formulas/probability/variance-of-sum/) · [波动率缩放](https://hft.md/formulas/time-series/volatility-scaling/)

---

## 分布与厚尾

**直觉：** 分布描述每种结果出现的可能性。市场收益大致呈钟形，但有**厚尾**：极端日出现的频率远高于正态分布的预测。

**交易者为什么在乎：** 在正态分布下，标普 500 单日 −20%（1987 年 10 月）几乎不可能发生。但它发生了。假设正态分布的风险模型会低估崩盘；改用[预期损失](https://hft.md/formulas/risk/expected-shortfall/)、压力测试和仓位限额。

📘 [第 04 课 · 分布](https://hft.md/learn/distributions/) · [正态](https://hft.md/formulas/distributions/normal-distribution/) · [对数正态](https://hft.md/formulas/distributions/log-normal/) · [Student-t](https://hft.md/formulas/distributions/student-t/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Using%20Python%2C%20download%2020%20years%20of%20SPY%20daily%20returns%2C%20fit%20a%20normal%20distribution%20and%20compare%20how%20many%20days%20beyond%204%20standard%20deviations%20the%20normal%20predicts%20vs%20what%20actually%20happened.%20Explain%20what%20this%20means%20for%20risk%20management.)

---

## 相关性

**直觉：** 两个东西是否倾向于同涨同跌？+1 = 完全同步，0 = 无关，−1 = 相反。

ρ = Cov(X, Y) / (σₓ · σᵧ)

**交易者为什么在乎：** 分散化只在低相关时有效，而相关性会在崩盘时**一起冲向 1**——恰恰是你最需要分散的时候。配对交易、风险平价、离散度交易本质上都是相关性交易。

📘 [第 05 课 · 相关性](https://hft.md/learn/correlation/) · [协方差](https://hft.md/formulas/probability/covariance/) · [组合方差](https://hft.md/formulas/risk/portfolio-variance/)

---

## 练习

- 🎯 真题： [hft.md 题库](https://hft.md/questions/)
- 🧠 心算训练： [hft.md 心算公式](https://hft.md/formulas/mental-math/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%208%20probability%20brain-teasers%20of%20the%20kind%20asked%20in%20quant%20trading%20interviews%20%28dice%2C%20coins%2C%20expected%20value%2C%20conditional%20probability%29%2C%20from%20easy%20to%20hard.%20One%20at%20a%20time%3B%20give%20hints%20if%20I%27m%20stuck%2C%20then%20the%20full%20solution%20with%20intuition.)

**下一页：** [📊 统计 →](statistics.zh-CN.md)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
