"""Run every strategy in ``code/strategies`` on real market data and save the return streams.

Each script keeps its own universe and rules; this runner only:
  * caches Yahoo Finance downloads under ``research/build/`` (parquet),
  * captures the ``qtlib.report`` table instead of printing it,
  * writes ``research/out/strategy_returns.csv`` (daily net returns) and
    ``research/out/strategy_stats.json`` (the same table the script prints).

Usage:
    python research/run_strategies.py                 # real Yahoo data
    python research/run_strategies.py --synthetic     # offline smoke test

No new dependencies: pandas, numpy and yfinance, like ``code/requirements.txt``.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"
STRATEGIES = CODE / "strategies"
OUT = Path(__file__).resolve().parent / "out"
CACHE = Path(__file__).resolve().parent / "build" / "yf"


def load_qtlib():
    sys.path.insert(0, str(CODE))
    import qtlib

    return qtlib


def cached_loader(qtlib, synthetic: bool):
    original = qtlib.load_prices

    def load_prices(tickers, start="2005-01-01", end=None, synthetic=False, with_open=False):
        if synthetic:
            return original(tickers, start, end, True, with_open)
        tickers = list(tickers)
        key = hashlib.md5(
            ("|".join(sorted(tickers)) + f"|{start}|{end}").encode()
        ).hexdigest()[:16]
        CACHE.mkdir(parents=True, exist_ok=True)
        path = CACHE / f"{key}.parquet"
        if path.exists():
            frame = pd.read_parquet(path)
        else:
            close, open_ = original(tickers, start, end, False, True)
            frame = pd.concat({"Close": close, "Open": open_}, axis=1)
            frame.to_parquet(path)
        close = frame["Close"]
        open_ = frame["Open"]
        return (close, open_) if with_open else close

    return load_prices


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--synthetic", action="store_true")
    args = ap.parse_args()

    qtlib = load_qtlib()
    qtlib.load_prices = cached_loader(qtlib, args.synthetic)

    captured: list[dict] = []

    def capture_report(result, name="strategy", benchmark=None, holdout=0.30):
        captured.append({"name": name, "result": result, "benchmark": benchmark})
        return None

    qtlib.report = capture_report
    qtlib.maybe_plot = lambda *a, **k: None

    rows, returns = [], {}
    for path in sorted(STRATEGIES.glob("*.py")):
        modname = path.stem
        captured.clear()
        spec = importlib.util.spec_from_file_location(modname, path)
        mod = importlib.util.module_from_spec(spec)
        old_argv = sys.argv
        sys.argv = [str(path)] + (["--synthetic"] if args.synthetic else [])
        status = "ok"
        try:
            spec.loader.exec_module(mod)
            mod.main()
        except SystemExit as exc:  # a script can exit on missing data
            status = f"exit {exc.code}"
        except Exception as exc:  # keep going: one bad ticker must not stop the rest
            status = f"{type(exc).__name__}: {exc}"
        finally:
            sys.argv = old_argv
        if captured:
            item = captured[-1]
            net = item["result"]["net"]
            returns[modname] = net.rename(modname)
            rows.append({"script": modname, "name": item["name"], "status": status,
                         "start": str(net.index[0].date()), "end": str(net.index[-1].date())})
            print(f"  {modname:<24} {status:<10} {len(net):5d} days  {item['name']}")
        else:
            rows.append({"script": modname, "name": None, "status": status})
            print(f"  {modname:<24} {status:<10} no portfolio output")

    OUT.mkdir(parents=True, exist_ok=True)
    if returns:
        df = pd.DataFrame(returns).sort_index()
        df.to_csv(OUT / "strategy_returns.csv")
        print(f"\nsaved {OUT/'strategy_returns.csv'}  ({df.shape[1]} strategies x {len(df)} days)")
    with open(OUT / "strategy_runs.json", "w") as f:
        json.dump(rows, f, indent=2)
    print(f"saved {OUT/'strategy_runs.json'}")


if __name__ == "__main__":
    main()
