<sub>[Claude 交易](README.zh-CN.md) · [English](workflows.md)</sub>

# 🔁 用 Claude 做研究的工作流

一条可重复的流水线，从模糊的想法走到你被允许做模拟盘的策略。每一步都有一个提示词（claude.ai），在可用的地方还有 [quants.md](https://quants.md) 上对应的 Claude Code 组件。

```mermaid
flowchart LR
    A[1 · 想法 → 规格] --> B[3 · 回测]
    P[2 · 论文 → 规则] --> B
    B --> C[4 · Walk-forward]
    C --> D[5 · 怀疑者审查]
    D -->|修复| B
    D -->|通过| E[6 · 模拟盘]
    E --> F[7 · 复盘与日志]
    F -->|满足条件| G[小额实盘]
```

---

## 1. 想法 → 规格

把「买正在涨的东西」变成精确、可测试的规则：股票池、信号、入场、出场、仓位、再平衡、成本，以及什么会证明它是错的。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Help%20me%20turn%20a%20trading%20idea%20into%20a%20one-page%20strategy%20spec.%20Ask%20me%20one%20question%20at%20a%20time%20about%3A%20universe%2C%20signal%20%28exact%20formula%29%2C%20entry%2C%20exit%2C%20position%20sizing%2C%20rebalance%20frequency%2C%20costs%2C%20data%20source%2C%20benchmark%2C%20and%20what%20result%20would%20make%20me%20reject%20the%20idea.%20When%20done%2C%20output%20the%20full%20spec%20in%20markdown.)

🧰 quants.md 上的 [/strategy-spec](https://quants.md/commands/strategy-spec/) 会在 Claude Code 里完成这件事。

## 2. 论文 → 规则

读一篇研究论文（或一条病毒式传播的帖子），提取精确的规则、标注假设和复现计划。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27ll%20paste%20a%20quant%20research%20paper%20%28or%20its%20abstract%20and%20method%20section%29.%20Extract%3A%20the%20exact%20trading%20rules%2C%20the%20data%20and%20universe%20used%2C%20the%20sample%20period%2C%20reported%20performance%20%28Sharpe%2C%20returns%2C%20t-stats%29%2C%20every%20assumption%20I%27d%20have%20to%20make%20to%20replicate%20it%2C%20the%20economic%20story%20for%20why%20it%20works%2C%20and%20a%20replication%20plan%20with%20an%20out-of-sample%20test.%20Flag%20anything%20that%20smells%20like%20data%20mining.%20Wait%20for%20me%20to%20paste.)

🧰 quants.md 上的 [strategy-from-paper 技能](https://quants.md/skills/strategy-from-paper/) · [x2strategy](https://quants.md/skills/x2strategy/)

## 3. 回测

用诚实的默认设置实现规格：下一根 K 线成交、计入成本、留出集。

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20backtesting%2Fchecklist.md%20and%20code%2Fqtlib.py.%20Ask%20me%20for%20my%20strategy%20spec%20%28or%20use%20my-strategy-spec.md%20if%20it%20exists%29.%20Implement%20the%20strategy%20as%20a%20new%20script%20in%20code%2Fstrategies%2F%20using%20qtlib%2C%20run%20it%20with%20--synthetic%20first%20and%20then%20with%20real%20data%2C%20and%20show%20me%20the%20results%20table.&repo=RitOnchain%2Fawesome-claude-trading)

🧰 [/backtest](https://quants.md/commands/backtest/) · [honest-backtest 技能](https://quants.md/skills/honest-backtest/) · [lookahead-bias-check 钩子](https://quants.md/hooks/lookahead-bias-check/)

## 4. Walk-forward（滚动前推）

只用过去的数据选参数，向前推进，重复，再把样本外的片段拼成一条曲线。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20a%20walk-forward%20optimisation%20in%20Python%20for%20a%20moving-average%20crossover%20strategy%3A%20train%20window%203%20years%2C%20test%20window%201%20year%2C%20rolling%20forward%3B%20at%20each%20step%20choose%20the%20fast%2Fslow%20lengths%20that%20maximised%20Sharpe%20in%20the%20train%20window%2C%20then%20apply%20them%20to%20the%20next%20test%20window%20only.%20Stitch%20all%20test%20windows%20into%20one%20equity%20curve%20and%20compare%20it%20with%20the%20in-sample%20optimised%20curve.%20Explain%20the%20gap.)

🧰 quants.md 上的 [/walkforward](https://quants.md/commands/walkforward/)

## 5. 怀疑者审查

一个独立的、带着敌意的审查者，最好是一个没写过这段代码的全新 Claude 会话。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=You%20are%20a%20skeptical%20PM%20at%20a%20quant%20fund.%20I%20will%20paste%20a%20strategy%20spec%2C%20code%20and%20results.%20Hunt%20for%20look-ahead%2C%20survivorship%2C%20missing%20costs%2C%20impossible%20fills%2C%20overfitting%2C%20regime%20dependence%20and%20hidden%20beta.%20Output%3A%20verdict%20%28pass%20%2F%20fix%20%2F%20reject%29%2C%20the%20top%205%20issues%20ranked%20by%20severity%2C%20and%20the%20exact%20tests%20to%20run.%20Do%20not%20be%20polite.%20Wait%20for%20me%20to%20paste.)

🧰 quants.md 上的 [backtest-skeptic 代理](https://quants.md/agents/backtest-skeptic/)

## 6. 模拟盘

把策略接到模拟账户，使用幂等订单、单日亏损熔断和日志。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Design%20a%20paper-trading%20setup%20for%20my%20daily-rebalanced%20strategy%20using%20a%20broker%27s%20paper%20account%20API%20%28e.g.%20Alpaca%29.%20Include%3A%20a%20daily%20scheduler%2C%20computing%20target%20weights%2C%20diffing%20against%20current%20positions%2C%20idempotent%20order%20submission%2C%20a%20daily-loss%20kill%20switch%2C%20logging%20every%20order%20and%20fill%20to%20a%20CSV%2C%20and%20an%20end-of-day%20report.%20Give%20me%20the%20Python%20skeleton%20with%20clear%20TODOs%20and%20explain%20the%20failure%20modes.)

🧰 [paper-trading-runbook 技能](https://quants.md/skills/paper-trading-runbook/) · [Alpaca 工具](https://quants.md/brokers/alpaca/) · [Safe-start stack](https://quants.md/collections/#safe-start) · 先读 [护栏](guardrails.zh-CN.md)

## 7. 复盘与日志

把实盘/模拟盘的成交与回测对比，追踪滑点和错误，每天写一条教训。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Create%20a%20trade-journal%20template%20%28CSV%20columns%20%2B%20a%20markdown%20daily%20review%29%20for%20a%20systematic%20trader%3A%20planned%20vs%20actual%20entry%2C%20slippage%20in%20bps%2C%20R-multiple%2C%20rule%20followed%20yes%2Fno%2C%20mistake%20category%2C%20emotion%2C%20and%20one%20lesson.%20Then%20write%20the%20Python%20that%20summarises%20win%20rate%2C%20expectancy%2C%20average%20slippage%20and%20my%203%20most%20costly%20mistakes%20from%20that%20CSV.)

🧰 quants.md 上的 [/trade-journal](https://quants.md/commands/trade-journal/) · [post-trade-reviewer 代理](https://quants.md/agents/post-trade-reviewer/)

---

## 毕业规则（开始前先写好你自己的）

> 只有当我完成 **≥ 30 笔模拟交易**（或 2 个月），模拟盘夏普在回测的一半以内，平均滑点低于我的成本假设，最近 2 周零次违反规则，且仓位小到即使熔断全亏也低于我净资产的 2%，我才转实盘。

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
