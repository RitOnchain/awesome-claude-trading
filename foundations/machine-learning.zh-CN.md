<sub>[基础](README.zh-CN.md) · [English](machine-learning.md) | [简体中文](machine-learning.zh-CN.md)</sub>

# 🤖 面向交易者的机器学习（但别骗自己）

ML 在金融里既强大又危险：市场噪声大、数据有限、未来不像过去。关键不在于模型多花哨，而在于**验证**。

---

## 核心问题：信噪比

图像识别里信号很强。但在收益里，可预测的部分极小（R² 只有 1% 也可能有价值）。灵活的模型会心甘情愿地把噪声背下来。

## 偏差–方差权衡

- **高偏差：** 太简单，漏掉真实结构（欠拟合）。
- **高方差：** 太灵活，拟合噪声（过拟合）。
- 金融通常对「方差」惩罚更狠，所以优先用简单、带正则的模型。

📘 [第 08 课 · 最小二乘 vs kNN](https://hft.md/learn/least-squares-vs-knn/) · [第 09 课 · 偏差–方差](https://hft.md/learn/bias-variance/)

## 正则化

Ridge（L2）把系数往 0 收缩；Lasso（L1）把很多系数直接压成 0（做特征选择）。两者都是拿一点偏差换少得多的方差。

📘 [第 11 课 · Ridge 与 Lasso](https://hft.md/learn/regularization/) · [Ridge](https://hft.md/formulas/regression/ridge/) · [Lasso](https://hft.md/formulas/regression/lasso/)

## PCA

找出少数几个方向，解释众多相关序列的大部分变异（比如几百只股票背后的「市场」「行业」「利率」因子）。用于[统计套利](../strategies/equities/pca-statistical-arbitrage.zh-CN.md)、收益率曲线建模和风险模型。

📘 [第 12 课 · PCA（3D）](https://hft.md/learn/pca/)

## 正确的验证

| ❌ 错误做法 | ✅ 正确做法 |
|---|---|
| 对时间序列做随机 K 折交叉验证 | **前向滚动**或**净化 + 禁运**的交叉验证 |
| 用未来数据算特征（全样本 z-score） | 只用扩展/滚动窗口 |
| 在测试集上调参，然后报告它 | 训练 / 验证 / 不碰的测试 三者分开 |
| 训练集和测试集的标签互相重叠 | 清除重叠样本 + 禁运（embargo） |
| 报告准确率 | 报告**扣成本后**的盈亏、夏普、换手率 |

工具：quants.md 上的 [ML4T 技能](https://quants.md/skills/ml4t-skills/) 把防泄露的 ML 与验证封装成 Claude 技能；[/walkforward 命令](https://quants.md/commands/walkforward/) 自动化前向滚动测试。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Teach%20me%20walk-forward%20validation%20and%20purged%20k-fold%20cross-validation%20for%20a%20machine-learning%20trading%20model.%20Explain%20why%20random%20K-fold%20leaks%20information%20on%20time%20series%2C%20then%20write%20Python%20%28scikit-learn%20%2B%20pandas%29%20that%20does%20a%20walk-forward%20evaluation%20of%20a%20ridge%20regression%20predicting%20next-week%20returns%20from%205%20lagged%20features%2C%20reporting%20out-of-sample%20Sharpe%20after%2010%20bps%20costs.)

## 一个靠谱的 ML 研究循环

1. 先做一个**不含 ML 的基线**（比如一个简单的动量规则）。
2. 一次只加一类特征；每类都要有经济逻辑。
3. 先用带正则的线性模型。只有当线性模型明确有效时，再试树/提升。
4. 前向滚动、扣成本、与基线对比。如果 ML 在样本外打不过基线，就留着基线。

## 延伸阅读

- López de Prado，《Advances in Financial Machine Learning》（Wiley, 2018）
- Jansen，《Machine Learning for Algorithmic Trading》（Packt, 2nd ed. 2020）
- 更多见[书籍](../learn/books.zh-CN.md)和 [hft.md 量化书架](https://hft.md/quant-books/)

---

**下一页：** [🎢 期权数学 →](options-math.zh-CN.md)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
