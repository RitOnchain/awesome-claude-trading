<sub>[风险管理](README.zh-CN.md) · [English](drawdowns-and-crashes.md)</sub>

# 📉 回撤与崩盘

## 亏损的不对称性

| 亏损 | 回本所需的涨幅 |
|---|---|
| −10% | +11% |
| −20% | +25% |
| −30% | +43% |
| −50% | +100% |
| −75% | +300% |
| −90% | +900% |

> 所需涨幅 = 1 / (1 − 亏损) − 1。📘 [亏损回本（3D）](https://hft.md/formulas/mental-math/loss-recovery/)

这就是为什么避免大亏比抓住大赚更重要。

## 每个系统化交易者都该知道的崩盘

| 年份 | 事件 | 教训 |
|---|---|---|
| 1987 | 黑色星期一，标普单日 −20% | 厚尾是真实存在的；「投资组合保险」放大了抛售 |
| 1998 | LTCM 崩塌 | 杠杆 + 拥挤的收敛交易 + 相关性飙升 |
| 2007 | 量化地震（8 月） | 拥挤的统计套利组合同时去杠杆 |
| 2008 | 全球金融危机 | 套利交易和卖波动策略爆仓；相关性 → 1 |
| 2009 | 动量崩盘 | 被暴跌的股票猛烈反弹，伤害了空头腿 |
| 2010 | 闪电崩盘 | 流动性可能在几分钟内蒸发 |
| 2018 | 波动率末日（2 月） | 做空 VIX 的产品单日损失大部分价值 |
| 2020 | COVID 崩盘 | 史上最快熊市；连债券都出现流动性紧张 |
| 2022 | 股债双杀；加密崩塌（Terra、FTX） | 60/40 和风险平价受创；加密中的对手方风险 |

## 专业人士如何保护自己

hft.md 的指南 **[顶级基金如何挺过崩盘](https://hft.md/crash/)** 把它拆成五层：生存式仓位、风险平衡组合、趋势跟随与波动率目标、用期权做尾部对冲，以及把它们组合起来，附带实盘模型和 1987 年以来每一次崩盘。

本仓库中：
- **平衡：** [风险平价](../strategies/multi-asset/risk-parity.zh-CN.md)
- **适应：** [时间序列动量](../strategies/multi-asset/time-series-momentum.zh-CN.md)、[趋势过滤资产配置](../strategies/multi-asset/trend-filter-asset-allocation.zh-CN.md)、[波动率目标](../strategies/multi-asset/volatility-targeting.zh-CN.md)
- **定仓：** [仓位管理](position-sizing.zh-CN.md)、[凯利公式](kelly.zh-CN.md)

## 你的崩盘演练

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Stress-test%20my%20portfolio.%20I%27ll%20paste%20my%20positions%20%28ticker%2C%20weight%2C%20long%2Fshort%29.%20For%20each%20of%20these%20historical%20scenarios%20estimate%20the%20P%26L%20using%20reasonable%20proxy%20moves%3A%20Oct%201987%2C%20Aug%202007%20quant%20quake%2C%20Sep-Oct%202008%2C%20Feb%202018%20Volmageddon%2C%20Mar%202020%20COVID%2C%202022%20rates%20shock.%20Show%20a%20table%2C%20the%20worst%20scenario%2C%20and%203%20concrete%20changes%20that%20would%20reduce%20the%20worst%20loss.%20Wait%20for%20me%20to%20paste.)

🧰 Claude Code：[/risk-report](https://quants.md/commands/risk-report/) 会对头寸或回测运行敞口、集中度、VaR、回撤和压力测试。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
