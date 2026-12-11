# research: backtest everything, then combine

This folder runs all 13 strategies in `code/strategies` on real Yahoo data, lines
them up with the OpenCharts momentum suite, and asks two questions:

1. Is any single strategy actually better than momentum?
2. Does combining them beat the best single book?

Everything reuses `code/qtlib.py` (next-bar execution, costs on turnover, full
sample + hold-out) and adds no dependencies.

## Files

| File | What it does |
| --- | --- |
| `run_strategies.py` | runs every script in `code/strategies`, caches Yahoo data in `build/`, writes `out/strategy_returns.csv` |
| `combine.py` | blends the return streams (equal weight, inverse vol, trailing-Sharpe top 3) with walk-forward weights and 5 bps on turnover; writes `out/combinations.json` |
| `returns/qt_momentum_returns.csv` | daily net returns of the 12-bar momentum/quality suite on the OpenCharts US-equity cache (2016-02 → 2026-11), exported from the sibling `quant-trading-math` backtest |
| `returns/qt_quality_returns.csv` | same suite restricted to point-in-time quality stocks (the requested re-run, no crypto) |
| `returns/qt_momentum_stats.json` | its per-variant stats |
| `out/` | the run outputs used by `REPORT.md` |

## Run it

```bash
python research/run_strategies.py        # real Yahoo data (needs yfinance)
python research/combine.py
# quality stocks only, no crypto (the re-run in REPORT.md):
python research/combine.py --qt-file returns/qt_quality_returns.csv \
    --exclude crypto_trend --tag quality
```

Offline smoke test of the runner: `python research/run_strategies.py --synthetic`.

The momentum stream comes from a separate checkout of `quant-trading-math` plus the
local OpenCharts cache:

```bash
cd quant-trading-math/backtest
python run_backtest.py --data-root ../../OpenCharts
```

## Read

`REPORT.md` has the results and the caveats. The short version: the repo's
low-volatility, trend and volatility-targeting books beat momentum on Sharpe, but
with 24 strategies tried none is statistically proven; blending momentum with the
diversifying books is the part that holds up on risk grounds.
