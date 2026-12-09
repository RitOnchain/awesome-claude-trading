# 🧯 回测，但别自欺欺人

回测是对「本来会发生什么」的模拟。它是量化交易里最有用的工具，也是最危险的：有用是因为又快又便宜，危险是因为你很容易做出一个看起来惊艳、却毫无意义的回测。

| 页面 | 你将学到 |
|---|---|
| [⚠️ 12 个陷阱](pitfalls.zh-CN.md) | 每一种常见的「回测说谎」方式，以及各自的解法 |
| [📏 真正重要的指标](metrics.zh-CN.md) | 夏普、回撤、换手率、t 统计量，以及该忽略哪些 |
| [✅ 起飞前检查清单](checklist.zh-CN.md) | 信任一个结果之前要做的 25 项检查 |

## 三条黄金法则

1. **只用当时能拿到的信息。** 第 *t* 天的信号在第 *t+1* 天交易。基本面从发布日起算。指数成分按当时的成分。
2. **计入真实的成本。** 佣金、买卖价差、滑点、融券费、资金费率。如果你的优势在成本翻倍后就消失，那你根本没有优势。
3. **只在你从未碰过的数据上测一次。** 留一份样本外数据；策略定稿后才看它。

[`code/`](../code/README.zh-CN.md) 里的 13 个脚本默认都遵守这些规则：次根 K 线成交、每笔都计成本，并同时打印全样本**和**未触碰的最后 30% 留出样本的统计。

## 让 Claude 当你的怀疑者

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Act%20as%20the%20head%20of%20risk%20at%20a%20quant%20fund%20reviewing%20a%20junior%27s%20backtest.%20I%20will%20paste%20code%20and%20results.%20Check%20for%3A%20look-ahead%20bias%2C%20survivorship%20bias%2C%20unrealistic%20fills%2C%20missing%20or%20too-low%20costs%2C%20data-snooping%20%28how%20many%20variants%20were%20tried%3F%29%2C%20too-short%20samples%2C%20regime%20dependence%20and%20capacity.%20Give%20a%20verdict%20%28pass%20%2F%20fix%20%2F%20reject%29%20and%20the%203%20most%20important%20tests%20to%20run%20next.%20Wait%20for%20me%20to%20paste.)

想在 Claude Code 里自动化？quants.md 有现成组件：

- [honest-backtest 技能](https://quants.md/skills/honest-backtest/)：适用于任何库的回测规则
- [/backtest 命令](https://quants.md/commands/backtest/)：次根成交、成本、留出样本，并给出书面结论
- [/walkforward 命令](https://quants.md/commands/walkforward/)：参数只用过去的数据选择
- [backtest-skeptic Agent](https://quants.md/agents/backtest-skeptic/)：通过 / 修复 / 拒绝 的评审
- [lookahead-bias-check 钩子](https://quants.md/hooks/lookahead-bias-check/)：标出可能泄露未来的代码

它们如何配合，见 [Claude 工作流](../claude/workflows.zh-CN.md)。

## 学习背后的统计

- [面向交易者的统计](../foundations/statistics.zh-CN.md)：t 统计量、置信区间、多重检验
- hft.md：[第 07 课 · 置信区间](https://hft.md/learn/confidence-intervals/) · [第 09 课 · 偏差–方差](https://hft.md/learn/bias-variance/) · [夏普比率](https://hft.md/formulas/risk/sharpe-ratio/) · [最大回撤](https://hft.md/formulas/risk/max-drawdown/)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
