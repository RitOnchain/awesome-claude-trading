# 🧪 可运行代码

13 个短小、易读的 Python 回测，共用同一个诚实引擎 [`qtlib.py`](qtlib.py)。每个脚本都：

- ✅ 在信号出现后的**次根 K 线**成交（无前视偏差）
- ✅ 对每笔交易**收取成本**（默认 10 bps；加密 20 bps）
- ✅ 打印**全样本**和**未触碰的最后 30% 留出样本**的**净**与**毛**统计
- ✅ 支持 `--synthetic` **离线**运行（随机数据，因此好策略在这里**不该**看起来很惊艳）
- ✅ 用 `--plot` 保存资金曲线

## 环境准备（2 分钟）

```bash
git clone https://github.com/RitOnchain/awesome-claude-trading
cd awesome-claude-trading
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r code/requirements.txt
python code/strategies/time_series_momentum.py --synthetic
```

然后试真实数据（从 Yahoo Finance 下载）：`python code/strategies/time_series_momentum.py`

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Run%20every%20script%20in%20code%2Fstrategies%20with%20--synthetic%2C%20collect%20the%20full-sample%20net%20Sharpe%20and%20max%20drawdown%20of%20each%20into%20one%20table%2C%20and%20explain%20why%20results%20on%20random%20data%20should%20be%20close%20to%20zero.%20Then%20pick%20the%20script%20that%20looks%20best%20on%20random%20data%20and%20check%20whether%20that%27s%20a%20bug%20or%20chance.&repo=RitOnchain%2Fawesome-claude-trading)

## 脚本清单

| 脚本 | 策略 | 指南 |
|---|---|---|
| [momentum_cross_sectional.py](strategies/momentum_cross_sectional.py) | 跨行业 ETF 的 12-1 动量，多空 | [指南](../strategies/equities/cross-sectional-momentum.zh-CN.md) |
| [short_term_reversal.py](strategies/short_term_reversal.py) | 周度输家 vs 赢家：看着成本如何把它吃掉 | [指南](../strategies/equities/short-term-reversal.zh-CN.md) |
| [low_volatility.py](strategies/low_volatility.py) | 持有最平静的 30% 股票 | [指南](../strategies/equities/low-volatility.zh-CN.md) |
| [betting_against_beta.py](strategies/betting_against_beta.py) | Beta 中性：做多低 beta / 做空高 beta | [指南](../strategies/equities/betting-against-beta.zh-CN.md) |
| [pairs_trading.py](strategies/pairs_trading.py) | 滚动对冲比率 + z-score 进出场 | [指南](../strategies/equities/pairs-trading.zh-CN.md) |
| [turn_of_month.py](strategies/turn_of_month.py) | 只在月末前后持有指数 | [指南](../strategies/equities/turn-of-the-month.zh-CN.md) |
| [overnight_vs_intraday.py](strategies/overnight_vs_intraday.py) | 收益来自夜间还是白天？ | [指南](../strategies/equities/overnight-vs-intraday.zh-CN.md) |
| [time_series_momentum.py](strategies/time_series_momentum.py) | 跨 10 个资产类别的趋势跟踪，按波动率定仓 | [指南](../strategies/multi-asset/time-series-momentum.zh-CN.md) |
| [gtaa_trend_filter.py](strategies/gtaa_trend_filter.py) | 5 个资产类别 + 10 个月均线过滤 | [指南](../strategies/multi-asset/trend-filter-asset-allocation.zh-CN.md) |
| [dual_momentum.py](strategies/dual_momentum.py) | 美股 vs 国际股票，否则债券 | [指南](../strategies/multi-asset/dual-momentum.zh-CN.md) |
| [risk_parity.py](strategies/risk_parity.py) | 逆波动率权重 vs 60/40 | [指南](../strategies/multi-asset/risk-parity.zh-CN.md) |
| [volatility_targeting.py](strategies/volatility_targeting.py) | 对单一资产维持恒定风险敞口 | [指南](../strategies/multi-asset/volatility-targeting.zh-CN.md) |
| [crypto_trend.py](strategies/crypto_trend.py) | BTC/ETH 站上 50 日均线，按波动率定仓 | [指南](../strategies/crypto/crypto-trend-following.zh-CN.md) |

每个脚本都支持 `--tickers`、`--start`、`--end`、`--cost-bps`、`--synthetic`、`--plot`，以及各自的参数（`--help` 可列出）。

## 写你自己的

```python
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qtlib import base_args, load_prices, backtest, report, rebalance_monthly

a = base_args("my idea", ["SPY", "TLT", "GLD"]).parse_args()
px = load_prices(a.tickers, a.start, a.end, a.synthetic)
signal = (px > px.rolling(200).mean()).astype(float)        # 你的规则，只用过去数据
weights = rebalance_monthly(signal / len(a.tickers))
report(backtest(px, weights, a.cost_bps), "my idea")
```

或者让 Claude Code 来做：打开仓库，输入 `/backtest <用一句话描述你的想法>`。

## 刻意的局限

这是一个**教学引擎**：日线、收盘价成交、简单的成本模型、不按规模建模滑点、使用带幸存者偏差的免费 Yahoo 数据。认真研究请转向 [tools](../tools/README.zh-CN.md) 里的框架，并阅读[回测陷阱](../backtesting/pitfalls.zh-CN.md)。

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
