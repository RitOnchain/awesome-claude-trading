<sub>[工具](README.zh-CN.md) · [English](data-sources.md)</sub>

# 📡 数据源

好的研究始于你了解的数据。免费数据用来学习足够；在相信一个结果之前，先弄清它的局限。

## 股票与 ETF

| 来源 | 成本 | 备注 |
|---|---|---|
| Yahoo Finance，经 [yfinance](https://github.com/ranaroussi/yfinance) | 免费 | 复权日线，历史还行；非官方，偶有缺口；只有**当前**代码（幸存者偏差） |
| [Alpha Vantage](https://quants.md/mcps/alpha-vantage-mcp/) | 免费密钥 / 付费 | 价格、基本面、含希腊字母的期权、指标；有供 Claude 用的官方 MCP |
| [Massive（原 Polygon）](https://quants.md/mcps/mcp-massive/) | 免费档 / 付费 | 股票、期权、外汇、加密、新闻；官方 MCP |
| [Financial Datasets](https://quants.md/mcps/financial-datasets-mcp-server/) | 付费 | 为 AI 代理整理好的价格、财报与申报文件 |
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | 免费 | 美国官方申报文件；用 [edgartools](https://github.com/dgunning/edgartools) 或 [SEC EDGAR MCP](https://quants.md/mcps/sec-edgar-mcp/) |
| 券商 API（Alpaca、IBKR、Zerodha…） | 需账户 | 往往是最好的免费实时数据，见[券商与 API](brokers-and-apis.zh-CN.md) |
| [quants.md 上的印度市场](https://quants.md/brokers/zerodha/) | 免费 / 账户 | 经 Kite MCP 和社区服务器访问 NSE/BSE |

## 因子与学术数据

| 来源 | 备注 |
|---|---|
| [Ken French 数据库](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | 免费因子收益（市场、规模、价值、动量、盈利、投资），可回溯到 1926 年。核查「我的 alpha 是不是只是个因子？」的必备 |
| [AQR 数据集](https://www.aqr.com/Insights/Datasets) | 免费因子与策略收益序列（价值、动量、质量、BAB、时间序列动量） |
| [Open Source Asset Pricing](https://www.openassetpricing.com/) | 200+ 已发表股票收益预测因子的免费复现 |

## 宏观

| 来源 | 备注 |
|---|---|
| [FRED](https://fred.stlouisfed.org/) | 80 万+ 美国和全球宏观序列；有供 Claude 用的 [FRED MCP](https://quants.md/mcps/fred-mcp-server/)。当心修订：时点数据用 ALFRED vintages |
| [世界银行](https://data.worldbank.org/)、[IMF](https://data.imf.org/)、[OECD](https://data.oecd.org/) | 跨国宏观 |

## 期货、外汇与期权

| 来源 | 备注 |
|---|---|
| 券商 API（IBKR） | 需账户的期货与期权数据 |
| [CBOE](https://www.cboe.com/) | VIX 和指数期权数据，部分免费 |
| [QuantConnect](https://quants.md/brokers/quantconnect/) | 其平台内的大型多资产数据集；官方 MCP |

## 加密与链上

| 来源 | 备注 |
|---|---|
| 经 [CCXT](https://github.com/ccxt/ccxt) 的交易所 API | 100+ 交易所的免费 OHLCV、订单簿、资金费率 |
| [CoinGecko](https://quants.md/mcps/coingecko-mcp/) | 免费、免密钥的市场数据；托管 MCP |
| [DexPaprika](https://quants.md/mcps/dexpaprika-mcp/) | 30+ 条链的 DEX 资金池与交易，无需密钥 |
| [DefiLlama](https://defillama.com/) | TVL、收益率、手续费、稳定币；[Claude 技能](https://quants.md/skills/defillama-skills/) |
| [Bitquery](https://quants.md/mcps/bitquery-mcp/) | 链上交易分析 |
| [0xArchive](https://quants.md/mcps/0xarchive-mcp/) | 历史 Hyperliquid 与 Lighter 订单簿、交易、资金费率 |

见[链上数据](../onchain/onchain-data.zh-CN.md)了解什么值得衡量。

## 谁在交易什么（公开申报）

13F 持仓、内部人交易、国会交易、做空量、巨鲸钱包：hft.md 列出 **[58 个免费追踪器](https://hft.md/insider/)**，而 **[Jane Street 实时终端](https://hft.md/js-live/)** 展示 Jane Street 报告的持仓。

## 数据卫生检查清单

- [ ] 已针对拆股/分红复权（或你自己处理）
- [ ] 包含已死亡/退市资产，或已承认幸存者偏差
- [ ] 时间戳与时区已对齐
- [ ] 时点数据：基本面/宏观是**当时**已知的，不是后来修订的
- [ ] 抽查过：画出来，找尖峰和直线

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20build%20a%20clean%20daily%20dataset%20for%20backtesting%20US%20equity%20strategies%20on%20a%20zero%20budget.%20Walk%20me%20through%20the%20best%20free%20sources%2C%20how%20to%20handle%20survivorship%20bias%2C%20splits%2C%20dividends%20and%20delistings%2C%20how%20to%20store%20it%20%28parquet%20%2B%20DuckDB%29%2C%20and%20give%20me%20Python%20to%20download%2C%20validate%20and%20cache%20it.)

> [!TIP]
> **喜欢这个？** 我几乎每天在 𝕏 上分享一份免费的量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 版数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](../learning-map/README.zh-CN.md)** · **[🏠 首页](../README.zh-CN.md)** · **[📈 策略](../strategies/README.zh-CN.md)** · **[🤖 Claude 交易](../claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
