"""
Regression tests for the numbers qtlib and the scripts print. Offline, no extra packages.
Run:  python -m unittest discover -s code/tests
"""
import contextlib, importlib, io, pathlib, sys, types, unittest
from unittest import mock

CODE = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE), str(CODE / "strategies")]
import numpy as np
import pandas as pd
import qtlib


def run_script(name, prices=None, args=()):
    """Run a strategy's main(); return the (prices, weights, cost_bps) it sent to backtest()."""
    module, seen = importlib.import_module(name), {}

    def spy(px, w, cost_bps=10.0, lag=1):
        seen.update(px=px, w=w, cost_bps=cost_bps)
        return qtlib.backtest(px, w, cost_bps, lag)

    load = module.load_prices if prices is None else (lambda *a, **k: prices)
    with mock.patch.object(module, "backtest", spy), mock.patch.object(module, "load_prices", load), \
         mock.patch.object(sys, "argv", [name, "--synthetic", *args]), \
         contextlib.redirect_stdout(io.StringIO()):
        module.main()
    return seen["px"], seen["w"], seen["cost_bps"]


class Timing(unittest.TestCase):
    def test_signal_on_day_t_trades_at_close_of_t_plus_lag(self):
        days = pd.bdate_range("2024-01-01", periods=6)
        px = pd.DataFrame({"A": 100 * np.cumprod([1, 1.01, 1.02, 1.03, 1.04, 1.05])}, index=days)
        w = pd.DataFrame({"A": [0, 1.0, 0, 0, 0, 0]}, index=days)      # signal on day 1 only
        for lag, earned_on in ((0, 2), (1, 3), (2, 4)):
            gross = qtlib.backtest(px, w, 0, lag)["gross"]
            self.assertEqual(list(gross[gross.abs() > 1e-12].index), [days[earned_on]])

    def test_turn_of_month_owns_last_day_and_first_n_days(self):
        for n in (1, 3, 5):
            px, w, _ = run_script("turn_of_month", args=["--days-after", str(n)])
            idx = px.index
            months = pd.Series(1, index=idx).groupby([idx.year, idx.month])
            day_no, days_in = months.cumsum(), months.transform("sum")
            want = (day_no == days_in) | (day_no <= n)
            # price that moves only on one day reveals whether that day's return was owned
            moves = pd.DataFrame({px.columns[0]: 1.01 ** np.arange(len(idx))}, index=idx)
            owned = qtlib.backtest(moves, w, 0)["gross"] > 1e-12
            np.testing.assert_array_equal(owned.iloc[5:], want.loc[owned.index].iloc[5:])


class MissingPrices(unittest.TestCase):
    def test_loss_across_a_gap_is_kept(self):
        px = pd.DataFrame({"A": [100, 100, 100, np.nan, 50, 50.0]}, index=pd.bdate_range("2024-01-01", periods=6))
        gross = qtlib.backtest(px, px * 0 + 1, 0)["gross"]
        self.assertAlmostEqual((1 + gross).prod() - 1, -0.5)

    def test_loader_fills_short_gaps_only(self):
        days = pd.bdate_range("2024-01-01", periods=20)
        a, b = np.arange(100.0, 120.0), np.arange(200.0, 220.0)
        a[3] = np.nan            # one missing day
        b[8:] = np.nan           # delisted
        data = pd.concat({"Close": pd.DataFrame({"A": a, "B": b}, index=days)}, axis=1)
        fake = types.SimpleNamespace(download=lambda *args, **kw: data)
        with mock.patch.dict(sys.modules, yfinance=fake):
            px = qtlib.load_prices(["A", "B"])
        self.assertEqual(px["A"].iloc[3], 102.0)
        self.assertTrue(px["B"].iloc[13:].isna().all())


class Annualisation(unittest.TestCase):
    def test_years_match_the_calendar(self):
        for make in (pd.date_range, pd.bdate_range):                   # 7-day crypto, 5-day stocks
            days = make("2015-01-01", "2024-12-31")
            r = pd.Series(np.random.default_rng(0).normal(0, 0.01, len(days)), index=days)
            self.assertAlmostEqual(qtlib.stats(r)["years"], 10, delta=0.5)


class Scripts(unittest.TestCase):
    def test_crypto_cost_default_and_override(self):
        self.assertEqual(run_script("crypto_trend")[2], 20.0)
        self.assertEqual(run_script("crypto_trend", args=["--cost-bps", "10"])[2], 10.0)

    def test_pairs_signal_ignores_price_units(self):
        rng, days = np.random.default_rng(0), pd.bdate_range("2015-01-01", "2024-12-31")
        common, gap = np.cumsum(rng.normal(0, 0.011, len(days))), np.zeros(len(days))
        for t in range(1, len(days)):
            gap[t] = 0.95 * gap[t - 1] + rng.normal(0, 0.006)          # gap that closes over time
        px = pd.DataFrame({"KO": 50 * np.exp(common + gap), "PEP": 80 * np.exp(common)}, index=days)
        w = run_script("pairs_trading", px)[1]
        self.assertGreater(w.abs().sum().sum(), 0)
        cents = run_script("pairs_trading", px * [1, 0.01])[1]
        np.testing.assert_allclose(w, cents, atol=1e-6)


if __name__ == "__main__":
    unittest.main()
