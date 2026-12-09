<sub>[回测](README.zh-CN.md) · [English](pitfalls.md)</sub>

# ⚠️ 回测的 12 个陷阱

每一个都曾让某个策略在纸面上光彩夺目，实盘却亏钱。对每一条：**是什么**、**如何发现**、**怎么修**。

---

## 1. 前视偏差（Look-ahead bias）

**是什么：** 使用了当时还拿不到的信息：用今天的收盘价在今天收盘交易、用全样本均值去标准化信号、在财报公布前就用上财报。

**如何发现：** 资金曲线平滑得可疑；加入一天延迟后业绩崩塌。

**怎么修：** 把信号整体后移一根 K 线（`weights.shift(1)`），所有统计量都用滚动/扩展窗口计算，基本面数据按其披露延迟滞后。quants.md 上的 [lookahead-bias-check 钩子](https://quants.md/hooks/lookahead-bias-check/) 能在 Claude Code 里自动标出有风险的代码行。

## 2. 幸存者偏差（Survivorship bias）

**是什么：** 只在**今天**还存在的资产上测试。你不知不觉地丢掉了每一家破产或退市的公司、每一个归零的币。

**如何发现：** 你的股票池是「当前标普 500 成分股」或「今天的市值前 100 的币」。

**怎么修：** 使用时点成分股名单和包含已死亡资产的数据。如果做不到，至少要清楚你的结果偏乐观，并大致知道偏多少。

## 3. 忽略交易成本

**是什么：** 假设你能以收盘价免费成交。

**怎么修：** 每笔交易都收取手续费 + 半个买卖价差 + 滑点；做空加借券费，杠杆/永续加资金费率。然后把成本估计**翻倍**，看优势是否还在。高换手策略（[短期反转](../strategies/equities/short-term-reversal.zh-CN.md)）的生死就在此一举。

## 4. 不现实的成交与容量

**是什么：** 假设你能以报价成交任意规模、限价单只要价格触及就成交、能自由交易流动性差的股票。

**怎么修：** 把单笔规模限制在日成交量的一小部分，建模[市场冲击](https://hft.md/formulas/market-making/square-root-impact/)，假设限价单只有在价格**穿过**时才成交。

## 5. 数据窥探 / p-hacking

**是什么：** 尝试大量变体（回看期、阈值、股票池）然后报告最好的那个。试得够多，噪音总能产生一个赢家。

**如何发现：** 策略的参数古怪地具体（37 天回看、RSI = 23）。

**怎么修：** 先写下假设，统计尝试过的每一个变体，要求 t > 3 而不是 t > 2，并偏好整数/默认参数。见[多重检验](../foundations/statistics.md#multiple-testing-the-silent-killer)。

## 6. 过拟合（Overfitting）

**是什么：** 一个灵活到能记住你特定样本里噪音的模型。它是数据窥探的近亲。

**怎么修：** 减少参数、正则化、[walk-forward 测试](https://quants.md/commands/walkforward/)，并检查邻近参数值上的表现（稳健的优势会形成平台，而不是尖峰）。📘 [偏差–方差课程](https://hft.md/learn/bias-variance/)

## 7. 没有样本外测试

**是什么：** 在同一份数据上调参又评估。

**怎么修：** 拆成训练集 → 验证集 → **未碰过的留出集**。留出集只看一次。本仓库的脚本会自动打印留出集统计。

## 8. 样本太短或只覆盖单一市况

**是什么：** 五年的牛市只能告诉你策略在牛市里表现如何。

**怎么修：** 至少包含一次崩盘和一段横盘；检查子区间统计；记住 t ≈ 夏普 × √年数。

## 9. 坏数据

**是什么：** 未复权的拆股、缺失的交易日、陈旧价格、坏 tick、资产间时区不匹配。

**怎么修：** 画出原始数据；检查次日反转的 > 30% 跳变；对齐时间戳；收益计算用复权价。

## 10. 忽略风险

**是什么：** 只看总收益。一个年化 30%、回撤 −70% 的策略，根本不是你会一直拿住的策略。

**怎么修：** 看[最大回撤](https://hft.md/formulas/risk/max-drawdown/)、最差月份、underwater 时长和[期望损失](https://hft.md/formulas/risk/expected-shortfall/)。见[指标](metrics.zh-CN.md)。

## 11. 隐藏的杠杆与 beta

**是什么：** 一个「市场中性」策略其实偷偷做多市场，或者一个看起来很棒的策略只是 2 倍杠杆的指数敞口。

**怎么修：** 把策略收益对市场和常见因子做回归；报告 [alpha 与 beta](../foundations/statistics.md#regression)。

## 12. 假设过去会重演

**是什么：** 优势在公开后会衰减、变得拥挤，或在市场结构变化时消失。

**怎么修：** 为优势**为什么**存在、**谁**在对手方准备一个经济学解释；上线前设好熔断规则；预期实盘表现低于回测。

---

## 最快的健全性测试

在**随机数据**上跑你的策略。本仓库每个脚本都支持 `--synthetic`。如果它在噪音上表现惊人，你的回测有 bug（通常是第 1 条）。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Here%20is%20a%20list%20of%2012%20backtesting%20pitfalls%3A%20look-ahead%20bias%2C%20survivorship%20bias%2C%20missing%20costs%2C%20unrealistic%20fills%2C%20data%20snooping%2C%20overfitting%2C%20no%20out-of-sample%20test%2C%20short%20samples%2C%20bad%20data%2C%20ignoring%20risk%2C%20hidden%20leverage%2C%20assuming%20the%20past%20repeats.%20For%20each%2C%20write%20a%203-line%20Python%20check%20or%20test%20I%20can%20add%20to%20a%20pandas%20backtest%20to%20detect%20it.%20Keep%20it%20practical.)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
