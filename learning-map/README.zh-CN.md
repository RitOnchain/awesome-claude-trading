# 🗺️ 学习地图

从零到安全运行一个策略的七个阶段。每个阶段都列出**要学什么**、**去哪学**（本仓库 + [hft.md](https://hft.md) 上的免费 3D 课程）、**一条学得更快的 Claude 提示词**，以及一个**检查点**，让你知道什么时候可以继续往前走。

> [!TIP]
> 时间紧？跟着 **[30 天计划](30-day-plan.zh-CN.md)** 走：每天专注一小时。

```mermaid
flowchart TD
    S0[阶段 0 · 入门] --> S1[阶段 1 · 数学]
    S1 --> S2[阶段 2 · 市场与数据]
    S2 --> S3[阶段 3 · 策略]
    S3 --> S4[阶段 4 · 回测]
    S4 --> S5[阶段 5 · 风险与仓位]
    S5 --> S6[阶段 6 · Claude 研究台]
    S6 --> S7[阶段 7 · 模拟 → 实盘]
    S1 -.-> IP[🎯 面试准备]
    S3 -.-> OC[🪙 链上量化]
```

| 阶段 | 时间 | 你将能够…… |
|---|---|---|
| [0 · 入门](#stage-0--orientation-day-1) | 1 天 | 说清系统化交易是什么、不是什么 |
| [1 · 数学](#stage-1--the-maths-you-actually-need-weeks-12) | 2 周 | 用期望值、方差、相关性、回归来推理 |
| [2 · 市场与数据](#stage-2--markets-and-data-week-3) | 1 周 | 载入价格、计算收益、避开基本的数据陷阱 |
| [3 · 策略](#stage-3--strategies-weeks-45) | 2 周 | 解释主要的策略族，以及它们为什么可能赚钱 |
| [4 · 回测](#stage-4--backtesting-without-lying-week-6) | 1 周 | 做一次不自欺的回测 |
| [5 · 风险与仓位](#stage-5--risk-and-position-sizing-week-7) | 1 周 | 定好仓位，让一段连亏也不会把你打爆 |
| [6 · Claude 研究台](#stage-6--your-claude-research-desk-week-8) | 1 周 | 用 Claude Code 把想法变成可测试的规格 |
| [7 · 模拟 → 实盘](#stage-7--paper-trading-then-small-and-live-ongoing) | 长期 | 带护栏地模拟盘，然后小仓位实盘 |

---

## 阶段 0 · 入门（第 1 天）

**目标：** 先理解这个游戏，再学招式。

- 系统化交易 = 把规则写下来并遵守，而不是凭感觉交易。
- 「优势（edge）」是**扣除成本后**微小但可重复的有利条件。大多数公开的优势都比看起来小。
- 早期最大的风险是**骗自己**（糟糕的回测）和**仓位过重**（爆仓），而不是选了「错」的策略。

**阅读：** [策略族一览](../strategies/README.md#families-at-a-glance) · [12 个回测陷阱](../backtesting/pitfalls.zh-CN.md)（略读）· [术语表](../glossary.zh-CN.md)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20brand%20new%20to%20quantitative%20trading.%20In%20under%20600%20words%20explain%3A%20what%20systematic%20trading%20is%2C%20what%20an%20%22edge%22%20is%2C%20why%20most%20retail%20traders%20lose%20money%2C%20and%20the%205%20most%20important%20habits%20of%20people%20who%20survive%20long%20enough%20to%20get%20good.%20Use%20plain%20English%20and%20one%20analogy.)

✅ **检查点：** 你能用两句话解释，为什么一个回测里年赚 40% 的策略，实盘大概不会年赚 40%。

---

## 阶段 1 · 你真正需要的数学（第 1–2 周）

**目标：** 概率和统计的直觉，而不是数学学位。

| 主题 | 这里读 | 交互课程（hft.md） |
|---|---|---|
| 贝叶斯定理 | [概率](../foundations/probability.md#bayes-theorem) | [第 01 课](https://hft.md/learn/bayes/) |
| 期望值 | [概率](../foundations/probability.md#expected-value) | [第 02 课](https://hft.md/learn/expectation/) |
| 方差与波动率 | [概率](../foundations/probability.md#variance-and-volatility) | [第 03 课](https://hft.md/learn/variance/) |
| 分布与厚尾 | [概率](../foundations/probability.md#distributions-and-fat-tails) | [第 04 课](https://hft.md/learn/distributions/) |
| 相关性 | [概率](../foundations/probability.md#correlation) | [第 05 课](https://hft.md/learn/correlation/) |
| 大数定律与 CLT | [统计](../foundations/statistics.md#law-of-large-numbers-and-the-clt) | [第 06 课](https://hft.md/learn/lln-clt/) |
| 置信区间与 t 统计量 | [统计](../foundations/statistics.md#confidence-intervals-and-t-statistics) | [第 07 课](https://hft.md/learn/confidence-intervals/) |
| 回归 | [统计](../foundations/statistics.md#regression) | [第 10 课](https://hft.md/learn/regression/) |

可选深入：[时间序列](../foundations/time-series.zh-CN.md) · [机器学习](../foundations/machine-learning.zh-CN.md) · [期权数学](../foundations/options-math.zh-CN.md) · [全部 94 个 3D 公式](https://hft.md/formulas/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20probability%20tutor%20for%20trading.%20Give%20me%2010%20short%20problems%20that%20build%20from%20coin%20flips%20to%20expected%20value%20of%20a%20trade%20with%20costs%2C%20to%20variance%20of%20a%20portfolio%20of%20two%20correlated%20assets.%20Give%20one%20problem%20at%20a%20time%2C%20wait%20for%20my%20answer%2C%20then%20explain%20the%20solution%20and%20the%20trading%20intuition.)

✅ **检查点：** 你能算出一个赌注的期望值，解释波动率为什么按 √时间 缩放，并说出 t 统计量 1.0 与 3.0 分别意味着什么。

---

## 阶段 2 · 市场与数据（第 3 周）

**目标：** 了解你的工具，把干净的数据导入 Python。

- 工具：股票、ETF、期货、期权、外汇、永续合约。你实际买的是什么。
- 简单收益 vs 对数收益、复权价格、拆股与分红（[hft.md 公式](https://hft.md/formulas/time-series/simple-vs-log-returns/)）
- 免费数据：[数据源](../tools/data-sources.zh-CN.md) · 券商/API：[券商与 API](../tools/brokers-and-apis.zh-CN.md)
- 配置 Python：[code/README.md](../code/README.zh-CN.md)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20a%20beginner-friendly%20Python%20script%20using%20yfinance%20and%20pandas%20that%20downloads%2010%20years%20of%20daily%20prices%20for%20SPY%2C%20TLT%20and%20GLD%2C%20computes%20daily%20simple%20and%20log%20returns%2C%20annualised%20volatility%2C%20the%20correlation%20matrix%20and%20the%20max%20drawdown%20of%20each%2C%20and%20prints%20a%20tidy%20table.%20Explain%20each%20line%20in%20a%20comment.%20Then%20list%205%20data%20traps%20%28adjustments%2C%20gaps%2C%20survivorship...%29%20I%20should%20watch%20for.)

✅ **检查点：** 你能下载价格、计算收益、波动率、相关性和回撤，并知道为什么用未复权价格会毁掉回测。

---

## 阶段 3 · 策略（第 4–5 周）

**目标：** 理解策略**为什么**赚钱，而不只是它们**做什么**。

先学这六个（覆盖了大多数策略族）：

1. [时间序列动量](../strategies/multi-asset/time-series-momentum.zh-CN.md)：趋势
2. [横截面动量](../strategies/equities/cross-sectional-momentum.zh-CN.md)：相对强弱
3. [价值](../strategies/equities/value-book-to-market.zh-CN.md)：便宜
4. [低波动](../strategies/equities/low-volatility.zh-CN.md)：防御
5. [外汇套利](../strategies/currencies/fx-carry.zh-CN.md)：套利 / 崩盘风险
6. [配对交易](../strategies/equities/pairs-trading.zh-CN.md)：相对价值

然后浏览[完整的 44 个策略库](../strategies/README.zh-CN.md)。凡带 ✅ 的都可以跑代码。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20the%20difference%20between%20risk-premium%20strategies%20%28you%20get%20paid%20for%20bearing%20a%20risk%29%2C%20behavioural%20anomalies%20%28you%20exploit%20others%27%20mistakes%29%20and%20structural%20edges%20%28you%20get%20paid%20for%20providing%20a%20service%20like%20liquidity%29.%20Give%203%20examples%20of%20each%20from%20quant%20trading%2C%20and%20for%20each%20explain%20what%20would%20make%20the%20edge%20disappear.)

✅ **检查点：** 对任意策略页，你都能说出交易的另一方是谁、他们为什么愿意认亏。

---

## 阶段 4 · 不自欺的回测（第 6 周）

**目标：** 一个你愿意拿自己的钱去相信的回测。

- 读：[12 个陷阱](../backtesting/pitfalls.zh-CN.md) → [指标](../backtesting/metrics.zh-CN.md) → [起飞前检查清单](../backtesting/checklist.zh-CN.md)
- 跑：`python code/strategies/momentum_cross_sectional.py --synthetic`，然后在随机数据上试一个策略。如果它在随机数据上表现很好，那说明有问题。
- 数学：[第 09 课 · 偏差–方差](https://hft.md/learn/bias-variance/)（为什么过拟合会发生）
- Claude Code：quants.md 上的 [/backtest](https://quants.md/commands/backtest/) · [/walkforward](https://quants.md/commands/walkforward/) · [backtest-skeptic Agent](https://quants.md/agents/backtest-skeptic/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27ll%20paste%20a%20backtest%20result%20and%20my%20code.%20Act%20as%20a%20hostile%20reviewer%20at%20a%20quant%20fund.%20Check%20for%20look-ahead%20bias%2C%20survivorship%20bias%2C%20unrealistic%20fills%2C%20missing%20costs%2C%20data-snooping%20and%20too-short%20samples.%20Give%20me%20a%20verdict%20%28pass%20%2F%20fix%20%2F%20reject%29%20and%20the%203%20tests%20I%20must%20run%20next.%20Wait%20for%20me%20to%20paste.)

✅ **检查点：** 你能列出回测说谎的 8 种方式，并且你自己的回测使用了次根成交、成本和留出样本。

---

## 阶段 5 · 风险与仓位管理（第 7 周）

**目标：** 活下来。收益是之后的事。

- 读：[仓位管理](../risk/position-sizing.zh-CN.md) · [凯利公式](../risk/kelly.zh-CN.md) · [回撤与崩盘](../risk/drawdowns-and-crashes.zh-CN.md)
- 数学：[第 20 课 · 凯利](https://hft.md/learn/kelly/) · [破产风险](https://hft.md/formulas/risk/risk-of-ruin/) · [顶级基金如何在崩盘中生存](https://hft.md/crash/)
- 跑：`python code/strategies/volatility_targeting.py --synthetic`

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=My%20account%20is%20%2410%2C000.%20Teach%20me%20fixed-fractional%20sizing%2C%20volatility-based%20sizing%20and%20half-Kelly%20with%20a%20worked%20numeric%20example%20for%20a%20strategy%20with%20a%2055%25%20win%20rate%2C%20average%20win%201.2R%20and%20average%20loss%201R.%20Show%20the%20risk%20of%20a%2030%25%20drawdown%20under%20each%2C%20and%20recommend%20a%20sane%20default%20for%20a%20beginner.)

✅ **检查点：** 下单前你就知道每笔、每天和总的最大亏损，并明白为什么满凯利太激进。

---

## 阶段 6 · 你的 Claude 研究台（第 8 周）

**目标：** 把 Claude Code 当作研究助手，又不让它伤到你。

- [Claude Code 入门](../claude/getting-started.zh-CN.md) → [工作流](../claude/workflows.zh-CN.md) → [提示词](../claude/prompts.zh-CN.md)
- 加入数据/券商工具：[MCP 服务器、技能与 Agent](../claude/mcp-skills-agents.zh-CN.md)（精选自 [quants.md](https://quants.md)）
- 在连接任何券商**之前**先装好护栏：[安全护栏](../claude/guardrails.zh-CN.md)
- 把 [CLAUDE.md 模板](../claude/templates/CLAUDE.zh-CN.md) 放进你的项目

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20claude%2Fworkflows.md.%20Then%20take%20me%20through%20workflow%201%20%28idea%20to%20spec%29%20for%20a%20simple%20trend-following%20idea%20on%20SPY%2C%20TLT%20and%20GLD.%20Ask%20me%20one%20question%20at%20a%20time%2C%20write%20the%20spec%20to%20my-strategy-spec.md%2C%20and%20then%20implement%20and%20run%20the%20backtest%20in%20a%20new%20file%20using%20code%2Fqtlib.py.&repo=RitOnchain%2Fawesome-claude-trading)

✅ **检查点：** 你已经在 Claude Code 里把一句想法变成了书面的规格、带留出样本的回测，以及一次怀疑者评审。

---

## 阶段 7 · 模拟盘，然后小仓位实盘（长期）

**目标：** 以很小的代价，发现回测与现实之间的差距。

- 至少模拟盘几周（或 30+ 笔交易）。把成交和滑点与回测的假设对比。
- 保持交易日志：quants.md 上的 [/trade-journal](https://quants.md/commands/trade-journal/) 命令和 [post-trade-reviewer Agent](https://quants.md/agents/post-trade-reviewer/) 有帮助。
- 实盘用一个小到情绪上无所谓的仓位。只有当实盘与模拟盘一致时再放大。
- 保持钩子开启：[paper-only-guard](https://quants.md/hooks/paper-only-guard/)、[max-order-size](https://quants.md/hooks/max-order-size/)、[trade-audit-log](https://quants.md/hooks/trade-audit-log/)。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20me%20a%20paper-trading%20to%20live-trading%20graduation%20checklist%20for%20a%20systematic%20strategy%3A%20what%20to%20measure%20during%20paper%20trading%2C%20minimum%20sample%20size%2C%20which%20differences%20vs%20the%20backtest%20are%20acceptable%2C%20kill-switch%20rules%2C%20and%20the%20exact%20conditions%20under%20which%20I%27m%20allowed%20to%20double%20my%20size.)

✅ **检查点：** 在实盘**之前**，你已经写好了退出标准（何时停掉策略）。

---

## 🎯 支线任务：量化面试

目标是 Jane Street、Citadel、Optiver、HRT、SIG？→ **[面试准备](../interview-prep/README.zh-CN.md)**，再加上 [hft.md 题库](https://hft.md/questions/)（50 道真题配模拟器）和 [Jane Street 资源列表](https://hft.md/jane-street/)。

## 🪙 支线任务：链上量化

加密原生玩家？→ **[链上量化](../onchain/README.zh-CN.md)**：资金费率、基差、AMM、MEV、链上数据与预测市场。

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
