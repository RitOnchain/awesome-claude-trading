<sub>[基础](README.zh-CN.md) · [English](statistics.md) | [简体中文](statistics.zh-CN.md)</sub>

# 📊 面向交易者的统计

统计告诉你：你的优势是真的还是运气，以及你需要多少数据才能确定。

---

## 大数定律与中心极限定理

**大数定律：** 大量独立下注的平均值会收敛到期望值。一个辉煌的月份几乎什么都说明不了；成百上千笔交易才开始有说服力。

**中心极限定理：** 许多随机事物的平均值近似服从正态分布，这让我们能围绕策略的平均收益构造置信区间。

📘 [第 06 课 · 大数定律与 CLT](https://hft.md/learn/lln-clt/) · [大数定律公式](https://hft.md/formulas/probability/law-of-large-numbers/) · [CLT 公式](https://hft.md/formulas/probability/central-limit-theorem/)

---

## 置信区间与 t 统计量

均值的标准误按 √n 缩小：SE = σ / √n。

对以「年」为单位衡量的策略，有个好用的经验法则：

> **t 统计量 ≈ 夏普比率 × √(年数)**

| 年化夏普 | 达到 t = 2 所需年数 | 含义 |
|---|---|---|
| 2.0 | 1 | 强优势很快显现 |
| 1.0 | 4 | 好策略需要多年证据 |
| 0.5 | 16 | 大多数公开因子就在这里 |
| 0.3 | 44 | 你可能永远无法仅凭数据证明它 |

所以「证明」一个优势所需时间大约是 **(2 / 夏普)² 年**。t = 2 是底线，而且在你测试了很多想法之后，你需要**更高**的门槛（见下面的多重检验）。

📘 [第 07 课 · 置信区间](https://hft.md/learn/confidence-intervals/) · [标准误](https://hft.md/formulas/statistics/standard-error/) · [t 统计量](https://hft.md/formulas/statistics/t-statistic/) · [√n 法则](https://hft.md/formulas/statistics/sqrt-n-rule/) · [p 值](https://hft.md/formulas/statistics/p-value/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=My%20strategy%20has%20an%20annualised%20Sharpe%20of%200.8%20over%206%20years%20of%20daily%20data.%20Compute%20its%20approximate%20t-stat%2C%20a%2095%25%20confidence%20interval%20for%20the%20Sharpe%2C%20and%20explain%20whether%20I%20should%20trust%20it.%20Then%20explain%20how%20the%20answer%20changes%20if%20I%20tested%2050%20variations%20before%20picking%20this%20one.)

---

## 多重检验（无声的杀手）

测试 20 个随机策略，平均会有一个仅凭运气就「在 5% 水平显著」。测试 1000 个参数组合，最好的那个会看起来惊艳。这就是**数据窥探**，也是回测实盘失败的第一大原因。

防御手段：
- 在**看结果之前**先定好假设，并写下来。
- 留一段不触碰的**样本外**时期，只看一次。
- 提高门槛：许多研究者认为新因子需要 t > 3，而非 t > 2。
- 统计你试过的每一个变体并如实报告。

更多： [回测陷阱](../backtesting/pitfalls.md#5-data-snooping--p-hacking)

---

## 回归

**直觉：** 找到最能从 X 解释 Y 的那条直线。交易里用来估计 beta、对冲比率、因子暴露和 alpha。

y = α + β·x + ε

- **β（beta）：** 敏感度。股票的 beta 相对市场，配对交易中的对冲比率。
- **α（alpha）：** 扣除各种暴露后剩下的部分。真正的「优势」表现为正的 α 且有不错的 t 统计量。
- **R²：** 被解释的方差比例。

📘 [第 10 课 · 回归](https://hft.md/learn/regression/) · [OLS 斜率](https://hft.md/formulas/regression/ols-slope/) · [R²](https://hft.md/formulas/regression/r-squared/) · [第 13 课 · 计量经济学](https://hft.md/learn/econometrics/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Write%20Python%20that%20regresses%20my%20strategy%27s%20daily%20returns%20on%20the%20S%26P%20500%20%28SPY%29%20returns%20using%20statsmodels%2C%20reports%20alpha%20%28annualised%29%2C%20beta%2C%20their%20t-stats%20and%20R%C2%B2%2C%20and%20explains%20in%20plain%20English%20whether%20the%20strategy%20has%20real%20alpha%20or%20is%20just%20leveraged%20market%20exposure.)

---

**下一页：** [⏱️ 时间序列 →](time-series.zh-CN.md)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
