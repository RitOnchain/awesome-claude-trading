<sub>[风险管理](README.zh-CN.md) · [English](kelly.md)</sub>

# 🎯 凯利公式

当你有优势时，应该下注多少？太少则增长缓慢，太多则即便有优势也会破产。凯利就是让长期增长最大化的仓位。

## 公式

对于一笔以概率 p 赢得本金 b 倍、以概率 q = 1 − p 输掉本金的赌注：

> **f\* = p − q / b**

对于连续收益（超额收益均值 μ、波动率 σ）：

> **f\* ≈ μ / σ²**（增长最优组合的夏普版本：杠杆 ≈ 夏普 / σ）

## 实例

胜率 55%，赢时赔率 1:1（b = 1）→ f\* = 0.55 − 0.45 / 1 = **每笔下注本金的 10%**。

一个超额收益 8%、波动率 16% 的策略 → f\* ≈ 0.08 / 0.16² = **3.1 倍杠杆**。这个数字正是满凯利危险的原因。

## 为什么从业者用半凯利（或更少）

- **你的优势估计是错的。** 高估会让凯利过度下注，可能是灾难性的；少下注只损失一点增长。
- **回撤巨大。** 满凯利下，大约有 50% 的概率在某个时点本金腰斩。
- **半凯利**保留约 75% 的增长率，而回撤小得多。

| 凯利比例 | 增长率（相对满凯利） | 波动率（相对满凯利） |
|---|---|---|
| 0.25 | ~44% | 25% |
| 0.5 | ~75% | 50% |
| 1.0 | 100% | 100% |
| 2.0 | **0%**（增长消失） | 200% |

下注**两倍**凯利会让长期增长归零；超过它，即便优势为正，你也必然破产。

📘 交互课程：[第 20 课 · 凯利公式（3D）](https://hft.md/learn/kelly/) · [凯利公式](https://hft.md/formulas/risk/kelly-criterion/) · [破产风险](https://hft.md/formulas/risk/risk-of-ruin/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Simulate%20the%20Kelly%20criterion%20for%20me%20in%20Python%3A%20a%20bet%20with%2055%25%20win%20probability%20at%20even%20odds%2C%201%2C000%20bets%2C%202%2C000%20simulated%20paths%2C%20for%20bet%20fractions%20of%200.25x%2C%200.5x%2C%201x%20and%202x%20Kelly.%20Plot%20median%20and%205th-percentile%20wealth%2C%20report%20the%20probability%20of%20a%2050%25%20drawdown%20for%20each%2C%20and%20explain%20the%20results%20in%20plain%20English.)

## 用在哪些地方

- [预测市场](../onchain/prediction-markets.zh-CN.md)中的仓位（基于你概率优势的分数凯利）
- [风险平价](../strategies/multi-asset/risk-parity.zh-CN.md)中的杠杆决策
- 面试经典题：见 [hft.md 题库](https://hft.md/questions/)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
