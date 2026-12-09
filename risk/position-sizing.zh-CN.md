<sub>[风险管理](README.zh-CN.md) · [English](position-sizing.md)</sub>

# 📐 仓位管理

两个使用相同信号的交易者，可能仅仅因为仓位不同，最终得到截然不同的结果。

## 1. 固定比例法（每笔风险）

每笔交易拿净值的固定百分比去冒险，以止损被触发时的亏损来衡量。

> **仓位规模 =（净值 × 风险%）÷（入场价 − 止损价）**

例：账户 2 万美元，风险 1% = 200 美元。50 美元买入、止损 46 美元 → 每股风险 4 美元 → **50 股**。

典型风险比例：系统化策略每笔 0.25–1%。

## 2. 波动率仓位（每个头寸风险平价）

给每个头寸相同的预期波动率，而不是相同的金额。

> **权重 = 目标波动率 ÷ 资产波动率**

例：每个头寸目标年化波动 10%。债券波动 6% → 权重 1.67（需要杠杆）或封顶为 1；比特币波动 60% → 权重 0.17。[时间序列动量](../strategies/multi-asset/time-series-momentum.zh-CN.md)和[风险平价](../strategies/multi-asset/risk-parity.zh-CN.md)就是这样定仓位的。

📘 [EWMA 波动率](https://hft.md/formulas/time-series/ewma-volatility/) · [波动率缩放](https://hft.md/formulas/time-series/volatility-scaling/)

## 3. 基于 ATR 的止损与仓位

平均真实波幅（ATR）衡量包含跳空的典型日内波动。把止损设在 k × ATR（例如 2 ATR），再用固定比例公式定仓，就能在波动大的市场里自动缩小仓位。

## 4. 整个组合的波动率目标

缩放整个组合，使其估计波动率保持在目标附近（比如 10–15%）。见[波动率管理组合](../strategies/multi-asset/volatility-targeting.zh-CN.md)，并运行 `python code/strategies/volatility_targeting.py`。

## 5. 凯利公式（以及为什么不该用满凯利）

数学上增长最优的仓位，但它对回撤极其残酷，且对优势估计的误差非常敏感。阅读[凯利页面](kelly.zh-CN.md)。

## 组合层面的限制

| 限制 | 合理的起点 |
|---|---|
| 单笔最大风险 | 净值的 0.5–1% |
| 单日最大亏损 | 2–3% → 当日停止交易 |
| 单个头寸上限 | 净值的 10–20%（无杠杆） |
| 最大总杠杆 | 1–2×，直到你实盘满一年 |
| 触发评估的最大回撤 | 15–20% → 停止、复盘、重新定仓 |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20position-size%20calculator%20in%20Python%20that%20takes%20equity%2C%20risk%20percent%2C%20entry%2C%20stop%2C%20and%20optionally%20ATR%20and%20target%20volatility%2C%20and%20prints%20the%20size%20under%20fixed-fractional%2C%20ATR-stop%2C%20volatility-target%20and%20half-Kelly%20methods%20side%20by%20side%2C%20with%20the%20dollar%20loss%20at%20the%20stop%20for%20each.%20Add%20input%20validation%20and%20clear%20comments.)

🧰 在 Claude Code 中：[/position-size 命令](https://quants.md/commands/position-size/)（固定比例、ATR 与半凯利并排）· quants.md 上的 [position-sizing 技能](https://quants.md/skills/position-sizing/)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
