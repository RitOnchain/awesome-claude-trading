# 📅 30 天计划

每天专注一小时。每天都有**一件要读或要看的东西**、**一件要做的事**，通常还有**一个 Claude 按钮**帮你学得更快。边做边勾选（fork 仓库后编辑这个文件，或复制到你的笔记里）。

> [!NOTE]
> 掉队了？往前跳。连贯比完美更重要。完整参考是[学习地图](README.zh-CN.md)。

## 第 1 周 · 概率直觉

- [ ] **第 1 天**：读[阶段 0](README.md#stage-0--orientation-day-1)。用一段话写下你为什么想学这个。
- [ ] **第 2 天**：hft.md 上的[贝叶斯定理](https://hft.md/learn/bayes/)。做 [hft.md 首页](https://hft.md)上的「先猜一猜」谜题。
- [ ] **第 3 天**：[期望值](https://hft.md/learn/expectation/)。[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%205%20trading-flavoured%20expected%20value%20problems%2C%20one%20at%20a%20time%2C%20including%20costs.%20Wait%20for%20my%20answer%20each%20time.)
- [ ] **第 4 天**：[方差](https://hft.md/learn/variance/)和[为什么波动率随 √t 缩放](https://hft.md/formulas/time-series/volatility-scaling/)。
- [ ] **第 5 天**：[分布](https://hft.md/learn/distributions/)。读[厚尾](../foundations/probability.md#distributions-and-fat-tails)。
- [ ] **第 6 天**：[相关性](https://hft.md/learn/correlation/)。读[分散化](https://hft.md/formulas/risk/diversification/)。
- [ ] **第 7 天**：复习。[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Quiz%20me%20with%2010%20mixed%20questions%20on%20Bayes%2C%20expected%20value%2C%20variance%2C%20distributions%20and%20correlation%20for%20trading.%20One%20at%20a%20time%3B%20keep%20score.)

## 第 2 周 · 统计与 Python

- [ ] **第 8 天**：安装 Python 并运行第一个脚本：[code/README.md](../code/README.zh-CN.md)。
- [ ] **第 9 天**：[大数定律与中心极限定理](https://hft.md/learn/lln-clt/)。为什么一个幸运年说明不了什么。
- [ ] **第 10 天**：[置信区间](https://hft.md/learn/confidence-intervals/) + [t 统计量](https://hft.md/formulas/statistics/t-statistic/)。
- [ ] **第 11 天**：[回归](https://hft.md/learn/regression/)。用 Python 计算一只股票的 beta。
- [ ] **第 12 天**：数据日：[数据源](../tools/data-sources.zh-CN.md)。下载 SPY、TLT、GLD；计算收益、波动、相关性、回撤。
- [ ] **第 13 天**：[时间序列基础](../foundations/time-series.zh-CN.md)：自相关、均值回归、波动率聚集。
- [ ] **第 14 天**：复习并休息。快速浏览[术语表](../glossary.zh-CN.md)。

## 第 3 周 · 策略

- [ ] **第 15 天**：[策略家族](../strategies/README.md#families-at-a-glance)。每笔交易的对手方是谁？
- [ ] **第 16 天**：[时间序列动量](../strategies/multi-asset/time-series-momentum.zh-CN.md)。运行 `python code/strategies/time_series_momentum.py`。
- [ ] **第 17 天**：[横截面动量](../strategies/equities/cross-sectional-momentum.zh-CN.md)。运行它的脚本。
- [ ] **第 18 天**：[价值](../strategies/equities/value-book-to-market.zh-CN.md) + [质量](../strategies/equities/quality-profitability.zh-CN.md)。
- [ ] **第 19 天**：[低波动](../strategies/equities/low-volatility.zh-CN.md)。运行脚本；比较夏普，不是 CAGR。
- [ ] **第 20 天**：[外汇套利](../strategies/currencies/fx-carry.zh-CN.md) + [波动率风险溢价](../strategies/options-volatility/volatility-risk-premium.zh-CN.md)：「卖保险」。
- [ ] **第 21 天**：[配对交易](../strategies/equities/pairs-trading.zh-CN.md)。在你选的两个标的上跑一下。

## 第 4 周 · 回测、风险、Claude

- [ ] **第 22 天**：[回测的 12 个陷阱](../backtesting/pitfalls.zh-CN.md)。
- [ ] **第 23 天**：[关键指标](../backtesting/metrics.zh-CN.md)。用 `--synthetic` 跑任意策略。它在噪音上「有效」吗？
- [ ] **第 24 天**：[上线前清单](../backtesting/checklist.zh-CN.md)。把它应用到一个脚本上。
- [ ] **第 25 天**：[仓位管理](../risk/position-sizing.zh-CN.md) + [凯利公式](../risk/kelly.zh-CN.md) + [hft.md 凯利课程](https://hft.md/learn/kelly/)。
- [ ] **第 26 天**：[回撤与崩盘](../risk/drawdowns-and-crashes.zh-CN.md) + [hft.md 崩盘指南](https://hft.md/crash/)。
- [ ] **第 27 天**：[Claude Code 设置](../claude/getting-started.zh-CN.md)。在 Claude Code 里打开本仓库，试试 `/learn`。
- [ ] **第 28 天**：[工作流：想法 → 规格 → 回测](../claude/workflows.zh-CN.md)。为你的想法写一份规格。
- [ ] **第 29 天**：用留出集回测你的想法。问问怀疑者：[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Act%20as%20a%20hostile%20quant%20reviewer.%20I%27ll%20paste%20my%20backtest%20code%20and%20results%3B%20give%20pass%2Ffix%2Freject%20with%20reasons%20and%20the%20next%203%20tests%20to%20run.)
- [ ] **第 30 天**：写下你的模拟交易规则：单日最大亏损、退出标准、什么会证明你错了。🎉

**完成了？** 把第 30 天的回测图发到 𝕏 并标记 **[@RitOnchain](https://x.com/RitOnchain)**。我会分享做得好的。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
