<sub>[策略](../README.zh-CN.md) › [🌐 多资产](README.zh-CN.md)</sub>

# 波动率管理组合

> [English](volatility-targeting.md) · [简体中文](volatility-targeting.zh-CN.md)

> **市场疯狂时少冒风险，平静时多冒风险。**

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E9%98%85%E8%AF%BB%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%2Fblob%2Fmain%2Fstrategies%2Fmulti-asset%2Fvolatility-targeting.md%20%E5%B9%B6%E5%83%8F%E7%BB%99%E4%B8%80%E4%B8%AA%E8%81%AA%E6%98%8E%E7%9A%84%2015%20%E5%B2%81%E5%B0%91%E5%B9%B4%E8%AE%B2%E8%AF%BE%E4%B8%80%E6%A0%B7%EF%BC%8C%E6%95%99%E6%88%91%E3%80%8C%E6%B3%A2%E5%8A%A8%E7%8E%87%E7%AE%A1%E7%90%86%E7%BB%84%E5%90%88%E3%80%8D%E8%BF%99%E4%B8%AA%E4%BA%A4%E6%98%93%E7%AD%96%E7%95%A5%E3%80%82%E7%94%A8%E4%B8%80%E4%B8%AA%E5%85%B7%E4%BD%93%E7%9A%84%E6%95%B0%E5%AD%97%E4%BE%8B%E5%AD%90%EF%BC%8C%E8%A7%A3%E9%87%8A%E5%AE%83%E4%B8%BA%E4%BB%80%E4%B9%88%E5%8F%AF%E8%83%BD%E5%A5%8F%E6%95%88%E3%80%81%E4%BB%A5%E5%8F%8A%E5%AE%83%E6%98%AF%E5%A6%82%E4%BD%95%E5%A4%B1%E6%95%88%E7%9A%84%EF%BC%8C%E7%84%B6%E5%90%8E%E4%B8%80%E6%AC%A1%E4%B8%80%E4%B8%AA%E9%97%AE%E9%A2%98%E5%9C%B0%E8%80%83%E6%88%91%203%20%E9%81%93%E9%A2%98%EF%BC%8C%E7%AD%89%E6%88%91%E7%9A%84%E5%9B%9E%E7%AD%94%E3%80%82)

| 难度 | 持有期 | 市场 | 可运行代码 |
|---|---|---|---|
| 🟢 初级 | Daily to monthly | Any | [`code/strategies/volatility_targeting.py`](../../code/strategies/volatility_targeting.py) |

## 💡 用大白话讲这个想法

波动率会聚集：狂野的日子后面跟着狂野的日子。近期波动高时降低敞口，低时提高，让你的风险大致恒定。这历史上改善了股票和因子组合的夏普比率。

## 🤔 为什么它可能奏效？

- 波动率在短期是可预测的；在压力市场里，预期收益上升得没有波动率那么快。

## 📐 规则

1. 估计近期波动率（如 20 天 EWMA）。
2. 敞口 = 目标波动 / 估计波动，设上限（如最高 1.5×）。
3. 每日或每月再平衡；检查成本如何随再平衡频率变化。

## 🗂️ 你需要的数据

- 日频价格

## ⚠️ 它是如何失效的（读两遍）

- 从平静市场突然崩盘（低波动、高敞口）很伤。
- 杠杆上限和成本在实践中削弱收益。

## 🧪 自己运行

```bash
git clone https://github.com/RitOnchain/awesome-claude-trading && cd awesome-claude-trading
pip install -r code/requirements.txt
python code/strategies/volatility_targeting.py            # 来自 Yahoo Finance 的真实数据
python code/strategies/volatility_targeting.py --synthetic # 离线随机数据（好策略不应该在这里表现亮眼）
python code/strategies/volatility_targeting.py --plot      # 保存资金曲线 PNG
```

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Run%20python%20code%2Fstrategies%2Fvolatility_targeting.py%20--synthetic%2C%20then%20read%20strategies%2Fmulti-asset%2Fvolatility-targeting.md%20and%20explain%20the%20output%20table%20to%20me.%20Then%20suggest%20one%20honest%20robustness%20test%2C%20implement%20it%2C%20and%20run%20it.&repo=RitOnchain%2Fawesome-claude-trading)

<sub>会在 Claude Code 中打开本仓库并预填提示词。检查后按回车即可。</sub>

## 🤖 用 Claude 学习：一键点击

| 你想要什么 | 点击 |
|---|---|
| 简单讲解并考我 | [▶ Ask Claude](https://claude.ai/new?q=%E9%98%85%E8%AF%BB%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%2Fblob%2Fmain%2Fstrategies%2Fmulti-asset%2Fvolatility-targeting.md%20%E5%B9%B6%E5%83%8F%E7%BB%99%E4%B8%80%E4%B8%AA%E8%81%AA%E6%98%8E%E7%9A%84%2015%20%E5%B2%81%E5%B0%91%E5%B9%B4%E8%AE%B2%E8%AF%BE%E4%B8%80%E6%A0%B7%EF%BC%8C%E6%95%99%E6%88%91%E3%80%8C%E6%B3%A2%E5%8A%A8%E7%8E%87%E7%AE%A1%E7%90%86%E7%BB%84%E5%90%88%E3%80%8D%E8%BF%99%E4%B8%AA%E4%BA%A4%E6%98%93%E7%AD%96%E7%95%A5%E3%80%82%E7%94%A8%E4%B8%80%E4%B8%AA%E5%85%B7%E4%BD%93%E7%9A%84%E6%95%B0%E5%AD%97%E4%BE%8B%E5%AD%90%EF%BC%8C%E8%A7%A3%E9%87%8A%E5%AE%83%E4%B8%BA%E4%BB%80%E4%B9%88%E5%8F%AF%E8%83%BD%E5%A5%8F%E6%95%88%E3%80%81%E4%BB%A5%E5%8F%8A%E5%AE%83%E6%98%AF%E5%A6%82%E4%BD%95%E5%A4%B1%E6%95%88%E7%9A%84%EF%BC%8C%E7%84%B6%E5%90%8E%E4%B8%80%E6%AC%A1%E4%B8%80%E4%B8%AA%E9%97%AE%E9%A2%98%E5%9C%B0%E8%80%83%E6%88%91%203%20%E9%81%93%E9%A2%98%EF%BC%8C%E7%AD%89%E6%88%91%E7%9A%84%E5%9B%9E%E7%AD%94%E3%80%82) |
| 写完整的 Python 回测 | [▶ Ask Claude](https://claude.ai/new?q=%E6%8A%8A%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%2Fblob%2Fmain%2Fstrategies%2Fmulti-asset%2Fvolatility-targeting.md%20%E5%BD%93%E4%BD%9C%E8%A7%84%E6%A0%BC%EF%BC%8C%E7%94%A8%20pandas%20%E5%92%8C%20yfinance%20%E5%86%99%E4%B8%80%E4%B8%AA%E5%AE%8C%E6%95%B4%E3%80%81%E5%8F%AF%E8%BF%90%E8%A1%8C%E7%9A%84%E3%80%8C%E6%B3%A2%E5%8A%A8%E7%8E%87%E7%AE%A1%E7%90%86%E7%BB%84%E5%90%88%E3%80%8DPython%20%E5%9B%9E%E6%B5%8B%E3%80%82%E8%A7%84%E5%88%99%EF%BC%9A%E4%BF%A1%E5%8F%B7%E5%8F%AA%E7%94%A8%E8%BF%87%E5%8E%BB%E7%9A%84%E6%95%B0%E6%8D%AE%EF%BC%8C%E4%BA%A4%E6%98%93%E5%9C%A8%E4%B8%8B%E4%B8%80%E6%A0%B9%20K%20%E7%BA%BF%E6%89%A7%E8%A1%8C%EF%BC%8C%E8%AE%A1%E5%85%A5%2010%20bps%20%E6%88%90%E6%9C%AC%EF%BC%8C%E6%8A%A5%E5%91%8A%E5%85%A8%E6%A0%B7%E6%9C%AC%E5%92%8C%E4%B8%80%E4%B8%AA%E6%9C%AA%E7%A2%B0%E8%BF%87%E7%9A%84%E6%9C%80%E5%90%8E%2030%25%20%E7%95%99%E5%87%BA%E9%9B%86%E7%9A%84%20CAGR%E3%80%81%E5%A4%8F%E6%99%AE%E3%80%81%E6%9C%80%E5%A4%A7%E5%9B%9E%E6%92%A4%E5%92%8C%E6%8D%A2%E6%89%8B%E7%8E%87%E3%80%82%E9%80%90%E5%9D%97%E8%A7%A3%E9%87%8A%E4%BB%A3%E7%A0%81%E3%80%82) |
| 像怀疑的 PM 一样拆穿它 | [▶ Ask Claude](https://claude.ai/new?q=%E6%89%AE%E6%BC%94%E4%B8%80%E4%B8%AA%E6%80%80%E7%96%91%E7%9A%84%E9%87%8F%E5%8C%96%E5%AE%A1%E6%9F%A5%E8%80%85%E3%80%82%E5%AF%B9%E4%BA%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%2Fblob%2Fmain%2Fstrategies%2Fmulti-asset%2Fvolatility-targeting.md%20%E9%87%8C%E6%8F%8F%E8%BF%B0%E7%9A%84%E3%80%8C%E6%B3%A2%E5%8A%A8%E7%8E%87%E7%AE%A1%E7%90%86%E7%BB%84%E5%90%88%E3%80%8D%E7%AD%96%E7%95%A5%EF%BC%9A%E5%88%97%E5%87%BA%E5%AE%83%E7%9A%84%E5%9B%9E%E6%B5%8B%E6%AF%94%E7%8E%B0%E5%AE%9E%E5%A5%BD%E7%9C%8B%E7%9A%84%207%20%E4%B8%AA%E6%9C%80%E5%8F%AF%E8%83%BD%E5%8E%9F%E5%9B%A0%EF%BC%88%E5%89%8D%E8%A7%86%E3%80%81%E5%B9%B8%E5%AD%98%E8%80%85%E5%81%8F%E5%B7%AE%E3%80%81%E6%88%90%E6%9C%AC%E3%80%81%E5%AE%B9%E9%87%8F%E3%80%81%E6%95%B0%E6%8D%AE%E6%8C%96%E6%8E%98%E3%80%81%E5%B8%82%E5%86%B5%E5%8F%98%E5%8C%96%E3%80%81%E6%8B%A5%E6%8C%A4%EF%BC%89%EF%BC%8C%E5%B9%B6%E7%BB%99%E6%AF%8F%E4%B8%AA%E5%8E%9F%E5%9B%A0%E4%B8%80%E4%B8%AA%E5%85%B7%E4%BD%93%E7%9A%84%E6%A3%80%E9%AA%8C%E3%80%82) |
| 研究值得测试的变体 | [▶ Ask Claude](https://claude.ai/new?q=%E7%BB%99%E6%88%91%205%20%E4%B8%AA%E3%80%8C%E6%B3%A2%E5%8A%A8%E7%8E%87%E7%AE%A1%E7%90%86%E7%BB%84%E5%90%88%E3%80%8D%E7%AD%96%E7%95%A5%EF%BC%88https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%2Fblob%2Fmain%2Fstrategies%2Fmulti-asset%2Fvolatility-targeting.md%EF%BC%89%E7%9A%84%E5%90%88%E7%90%86%E7%A0%94%E7%A9%B6%E5%8F%98%E4%BD%93%E4%BE%9B%E6%88%91%E6%B5%8B%E8%AF%95%EF%BC%8C%E6%8C%89%E5%AE%83%E4%BB%AC%E7%A8%B3%E5%81%A5%E8%80%8C%E9%9D%9E%E8%BF%87%E6%8B%9F%E5%90%88%E7%9A%84%E5%8F%AF%E8%83%BD%E6%80%A7%E6%8E%92%E5%BA%8F%EF%BC%8C%E5%B9%B6%E8%AF%B4%E6%98%8E%E4%BB%80%E4%B9%88%E7%BB%93%E6%9E%9C%E4%BC%9A%E8%AE%A9%E6%88%91%E5%90%A6%E5%AE%9A%E6%AF%8F%E4%B8%80%E4%B8%AA%E3%80%82) |

## 📘 学习背后的数学（hft.md 上免费、交互式 3D）

- [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/)
- [GARCH](https://hft.md/formulas/time-series/garch/)
- [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 相关的 Claude Code 工具（quants.md）

- [position-sizing skill](https://quants.md/skills/position-sizing/)
- [/risk-report command](https://quants.md/commands/risk-report/)
- 浏览所有交易 MCP 服务器、技能和代理，见 **[quants.md](https://quants.md)**

## 📄 原始研究

Moreira, A. & Muir, T. (2017). *Volatility-Managed Portfolios.* Journal of Finance, 72(4).

<sub>在 Google Scholar 或 SSRN 上搜标题找免费版本。让 Claude 用 [strategy-from-paper 工作流](../../claude/workflows.md#2-paper--rules).</sub>

## 🔗 相关策略

[Time-series momentum (trend following)](time-series-momentum.zh-CN.md) · [Trend-filter asset allocation (10-month SMA)](trend-filter-asset-allocation.zh-CN.md) · [双动量](dual-momentum.zh-CN.md) · [Value + momentum everywhere](value-and-momentum-everywhere.zh-CN.md) · [风险平价](risk-parity.zh-CN.md) · [Halloween effect (“Sell in May”)](halloween-sell-in-may.zh-CN.md)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

> [!CAUTION]
> 教育内容，不是投资建议。论文和回测中的历史表现不保证未来结果。先做模拟盘。

---

<div align="center">

**[🗺️ 学习地图](../../learning-map/README.zh-CN.md)** · **[🏠 首页](../../README.zh-CN.md)** · **[📈 策略](../../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · 数学在 <a href="https://hft.md">hft.md</a> · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
