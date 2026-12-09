<sub>[回测](README.zh-CN.md) · [English](metrics.md)</sub>

# 📏 真正重要的指标

| 指标 | 公式 / 含义 | 需要知道的 | 学习 |
|---|---|---|---|
| **CAGR**（年化复合增长率） | (终值 / 初值)^(1/年数) − 1 | 忽略风险，绝不能单独使用 | [复利增长](https://hft.md/formulas/mental-math/compound-growth/) |
| **波动率** | 日收益标准差 × √252 | 默认的风险单位 | [波动率缩放](https://hft.md/formulas/time-series/volatility-scaling/) |
| **夏普比率** | 超额收益均值 / 波动率（年化） | 0.5 不错，1.0 很好，日频策略 > 2 可疑 | [Sharpe](https://hft.md/formulas/risk/sharpe-ratio/) |
| **索提诺比率** | 类似夏普，但只用下行波动率 | 对收益偏斜的策略有用 | [Sortino](https://hft.md/formulas/risk/sortino-ratio/) |
| **t 值** | ≈ 夏普 × √年数 | < 2 很可能只是运气 | [t 统计量](https://hft.md/formulas/statistics/t-statistic/) |
| **最大回撤** | 最坏的从峰值到谷底的跌幅 | 问自己：我真的能扛住吗？ | [最大回撤](https://hft.md/formulas/risk/max-drawdown/) |
| **underwater 时长** | 低于前高持续的最长时间 | 心理上往往比深度更难受 | — |
| **卡玛比率** | CAGR ÷ 最大回撤幅度 | 每单位痛苦的回报 | — |
| **换手率** | 全年权重绝对变化之和 | 驱动成本。10 倍换手 × 10 bps = 每年 1% | — |
| **胜率与盈亏比** | 盈利交易占比、平均盈利 / 平均亏损 | 单独看毫无意义，要合成期望值 | [盈亏平衡胜率](https://hft.md/formulas/mental-math/breakeven-win-rate/) |
| **Beta / Alpha** | 对市场做回归 | 是能力，还是只是市场敞口？ | [Beta](https://hft.md/formulas/risk/beta/) · [CAPM](https://hft.md/formulas/risk/capm/) |
| **VaR / 期望损失（ES）** | 95/99% 尾部的损失；超出部分的平均损失 | ES 对厚尾更稳健 | [VaR](https://hft.md/formulas/risk/value-at-risk/) · [ES](https://hft.md/formulas/risk/expected-shortfall/) |
| **偏度** | 收益的不对称性 | 负偏 = 小赚、罕见大亏（卖波动、套利） | — |

## 如何读结果表

[`code/`](../code/README.zh-CN.md) 里的脚本会打印这样一张表（数字仅作示例）：

```
                                 years  CAGR %  Vol %  Sharpe  t-stat  MaxDD %  Hit rate %
strategy (net, full)              20.7    7.96  14.22    0.61    2.77   -37.40        51.0
strategy (net, last 30%)           6.2    9.48  14.23    0.71    1.76   -27.00        53.2
strategy (gross, full)            20.7    8.41  14.22    0.64    2.92   -36.90        51.0
benchmark (full)                  20.7    6.10  18.90    0.40    1.82   -55.20        52.4
```

要问的问题：
1. **净**收益是否远差于**毛**收益？→ 对成本敏感。
2. **留出集**看起来是否像全样本？→ 若差很多，很可能过拟合。
3. **t 值**是否大于 2（最好 3）？→ 否则可能只是运气。
4. 这个**回撤**在情绪上和财务上你都扛得住吗？
5. 它在夏普上（而不只是 CAGR 上）跑赢**基准**了吗？

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27ll%20paste%20a%20backtest%20results%20table%20with%20CAGR%2C%20volatility%2C%20Sharpe%2C%20t-stat%2C%20max%20drawdown%20and%20hit%20rate%20for%20the%20full%20sample%2C%20a%2030%25%20hold-out%2C%20gross%20returns%20and%20a%20benchmark.%20Interpret%20it%20like%20a%20portfolio%20manager%3A%20is%20it%20cost-sensitive%2C%20overfit%2C%20statistically%20meaningful%2C%20survivable%2C%20and%20better%20than%20the%20benchmark%3F%20End%20with%20a%20one-line%20verdict.%20Wait%20for%20me%20to%20paste.)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
