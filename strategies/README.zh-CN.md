# 📈 策略库

**44 个策略**，全部取自已发表的研究，用大白话重写：规则、数据需求、失效方式、原始论文、[hft.md](https://hft.md) 上的数学、[quants.md](https://quants.md) 上的 Claude Code 工具，以及一键 **Ask Claude** 提示词。其中 **14 个**在 [`code/`](../code/README.zh-CN.md) 里有可运行的 Python。

> [!IMPORTANT]
> 一个「论文里有效」的策略只是**一个假设**，不是印钞机。在相信任何数字之前，先读[回测陷阱](../backtesting/pitfalls.zh-CN.md)。

> [!NOTE]
> 本页为中文总览；各策略**正文仍为英文**（点击策略名进入）。完整的一键 Ask Claude 按钮见[英文版](README.zh-CN.md)。

## 如何阅读一个策略页

1. **想法**：它做什么，用一段话说清。
2. **为什么可能有效**：背后的经济逻辑。讲不出故事 = 大概率是数据挖出来的。
3. **规则**：精确到可以写代码。
4. **如何失效**：大多数人会跳过的部分。
5. **问 Claude**：一键让它解释、写代码或挑刺。

## 策略族一览

| 策略族 | 你赚的是什么钱 | 例子 |
|---|---|---|
| 动量 / 趋势 | 别人反应不足，然后从众 | [横截面动量](equities/cross-sectional-momentum.zh-CN.md)、[时间序列动量](multi-asset/time-series-momentum.zh-CN.md)、[加密趋势](crypto/crypto-trend-following.zh-CN.md) |
| 价值 / 反转 | 别人反应过度 | [价值](equities/value-book-to-market.zh-CN.md)、[反转](equities/short-term-reversal.zh-CN.md)、[货币价值](currencies/currency-value.zh-CN.md) |
| 套利（Carry） | 承担崩盘风险 | [外汇套利](currencies/fx-carry.zh-CN.md)、[商品套利](commodities/commodity-term-structure.zh-CN.md)、[资金费率基差](crypto/funding-rate-basis.zh-CN.md) |
| 防御 / 低风险 | 别人的杠杆约束 | [低波动](equities/low-volatility.zh-CN.md)、[做空 Beta](equities/betting-against-beta.zh-CN.md)、[质量](equities/quality-profitability.zh-CN.md) |
| 通过期权获取风险溢价 | 卖出保险 | [波动率风险溢价](options-volatility/volatility-risk-premium.zh-CN.md)、[离散度](options-volatility/dispersion-trading.zh-CN.md) |
| 相对价值 / 套利 | 提供流动性 | [配对](equities/pairs-trading.zh-CN.md)、[PCA 统计套利](equities/pca-statistical-arbitrage.zh-CN.md)、[做市](market-microstructure/market-making.zh-CN.md) |
| 日历 / 季节性 | （有争议的）资金流与行为 | [月末](equities/turn-of-the-month.zh-CN.md)、[万圣节效应](multi-asset/halloween-sell-in-may.zh-CN.md) |

## [📊 股票](equities/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [横截面动量](equities/cross-sectional-momentum.zh-CN.md) | 买入近期赢家，卖出近期输家。 | 🟢 入门 | ✅ |
| [短期反转](equities/short-term-reversal.zh-CN.md) | 上周的输家反弹，上周的赢家回吐。 | 🟡 中级 | ✅ |
| [价值（账面市值比）](equities/value-book-to-market.zh-CN.md) | 长期看，便宜的股票历史上跑赢昂贵的。 | 🟢 入门 | — |
| [规模（小盘溢价）](equities/size-small-caps.zh-CN.md) | 历史上小公司赚得更多，但有条件。 | 🟢 入门 | — |
| [低波动异象](equities/low-volatility.zh-CN.md) | 平淡、平静的股票，回报与剧烈波动的相当，风险却更低。 | 🟢 入门 | ✅ |
| [做空 Beta](equities/betting-against-beta.zh-CN.md) | 加杠杆做多低 beta 股，做空高 beta 股。 | 🔴 高级 | ✅ |
| [质量 / 毛利润](equities/quality-profitability.zh-CN.md) | 盈利、稳定、财务保守的公司跑赢。 | 🟡 中级 | — |
| [Piotroski F 分数](equities/piotroski-f-score.zh-CN.md) | 9 分制财务清单，把便宜好股和价值陷阱分开。 | 🟢 入门 | — |
| [应计异象](equities/accrual-anomaly.zh-CN.md) | 有现金支撑的盈利，胜过靠会计应计堆出来的。 | 🟡 中级 | — |
| [资产增长效应](equities/asset-growth.zh-CN.md) | 快速膨胀资产负债表的公司往往令人失望。 | 🟡 中级 | — |
| [52 周新高动量](equities/52-week-high.zh-CN.md) | 接近 52 周新高的股票会继续上漂。 | 🟢 入门 | — |
| [盈余公告后漂移（PEAD）](equities/post-earnings-drift.zh-CN.md) | 大盈利意外后，价格会沿同一方向持续数周。 | 🟡 中级 | — |
| [盈余公告溢价](equities/earnings-announcement-premium.zh-CN.md) | 股票在发布财报的那几周回报异常高。 | 🟡 中级 | — |
| [残差动量](equities/residual-momentum.zh-CN.md) | 剥离市场与因子噪声后的动量；崩盘更少。 | 🔴 高级 | — |
| [行业 / 板块动量](equities/industry-momentum.zh-CN.md) | 轮动到近期领涨的板块。 | 🟢 入门 | ✅ |
| [月末效应](equities/turn-of-the-month.zh-CN.md) | 股市大部分涨幅集中在月末前后。 | 🟢 入门 | ✅ |
| [隔夜 vs 日内收益](equities/overnight-vs-intraday.zh-CN.md) | 股票收益到底来自一天中的哪一时段？ | 🟡 中级 | ✅ |
| [配对交易](equities/pairs-trading.zh-CN.md) | 当两个「双胞胎」跑偏时，押它们重新靠拢。 | 🟢 入门 | ✅ |
| [基于 PCA 的统计套利](equities/pca-statistical-arbitrage.zh-CN.md) | 对冲掉市场隐藏因子，交易剩下的部分。 | 🔴 高级 | — |
| [做空兴趣信号](equities/short-interest.zh-CN.md) | 被大量做空的股票往往落后；被少量做空的还好。 | 🟡 中级 | — |

## [🌍 多资产](multi-asset/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [时间序列动量（趋势跟踪）](multi-asset/time-series-momentum.zh-CN.md) | 每个市场独立判断：一直在涨就做多，在跌就做空。 | 🟢 入门 | ✅ |
| [趋势过滤资产配置（10 个月均线）](multi-asset/trend-filter-asset-allocation.zh-CN.md) | 只有当某资产类别高于其 10 个月均线时才持有它。 | 🟢 入门 | ✅ |
| [双动量](multi-asset/dual-momentum.zh-CN.md) | 在美国与世界股票中挑更强的一个，且必须跑赢现金才买。 | 🟢 入门 | ✅ |
| [处处皆是价值 + 动量](multi-asset/value-and-momentum-everywhere.zh-CN.md) | 在每个资产类别里同时用便宜度和趋势；两者互相抵消风险。 | 🟡 中级 | — |
| [风险平价](multi-asset/risk-parity.zh-CN.md) | 跨资产类别平衡风险，而不是平衡金额。 | 🟢 入门 | ✅ |
| [波动率管理组合](multi-asset/volatility-targeting.zh-CN.md) | 市场剧烈时少承担风险，平静时多承担。 | 🟢 入门 | ✅ |
| [万圣节效应（「五月卖出」）](multi-asset/halloween-sell-in-may.zh-CN.md) | 股票的大部分收益来自 11 月到次年 4 月。 | 🟢 入门 | — |

## [🛢️ 商品](commodities/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [商品套利（期限结构）](commodities/commodity-term-structure.zh-CN.md) | 买入现货升水（backwardation）的商品，做空期货升水（contango）的。 | 🟡 中级 | — |
| [商品动量](commodities/commodity-momentum.zh-CN.md) | 持续上涨的商品往往还会再涨一段时间。 | 🟢 入门 | — |
| [商品偏度](commodities/commodity-skewness.zh-CN.md) | 做空「彩票型」商品，买入负偏度的商品。 | 🔴 高级 | — |

## [💱 外汇](currencies/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [外汇套利交易](currencies/fx-carry.zh-CN.md) | 借入低利率货币，投资高利率货币。 | 🟢 入门 | — |
| [美元套利](currencies/dollar-carry.zh-CN.md) | 根据美国利差做多或做空美元。 | 🟡 中级 | — |
| [货币动量](currencies/currency-momentum.zh-CN.md) | 持续升值的货币往往会继续升值。 | 🟢 入门 | — |
| [货币价值（PPP）](currencies/currency-value.zh-CN.md) | 买入相对公允价值的便宜货币，卖出昂贵的。 | 🟡 中级 | — |

## [🎢 期权与波动率](options-volatility/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [波动率风险溢价（卖出 put）](options-volatility/volatility-risk-premium.zh-CN.md) | 期权定价通常假设的波动比实际发生的大；卖方赚这个差价。 | 🟡 中级 | — |
| [VIX 期货基差](options-volatility/vix-futures-basis.zh-CN.md) | 交易 VIX 期货与现货 VIX 之间的价差。 | 🔴 高级 | — |
| [离散度交易](options-volatility/dispersion-trading.zh-CN.md) | 卖出指数波动率、买入个股波动率：押注相关性。 | 🔴 高级 | — |

## [🪙 加密](crypto/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [加密趋势跟踪](crypto/crypto-trend-following.zh-CN.md) | 比特币和以太坊有趋势时顺势持有，没有趋势时离场观望。 | 🟢 入门 | ✅ |
| [加密因子（规模、动量）](crypto/crypto-cross-sectional-factors.zh-CN.md) | 在加密资产的横截面上，小币和近期赢家曾获得过溢价。 | 🟡 中级 | — |
| [资金费率套利 / 现货与合约基差](crypto/funding-rate-basis.zh-CN.md) | 持有现货、做空永续合约，收取资金费。 | 🟡 中级 | — |

## [⚡ 市场微观结构与高频交易](market-microstructure/README.zh-CN.md)

| 策略 | 一句话 | 难度 | 代码 |
|---|---|---|---|
| [做市（Avellaneda–Stoikov）](market-microstructure/market-making.zh-CN.md) | 双边报价，赚取买卖价差，管理好库存。 | 🔴 高级 | — |
| [订单流 / 订单簿失衡](market-microstructure/order-book-imbalance.zh-CN.md) | 盘口顶部的买盘压力更多，往往先于上涨出现。 | 🔴 高级 | — |
| [最优执行（VWAP / 实施落差）](market-microstructure/optimal-execution.zh-CN.md) | 如何买入一个大仓位又不把价格推高。 | 🟡 中级 | — |
| [预测市场错价](market-microstructure/prediction-market-mispricing.zh-CN.md) | 价格就是概率：当你的概率更优时交易。 | 🟡 中级 | — |

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
