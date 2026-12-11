# Backtest everything: 24 strategies, then combinations

Run 2026-12-11 · data through 2026-12-11 · 10 bps on the strategy's own turnover,
5 bps on the combination layer · educational only, not investment advice.

## TL;DR

- All 12 portfolio scripts in `code/strategies` plus the 12-stream OpenCharts
  momentum suite were run on real data (the 13th script is a diagnostic, see below).
- On the shared 2016-02 → 2026-12 window the best single books are **crypto trend
  (Sharpe 1.14), volatility targeting on SPY (0.91), risk parity (0.82), low
  volatility (0.76) and GTAA trend filter (0.73)**. Our best momentum variant,
  12-1 momentum / 6m vol, is 6th at **0.64**.
- But 24 strategies is a lot of tries: with this cross-section's Sharpe dispersion
  the luckiest worthless book is expected to show **~0.96 annualized Sharpe**.
  Deflated Sharpe probabilities: crypto 0.71, vol targeting 0.49, momentum 0.20.
  **No single book is statistically proven.**
- Combining is where the evidence is better: **50/50 momentum + crypto trend =
  Sharpe 1.02 (hold-out 1.10), max drawdown -34% vs -42% for momentum alone**.
  Adding vol targeting (triple) gives 0.95 with t = 4.9.
- Within-family blending does not beat the best member (all 12 momentum variants
  are 0.76 correlated). Cross-family blending does, because the two families are
  only **0.30** correlated.

## What was run

| Family | Books | Data | Period |
| --- | --- | --- | --- |
| `code/strategies` (this repo) | 12 portfolios | Yahoo Finance, each script's default tickers | 1995-2026, varying |
| OpenCharts momentum suite | 12 variants | `OpenCharts/rs-log/ticker_cache`, 11,268 US symbols | 2016-02 → 2026-11 |

The 13th script, `overnight_vs_intraday.py`, has no portfolio output - it is a
diagnostic. On SPY since 2000: overnight (close→open) 7.2% CAGR, Sharpe 0.67;
intraday (open→close) 0.7%, Sharpe 0.12; buy & hold 7.9%, Sharpe 0.49. The equity
premium is earned overnight, but capturing it means paying two spreads a day.

## Every strategy on the common window

2016-02-01 onward, ranked by Sharpe. `crypto_trend` only has data from 2017.

| Strategy | CAGR % | Vol % | Sharpe | t | MaxDD % |
|---|---:|---:|---:|---:|---:|
| crypto_trend | 25.70 | 22.2 | 1.14 | 4.30 | -41.3 |
| volatility_targeting | 13.37 | 15.0 | 0.91 | 3.01 | -19.2 |
| risk_parity | 5.68 | 7.1 | 0.82 | 2.69 | -18.0 |
| low_volatility | 10.21 | 14.1 | 0.76 | 2.51 | -25.6 |
| gtaa_trend_filter | 4.96 | 7.0 | 0.73 | 2.40 | -9.4 |
| **mom12_1_voladj** | 16.97 | 33.3 | **0.64** | 2.10 | -41.6 |
| dual_momentum | 8.07 | 16.1 | 0.56 | 1.85 | -33.7 |
| mom12_1_minvar | 14.52 | 35.0 | 0.56 | 1.85 | -48.3 |
| ew_universe | 9.32 | 19.3 | 0.56 | 1.84 | -39.0 |
| mom12_1_decile | 11.74 | 28.1 | 0.54 | 1.76 | -42.1 |
| mom12_1_top50 | 13.27 | 41.5 | 0.51 | 1.67 | -59.0 |
| mom12_1_kellygate | 9.31 | 40.4 | 0.42 | 1.39 | -59.0 |
| mom12_1_mv | 8.10 | 41.0 | 0.40 | 1.30 | -62.5 |
| mom12_1_voltarget | 8.19 | 37.1 | 0.40 | 1.31 | -57.8 |
| mom12_1_ls | 3.30 | 15.6 | 0.29 | 0.94 | -20.9 |
| mom6_1_top50 | 2.22 | 40.9 | 0.26 | 0.85 | -76.8 |
| time_series_momentum | 1.20 | 5.3 | 0.25 | 0.83 | -14.0 |
| turn_of_month | 1.00 | 7.4 | 0.17 | 0.57 | -13.7 |
| betting_against_beta | -0.05 | 19.5 | 0.10 | 0.31 | -37.1 |
| rev1m_top50 | -5.43 | 42.0 | 0.08 | 0.26 | -83.0 |
| mom3_1_top50 | -6.99 | 39.1 | 0.01 | 0.04 | -91.5 |
| momentum_cross_sectional | -4.82 | 23.7 | -0.09 | -0.30 | -49.7 |
| pairs_trading | -2.62 | 6.6 | -0.37 | -1.21 | -31.5 |
| short_term_reversal | -19.35 | 23.5 | -0.80 | -2.62 | -91.6 |

### Is any other strategy better?

On point estimates, yes: five books beat our momentum pattern, and they do it
with a third to a half of its volatility and drawdown. Two different questions
though:

- **Is the ranking real?** With 24 books, monthly Sharpe dispersion 0.139, the
  expected maximum Sharpe by luck alone is 0.276 monthly ≈ **0.96 annualized**.
  Only `crypto_trend` (1.14) clears that, and its deflated Sharpe is 0.71 - not
  0.95. It is also one asset class, from 2017, at 22% vol. Treat it as promising,
  not proven.
- **Which books diversify momentum?** Here the answer is clean: the low-vol,
  trend and vol-targeting books (correlation with our best: 0.30 average across
  families, vs 0.76 between momentum variants).

## Combinations

Blends apply month-end weights from past data only, hold for a month, and pay
5 bps on turnover. The hold-out is each stream's last 30%.

| Blend | CAGR % | Vol % | Sharpe | t | MaxDD % | hold-out Sharpe | hold-out MaxDD % |
|---|---:|---:|---:|---:|---:|---:|---:|
| momentum + crypto trend | 19.14 | 18.9 | **1.02** | 3.99 | -34.4 | **1.10** | -21.0 |
| momentum + crypto + vol target | 15.57 | 16.7 | 0.95 | 4.88 | -35.8 | 0.85 | -27.9 |
| momentum + low volatility | 10.33 | 15.1 | 0.73 | 3.31 | -30.8 | 0.83 | -18.8 |
| all 24, equal weight | 10.50 | 16.3 | 0.69 | 2.70 | -35.5 | 0.33 | -23.4 |
| momentum + volatility targeting | 9.80 | 16.5 | 0.65 | 3.04 | -27.8 | 0.79 | -25.4 |
| momentum + risk parity | 8.20 | 13.8 | 0.64 | 2.81 | -25.3 | 0.43 | -23.1 |
| all 12 repo books, equal weight | 5.77 | 10.0 | 0.61 | 3.67 | -23.4 | 0.54 | -23.4 |
| momentum + repo equal weight | 6.02 | 11.2 | 0.58 | 3.50 | -26.7 | 0.73 | -26.7 |
| all 24, inverse vol | 3.95 | 8.4 | 0.50 | 1.96 | -18.1 | 0.79 | -11.7 |
| all 12 momentum variants, equal weight | 8.47 | 31.1 | 0.42 | 1.37 | -50.7 | 0.27 | -42.9 |

Average pairwise daily correlation: **0.17 within the repo family, 0.76 within
the momentum family, 0.30 across them**. Our momentum book's best diversifier is
`betting_against_beta` (correlation -0.04).

What this says:

- **Do not average momentum variants.** They are one bet; the blend is worse
  than the best member.
- **Do pair momentum with a different risk source.** The 50/50 with crypto trend
  roughly doubles the Sharpe of the repo book alone and cuts drawdown by 8
  points, and it is not one lucky split (hold-out is higher than full sample).
- **The defensive books are the sane add.** Momentum + low vol is the most
  boring 0.73-0.83 Sharpe in the table, with a -30% drawdown.

## Caveats

- Yahoo Finance data with each script's default tickers; all universes are
  currently-listed ETFs, so there is survivorship bias.
- `crypto_trend` starts in 2017 and is a single, very volatile asset class.
- The momentum stream has its own biases (survivorship in the OpenCharts cache,
  price-only returns); see the `quant-trading-math` backtest report.
- Combinations were chosen after looking at the singles: the pair and triple are
  hypotheses, and the DSR above (0.71 for the best single) applies to them too.
- Hold-out windows are per stream, not one shared calendar split.

## Reproduce

```bash
python research/run_strategies.py
python research/combine.py
```
