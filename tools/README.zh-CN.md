# 🧰 量化交易开源库

一份精挑细选、有观点的清单。每个条目用一句话说明**什么时候该用它**。⭐ = 不错的起点。依赖某个项目之前，先在 GitHub 上看它最后一次提交的日期；很多交易库会悄悄停止维护。

**快速跳转：** [回测](#backtesting--research-frameworks) · [实盘与机器人](#live-trading-engines--bots) · [加密](#crypto) · [指标](#indicators--technical-analysis) · [绩效与风险](#performance-risk--portfolio-analytics) · [组合优化](#portfolio-optimisation) · [定价与衍生品](#pricing--derivatives) · [数据](#data-access) · [机器学习与 AI](#machine-learning--ai) · [时间序列](#time-series--statistics) · [存储与计算](#storage--compute) · [可视化](#visualisation) · [AI Agent](#ai-trading-agents)

> [!TIP]
> 想要能直接插进 **Claude Code** 的工具？见 [MCP 服务器、技能与 Agent](../claude/mcp-skills-agents.zh-CN.md) 以及 **[quants.md](https://quants.md)** 上的完整目录。想看 93 个带许可证与活跃度评级的开源「仓库里的对冲基金」系统，见 **[hft.md/open-hf](https://hft.md/open-hf/)**。

## 回测与研究框架

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [backtesting.py](https://github.com/kernc/backtesting.py) | Python | 想要一个小巧、易读的单资产回测器；给 Claude 写策略的好起点 |
| ⭐ [vectorbt](https://github.com/polakowo/vectorbt) | Python | 想用 pandas/NumPy/Numba 快速测试成千上万的参数组合 |
| [bt](https://github.com/pmorissette/bt) | Python | 你是按「组合 + 再平衡算法」思考，而不是按单笔交易 |
| [pysystemtrade](https://github.com/robcarver17/pysystemtrade) | Python | 想要一套 Rob Carver 书里那种完整的期货趋势跟踪系统 |
| [Backtrader](https://github.com/mementum/backtrader) | Python | 需要一个教程很多的经典事件驱动框架（开发已放缓） |
| [Zipline (reloaded)](https://github.com/stefan-jansen/zipline-reloaded) | Python | 想要 Quantopian 风格的 pipeline API，由 ML4T 作者维护 |
| [PyBroker](https://github.com/edtechre/pybroker) | Python | 想要内置前向滚动与 bootstrap 指标的 ML 驱动策略 |
| [QuantConnect LEAN](https://github.com/QuantConnect/Lean) | C# / Python | 想用同一个引擎做研究、回测和实盘，覆盖多种资产类别 |
| [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | Rust / Python | 需要高性能，且回测与实盘用同一份代码 |
| [hftbacktest](https://github.com/nkaz001/hftbacktest) | Rust / Python | 你在测试带队列位置与延迟的高频 / 做市策略 |
| [Qlib](https://github.com/microsoft/qlib) | Python | 你在做端到端的 ML 因子研究（微软） |
| [cvxportfolio](https://github.com/cvxgrp/cvxportfolio) | Python | 想要斯坦福凸优化组的多期优化 + 回测 |

## 实盘引擎与机器人

| 项目 | 语言 | 何时用它 |
|---|---|---|
| [Hummingbot](https://github.com/hummingbot/hummingbot) | Python | 在中心化与去中心化交易所做市和套利 |
| [Lumibot](https://github.com/Lumiwealth/lumibot) | Python | 从回测到实盘的简单路径，支持多家券商 |
| [vn.py](https://github.com/vnpy/vnpy) | Python | 在国内市场很受欢迎的全功能平台 |
| [ib_async](https://github.com/ib-api-reloaded/ib_async) | Python | 从 Python 对接 Interactive Brokers（ib_insync 的后继者） |
| [alpaca-py](https://github.com/alpacahq/alpaca-py) | Python | 官方 Alpaca SDK，含免费模拟交易 |

## 加密

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [CCXT](https://github.com/ccxt/ccxt) | JS / Python / 更多 | 一个 API 打通 100+ 交易所：数据、下单、资金费 |
| [Freqtrade](https://github.com/freqtrade/freqtrade) | Python | 完整的加密机器人，含回测、超参数优化和 dry-run |
| [Jesse](https://github.com/jesse-ai/jesse) | Python | 干净的「研究 → 实盘」加密策略工作流 |
| [Cryptofeed](https://github.com/bmoscon/cryptofeed) | Python | 来自多家交易所的归一化实时 websocket 数据流 |
| [OctoBot](https://github.com/Drakkar-Software/OctoBot) | Python | 带网页界面的可配置机器人 |

## 指标与技术分析

| 项目 | 语言 | 何时用它 |
|---|---|---|
| [TA-Lib（Python 包装）](https://github.com/TA-Lib/ta-lib-python) | C / Python | 150+ 指标的标准库，速度快 |
| [pandas-ta-classic](https://github.com/xgboosted/pandas-ta-classic) | Python | 直接在 pandas DataFrame 上算指标（社区维护的分支） |
| [ta](https://github.com/bukosabino/ta) | Python | 轻量级、纯 pandas 的指标 |

## 绩效、风险与组合分析

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [QuantStats](https://github.com/ranaroussi/quantstats) | Python | 一行代码生成一条收益曲线的完整分析报告 |
| [ffn](https://github.com/pmorissette/ffn) | Python | 快速绩效统计与小工具 |
| [empyrical-reloaded](https://github.com/stefan-jansen/empyrical-reloaded) | Python | 标准的风险/收益指标（维护分支） |
| [pyfolio-reloaded](https://github.com/stefan-jansen/pyfolio-reloaded) | Python | 经典的 Quantopian 风格分析报告（维护分支） |

## 组合优化

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [skfolio](https://github.com/skfolio/skfolio) | Python | Scikit-learn 风格的组合模型，带正确的交叉验证 |
| [PyPortfolioOpt](https://github.com/robertmartin8/PyPortfolioOpt) | Python | 几行代码搞定均值方差、Black–Litterman、HRP |
| [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib) | Python | 数十种风险度量（CVaR、回撤）与风险平价变体 |

## 定价与衍生品

| 项目 | 语言 | 何时用它 |
|---|---|---|
| [QuantLib](https://github.com/lballabio/QuantLib) | C++（Python 绑定） | 工业级债券、互换、期权定价 |
| [FinancePy](https://github.com/domokane/FinancePy) | Python | 易读的固收、股票、外汇、信用衍生品定价与风险 |
| [py_vollib](https://github.com/vollib/py_vollib) | Python | 快速的 Black–Scholes、隐含波动率与希腊字母 |

## 数据获取

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [yfinance](https://github.com/ranaroussi/yfinance) | Python | 从 Yahoo 拿免费日线/日内价格（非官方；学习够用） |
| [OpenBB](https://github.com/OpenBB-finance/OpenBB) | Python | 一个界面接通数十个数据源 |
| [pandas-datareader](https://github.com/pydata/pandas-datareader) | Python | FRED、Fama–French 因子等远程数据源 |
| [edgartools](https://github.com/dgunning/edgartools) | Python | SEC 文件、XBRL 基本面、13F、内部人交易 |
| [AKShare](https://github.com/akfamily/akshare) | Python | 庞大的免费数据目录，在国内市场最强 |
| [FinanceDatabase](https://github.com/JerBouma/FinanceDatabase) | Python | 查找代码：30 万+ 已分类的标的 |
| [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) | Python | 从原始报表算出透明的比率与模型 |

更多：[数据源指南](data-sources.zh-CN.md)

## 机器学习与 AI

| 项目 | 语言 | 何时用它 |
|---|---|---|
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Python | 线性模型、树、管线：从这里开始 |
| [LightGBM](https://github.com/microsoft/LightGBM) / [XGBoost](https://github.com/dmlc/xgboost) | C++ / Python | 表格特征上的梯度提升 |
| [PyTorch](https://github.com/pytorch/pytorch) | Python | 真正需要时的深度学习 |
| [Machine Learning for Trading（代码）](https://github.com/stefan-jansen/machine-learning-for-trading) | Python | 陪伴 ML4T 书的数百个 notebook |
| [FinRL](https://github.com/AI4Finance-Foundation/FinRL) | Python | 强化学习交易实验 |
| [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) | Python | 开放的金融语言模型与数据集 |

## 时间序列与统计

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [statsmodels](https://github.com/statsmodels/statsmodels) | Python | 带 t 统计量的回归、ADF 检验、ARIMA、协整 |
| [arch](https://github.com/bashtage/arch) | Python | GARCH 模型、bootstrap、单位根检验 |
| [Prophet](https://github.com/facebook/prophet) | Python | 带季节性的商业式预测（对收益很少有用） |
| [tsfresh](https://github.com/blue-yonder/tsfresh) | Python | 自动的时间序列特征提取 |

## 存储与计算

| 项目 | 语言 | 何时用它 |
|---|---|---|
| ⭐ [DuckDB](https://github.com/duckdb/duckdb) | C++ | 在笔记本上对 parquet 文件跑快速 SQL |
| [ArcticDB](https://github.com/man-group/ArcticDB) | C++ / Python | 带版本、高性能的时间序列存储（Man Group） |
| [Polars](https://github.com/pola-rs/polars) | Rust / Python | 面向大数据集的快得多的 DataFrame 引擎 |
| [Ray](https://github.com/ray-project/ray) / [Dask](https://github.com/dask/dask) | Python | 并行化大规模参数扫描 |

## 可视化

| 项目 | 语言 | 何时用它 |
|---|---|---|
| [mplfinance](https://github.com/matplotlib/mplfinance) | Python | 用 matplotlib 画 K 线图 |
| [Plotly](https://github.com/plotly/plotly.py) | Python | 交互式图表与看板 |
| [Lightweight Charts](https://github.com/tradingview/lightweight-charts) | JS | 在你自己网页里放 TradingView 风格的图表 |
| [Streamlit](https://github.com/streamlit/streamlit) | Python | 几分钟把研究脚本变成看板 |

## AI 交易 Agent

| 项目 | 何时用它 |
|---|---|
| [TradingAgents](https://github.com/TauricResearch/TradingAgents) | 研究多 Agent 交易台（分析师、研究员、交易员、风控） |
| [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | 了解「投资者人设」Agent 如何辩论（仅供学习） |

完整、带标签的 Agent 清单在 **[quants.md/agents](https://quants.md/agents/)**。

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20choosing%20a%20Python%20backtesting%20framework.%20Compare%20backtesting.py%2C%20vectorbt%2C%20bt%2C%20Backtrader%2C%20Zipline-reloaded%2C%20LEAN%20and%20NautilusTrader%20on%3A%20learning%20curve%2C%20speed%2C%20multi-asset%20support%2C%20live-trading%20path%2C%20maintenance%20status%2C%20and%20best%20use%20case.%20Recommend%20one%20for%20a%20beginner%2C%20one%20for%20factor%20research%20and%20one%20for%20crypto%20live%20trading.%20Note%20that%20maintenance%20status%20may%20have%20changed%20and%20tell%20me%20how%20to%20check.)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
