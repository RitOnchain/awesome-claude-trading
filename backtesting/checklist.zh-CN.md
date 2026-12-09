<sub>[回测](README.zh-CN.md) · [English](checklist.md)</sub>

# ✅ 回测上线前检查清单

把它复制进你的项目，在相信任何一个结果之前，逐条诚实勾选。

### 假设
- [ ] 在跑任何测试**之前**，我就写下了这个想法及其经济学理由
- [ ] 我能说出交易的对手方是谁、以及他们为什么会接受亏损
- [ ] 参数是整数/默认值，或者只在训练数据上选定

### 数据
- [ ] 价格已针对拆股和分红做过复权
- [ ] 股票池是时点（point-in-time）数据（包含已退市/已死亡资产），或已注明偏差
- [ ] 基本面/事件数据按其**公布**日期使用
- [ ] 我画过原始数据图，检查过坏 tick 和缺口
- [ ] 所有资产的时间戳已对齐（时区、收盘时间）

### 模拟
- [ ] 信号只使用过去的数据（滚动/扩展窗口）
- [ ] 交易在信号出现后的**下一根** K 线执行
- [ ] 每笔交易都计入手续费 + 点差 + 滑点
- [ ] 做空计入借券费；杠杆/永续计入资金费率
- [ ] 仓位规模相对日成交量是现实的
- [ ] 限价单只在价格**穿过**时成交

### 评估
- [ ] 我同时报告**净**收益和**毛**收益
- [ ] 我有一份未碰过的留出集（hold-out），且只看过一次
- [ ] t 值 ≥ 2（试过很多变体则要求 ≥ 3），并且我统计了变体数量
- [ ] 结果在子区间和邻近参数上都成立（是平台，不是尖峰）
- [ ] 我检查过 beta/因子暴露，确保「alpha」不只是市场敞口
- [ ] 最大回撤和 underwater 时长是我真能扛过去的
- [ ] 成本翻倍不会消灭优势
- [ ] 策略在随机数据上**不会**表现亮眼（`--synthetic`）

### 模拟盘之前
- [ ] 写好的熔断规则（最大回撤、最大单日亏损、什么证明我错了）
- [ ] 已确定仓位规则（[仓位指南](../risk/position-sizing.zh-CN.md)）
- [ ] 如果 Claude 能接触券商，已装好护栏（[guardrails](../claude/guardrails.zh-CN.md)）

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20backtesting%2Fchecklist.md.%20Then%20audit%20code%2Fstrategies%2Fmomentum_cross_sectional.py%20against%20every%20item%20in%20the%20checklist%2C%20mark%20each%20as%20pass%20%2F%20fail%20%2F%20not%20applicable%20with%20a%20one-line%20reason%2C%20and%20propose%20concrete%20code%20changes%20for%20every%20fail.&repo=RitOnchain%2Fawesome-claude-trading)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
