# 📖 术语表

用大白话解释的术语。📘 链接会打开 [hft.md](https://hft.md/formulas/) 上的交互式公式。

> [English](glossary.md) · 简体中文

**快速跳转：** [A–C](#ac) · [D–G](#dg) · [H–L](#hl) · [M–O](#mo) · [P–R](#pr) · [S–T](#st) · [U–Z](#uz)

## A–C

- **Adverse selection（逆向选择）**：和比你更懂行情的人做对手盘；这是做市的主要成本。
- **Alpha**：无法用市场或已知因子暴露解释的那部分收益。「技能」部分。📘 [CAPM](https://hft.md/formulas/risk/capm/)
- **AMM（自动做市商）**：用公式（如 x·y = k）报价的智能合约。见 [DeFi 与 AMM](onchain/defi-and-amms.zh-CN.md)。
- **Annualise（年化）**：换算成年化数字：收益 × 252（天），波动率 × √252。加密用 365。
- **Arbitrage（套利）**：从（理想上）无风险的价差中获利。真正的套利罕见且很快消失。
- **ATR（平均真实波幅）**：含跳空的典型日内振幅；用于止损和定仓。
- **Backtest（回测）**：在历史数据上模拟一个策略。见[回测](backtesting/README.zh-CN.md)。
- **Backwardation（现货升水）**：期货比现货便宜 / 远月比近月便宜。见[商品套利](strategies/commodities/commodity-term-structure.zh-CN.md)。
- **Basis（基差）**：期货/永续与现货之间的价差。
- **Basis point（bp，基点）**：0.01%。10 bps = 0.1%。
- **Bayes' theorem（贝叶斯定理）**：如何用证据更新信念。📘 [贝叶斯](https://hft.md/formulas/probability/bayes-theorem/)
- **Beta**：资产随市场波动的幅度。📘 [Beta](https://hft.md/formulas/risk/beta/)
- **Bid / ask（买价 / 卖价）**：买方愿出的最高价 / 卖方愿接受的最低价。📘 [价差](https://hft.md/formulas/market-making/bid-ask-spread/)
- **Black–Scholes**：经典的期权定价模型。📘 [看涨](https://hft.md/formulas/options/black-scholes-call/)
- **Calmar ratio**：年化收益 ÷ 最大回撤幅度。
- **Carry（套利收益）**：价格不变时你能赚到的收益（利差、展期收益、资金费）。见[外汇套利](strategies/currencies/fx-carry.zh-CN.md)。
- **Cointegration（协整）**：两个价格可以各自游走，但长期被绑在一起；是[配对交易](strategies/equities/pairs-trading.zh-CN.md)的基础。
- **Contango（期货升水）**：期货高于现货 / 远月高于近月；对不断展期的多头持有者是有成本的。
- **Correlation（相关性）**：−1 到 +1 的联动度量。📘 [相关性](https://hft.md/formulas/probability/correlation/)
- **Cross-sectional（横截面）**：在同一时点比较多个资产（排序并挑选）。与时间序列相对。
- **CTA**：商品交易顾问，通常是趋势跟踪的期货基金。

## D–G

- **Data snooping（数据窥探）**：在同一份数据上试太多想法而「发现」规律。见[陷阱](backtesting/pitfalls.md#5-data-snooping--p-hacking)。
- **Delta**：标的每变动 $1 时期权价格的变化。📘 [Delta](https://hft.md/formulas/options/delta/)
- **Diversification（分散化）**：把不完全相关的下注组合起来以降低风险。📘 [分散化](https://hft.md/formulas/risk/diversification/)
- **Drawdown（回撤）**：从之前高点回落的幅度。📘 [最大回撤](https://hft.md/formulas/risk/max-drawdown/)
- **Edge（优势）**：扣除成本后可重复的正期望值。
- **Expectancy（期望收益）**：每笔交易的平均利润 = 胜率 × 平均盈利 − 败率 × 平均亏损。📘 [盈亏平衡胜率](https://hft.md/formulas/mental-math/breakeven-win-rate/)
- **Expected shortfall（预期损失，CVaR）**：最差 x% 情形下的平均亏损。📘 [ES](https://hft.md/formulas/risk/expected-shortfall/)
- **Expected value（期望值）**：长期的平均结果。📘 [EV](https://hft.md/formulas/probability/expected-value/)
- **EWMA**：指数加权移动平均；越近的数据权重越大。📘 [EWMA 波动率](https://hft.md/formulas/time-series/ewma-volatility/)
- **Factor（因子）**：驱动众多资产收益的共同来源（市场、价值、动量、规模……）。
- **Fat tails（厚尾）**：极端波动出现的频率高于正态分布的预测。
- **Funding rate（资金费率）**：永续合约中多空双方之间的定期支付。见[资金费基差](strategies/crypto/funding-rate-basis.zh-CN.md)。
- **Gamma**：delta 变化的快慢。📘 [Gamma](https://hft.md/formulas/options/gamma/)
- **GARCH**：一种波动率取决于近期冲击与过去波动率的模型。📘 [GARCH](https://hft.md/formulas/time-series/garch/)
- **Gross / net（毛 / 净）**：成本前 / 成本后。

## H–L

- **Half-life（半衰期）**：均值回归的差距缩小一半所需的时间。📘 [半衰期](https://hft.md/formulas/time-series/mean-reversion-half-life/)
- **Hedge ratio（对冲比率）**：为对冲一单位 A，需要做空多少单位的 B。
- **HFT（高频交易）**：持仓从毫秒到分钟级别的策略。📘 [第 21 课](https://hft.md/learn/hft/)
- **Hit rate（胜率）**：盈利交易的占比。脱离盈亏比就没有意义。
- **Hold-out（样本外）**：留到一边、不用于设计策略的数据。
- **Impermanent loss（无常损失）**：价格变动时，AMM 流动性提供者相对于直接持有的亏损。
- **Implementation shortfall（实施落差）**：决策价格与实际成交价格之差。📘 [IS](https://hft.md/formulas/market-making/implementation-shortfall/)
- **Implied volatility（隐含波动率）**：让期权模型价格与市场价一致的波动率。📘 [IV](https://hft.md/formulas/options/implied-volatility/)
- **Kelly criterion（凯利公式）**：增长最优的下注规模。见[凯利](risk/kelly.zh-CN.md)。📘 [凯利](https://hft.md/formulas/risk/kelly-criterion/)
- **Leverage（杠杆）**：超过本金的敞口。
- **Limit order / market order（限价单 / 市价单）**：只在你的价格或更优价成交 / 立即以最优可得价成交。
- **Liquidation（强平）**：保证金耗尽时杠杆仓位被强制平仓；加密永续上是自动发生的。
- **Liquidity（流动性）**：你能在不推动价格的情况下成交多少。
- **Log return（对数收益）**：ln(Pₜ/Pₜ₋₁)。可跨时间相加。📘 [收益](https://hft.md/formulas/time-series/simple-vs-log-returns/)
- **Look-ahead bias（前视偏差）**：使用了当时拿不到的信息。见[陷阱](backtesting/pitfalls.md#1-look-ahead-bias)。

## M–O

- **Market impact（市场冲击）**：你自己的交易把价格推动了多少。📘 [平方根冲击](https://hft.md/formulas/market-making/square-root-impact/)
- **Market making（做市）**：同时报出买价和卖价以赚取价差。见[做市](strategies/market-microstructure/market-making.zh-CN.md)。
- **Mean reversion（均值回归）**：某个量有回到平均值附近的倾向。
- **MEV**：通过安排区块链交易顺序获取的利润。见 [DeFi 与 AMM](onchain/defi-and-amms.md#mev-maximal-extractable-value)。
- **Microprice（微价格）**：按订单簿失衡调整后的中间价。📘 [微价格](https://hft.md/formulas/market-making/microprice/)
- **Momentum（动量）**：近期赢家倾向于继续赢。见[动量](strategies/equities/cross-sectional-momentum.zh-CN.md)。
- **Order book（订单簿）**：所有挂着的买卖限价单列表。
- **Overfitting（过拟合）**：拟合了噪声的模型。📘 [偏差–方差](https://hft.md/formulas/regression/bias-variance/)

## P–R

- **Paper trading（模拟盘）**：用模拟资金、在实时数据上交易。
- **PCA（主成分分析）**：找出解释大部分联动的少数几个因子。📘 [PCA](https://hft.md/formulas/regression/pca/)
- **Perpetual swap（永续合约）**：没有到期日的期货合约，靠资金费维持贴近现货。
- **Point-in-time data（时点数据）**：严格按每个历史日期当时已知的样子提供的数据。
- **Position sizing（仓位管理）**：决定交易多少。见[定仓](risk/position-sizing.zh-CN.md)。📘 [仓位管理](https://hft.md/formulas/risk/position-sizing/)
- **p-value（p 值）**：如果没有真实效应，得到至少这么极端结果的概率。📘 [p 值](https://hft.md/formulas/statistics/p-value/)
- **R-multiple（R 倍数）**：交易盈亏除以所冒风险（1R = 初始风险）。
- **Rebalance（再平衡）**：把权重重新调回目标值。
- **Regime（市场状态）**：行为相对稳定的一段市场环境（如低利率、高通胀）。
- **Risk of ruin（破产风险）**：亏到无法继续的概率。📘 [破产风险](https://hft.md/formulas/risk/risk-of-ruin/)
- **Risk parity（风险平价）**：给资产配权，使每个资产贡献相同的风险。见[风险平价](strategies/multi-asset/risk-parity.zh-CN.md)。
- **Risk premium（风险溢价）**：为承担别人想回避的风险而获得的额外预期收益。

## S–T

- **Sharpe ratio（夏普比率）**：每单位波动率带来的收益。📘 [夏普](https://hft.md/formulas/risk/sharpe-ratio/)
- **Skewness（偏度）**：收益的不对称性；负偏度 = 罕见的大亏。
- **Slippage（滑点）**：预期成交价与实际成交价之差。
- **Sortino ratio**：类似夏普，但只惩罚下行波动。📘 [Sortino](https://hft.md/formulas/risk/sortino-ratio/)
- **Spread（价差）**：卖价减去买价；或两个相关资产之间的价差。
- **Stationarity（平稳性）**：统计特性不随时间变化的性质。
- **Stat arb（统计套利）**：大量小的均值回归下注，并对冲掉共同因子。
- **Survivorship bias（幸存者偏差）**：只在存活下来的资产上测试。见[陷阱](backtesting/pitfalls.md#2-survivorship-bias)。
- **t-statistic（t 统计量）**：估计值 ÷ 其标准误；对策略而言 ≈ 夏普 × √年数。📘 [t 统计量](https://hft.md/formulas/statistics/t-statistic/)
- **Theta**：期权每天因时间流逝损失的价值。📘 [Theta](https://hft.md/formulas/options/theta/)
- **Time-series momentum（时间序列动量）**：资产自身过去的收益能预测它未来的收益。见 [TSMOM](strategies/multi-asset/time-series-momentum.zh-CN.md)。
- **Turnover（换手率）**：每期交易掉组合的多大比例；决定成本。

## U–Z

- **Universe（标的池）**：一个策略可以交易的资产集合。
- **VaR（在险价值）**：在 x% 置信度下不会被超过的亏损。📘 [VaR](https://hft.md/formulas/risk/value-at-risk/)
- **Vega**：期权价格对隐含波动率的敏感度。📘 [Vega](https://hft.md/formulas/options/vega/)
- **Volatility（波动率）**：收益的标准差，默认的风险度量。📘 [波动率缩放](https://hft.md/formulas/time-series/volatility-scaling/)
- **Volatility targeting（波动率目标）**：缩放敞口以维持恒定风险。见[波动率目标](strategies/multi-asset/volatility-targeting.zh-CN.md)。
- **VWAP（成交量加权均价）**：按成交量加权的平均价格；既是基准也是一种执行算法。📘 [VWAP](https://hft.md/formulas/market-making/vwap/)
- **Walk-forward（前向滚动）**：反复在过去数据上优化、在下一段未见过的时期上测试。
- **Z-score（Z 分数）**：某个值偏离其均值多少个标准差。📘 [Z 分数](https://hft.md/formulas/distributions/z-score/)

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Quiz%20me%20on%20quant%20trading%20vocabulary.%20Pick%2010%20terms%20%28Sharpe%2C%20drawdown%2C%20alpha%2C%20beta%2C%20contango%2C%20funding%20rate%2C%20look-ahead%20bias%2C%20Kelly%2C%20implied%20volatility%2C%20turnover%29%2C%20ask%20me%20to%20define%20each%20in%20my%20own%20words%20one%20at%20a%20time%2C%20then%20correct%20and%20sharpen%20my%20definitions.)

> [!TIP]
> **觉得有用？** 我几乎每天都在 𝕏 上发布一个新的免费量化 / Claude 交易资源。  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · 3D 数学在 **[hft.md](https://hft.md)** · Claude Code 工具在 **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ 学习地图](learning-map/README.zh-CN.md)** · **[🏠 首页](README.zh-CN.md)** · **[📈 策略](strategies/README.zh-CN.md)** · **[🤖 用 Claude 做交易](claude/README.zh-CN.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>由 <a href="https://x.com/RitOnchain">@RitOnchain</a> 制作 · 在 <a href="https://hft.md">hft.md</a> 学数学 · Claude Code 交易工具在 <a href="https://quants.md">quants.md</a> · 仅供教育，非投资建议</sub>

</div>
