# 🙌 贡献指南

感谢你帮忙把这里打造成用 Claude 学交易的最好的免费去处。

## 帮忙的方式

- **修正错误。** 公式错了、链接坏了、工具过时了？提个 PR 或 issue。
- **新增策略页。** 必须引用真实、已发表的来源（论文、书籍或知名从业者的文章）。
- **在 `code/strategies/` 里加一个可运行的例子**，使用 `qtlib.py`（必须能用 `--synthetic` 运行）。
- **推荐资源**（库、数据集、课程），用[issue 模板](.github/ISSUE_TEMPLATE/suggest-a-resource.md)。
- **改进提示词。** 更棒的 Ask Claude 提示词非常欢迎。

## 内容规则

1. **用你自己的话。** 不要粘贴论文、书籍、博客或其他清单的原文。总结并给出链接。
2. **为每个策略引用来源**：作者、年份、标题、期刊。
3. **诚实表述。** 每个策略页都要有「它是如何失效的」一节。
4. **不放联盟/推荐链接**，不做付费推广，不写「保证收益」。
5. **大白话。** 写给聪明的初学者；术语要定义或链接到[术语表](glossary.zh-CN.md)。

## 代码规则

- 信号只用过去的数据；交易在下一根 K 线执行；每笔交易都计费。
- 必须能用 `--synthetic` 离线运行；必须使用共享的 `qtlib.py` 辅助函数。
- 除非有充分理由，依赖保持在 `code/requirements.txt` 之内。

## 用 Claude 来贡献

在 Claude Code 里打开仓库，试试：*「读 CONTRIBUTING.md 和 strategies/equities/pairs-trading.md，然后按相同结构为 [策略] 起草一份新的策略页，引用原始论文。」* 提 PR 前务必自己核对事实和引用。

## 致谢

贡献者会在发布说明里和 𝕏 上被 [@RitOnchain](https://x.com/RitOnchain) 感谢。

---

<div align="center">

**[🗺️ 学习地图](learning-map/README.zh-CN.md)** · **[🏠 首页](README.zh-CN.md)** · **[📈 策略](strategies/README.zh-CN.md)** · **[🤖 Claude 交易](claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
