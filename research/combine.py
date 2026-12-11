"""Combine the strategy return streams and check whether any blend beats the best single strategy.

Inputs (both net of each strategy's own trading costs):
  out/strategy_returns.csv          the 13 scripts in code/strategies (run_strategies.py)
  returns/qt_momentum_returns.csv  the OpenCharts momentum/quality suite (see returns/README.md)

Combination rules are walk-forward: weights at a month end use returns up to that day only,
are applied from the next day, and pay 5 bps on turnover.

Usage: python research/combine.py
Writes out/combinations.json and prints the tables.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "code"))

from qtlib import month_ends, stats  # noqa: E402

COST_BPS = 5.0
BENCH = ["SPY", "QQQ"]


# ------------------------------------------------------------------ loading
def load_streams(qt_file="returns/qt_momentum_returns.csv"):
    repo = pd.read_csv(HERE / "out" / "strategy_returns.csv", index_col=0, parse_dates=True)
    qt = pd.read_csv(HERE / qt_file, index_col=0, parse_dates=True)
    qt = qt.drop(columns=[c for c in BENCH if c in qt.columns])
    return repo.sort_index(), qt.sort_index()


# ------------------------------------------------------------------ weights
def target_weights(rets: pd.DataFrame, kind: str, k: int = 3) -> pd.DataFrame:
    """Month-end target weights from past data only.

    kind = "ew" (equal weight among available), "inv_vol" (inverse 63-day vol),
    or "top_sharpe" (best k trailing 252-day Sharpes, long only).
    """
    me = month_ends(rets.index)
    w = pd.DataFrame(0.0, index=me, columns=rets.columns)
    for t in me:
        hist = rets.loc[:t]
        ww = pd.Series(dtype=float)
        if kind == "ew":
            ok = hist.iloc[-1].notna()
            ww = pd.Series(1.0, index=hist.columns[ok])
        elif kind == "inv_vol":
            v = hist.iloc[-63:].std()
            ok = v.notna() & (v > 0)
            ww = 1.0 / v[ok]
        elif kind == "top_sharpe":
            h = hist.iloc[-252:]
            ok = h.count() >= 120
            sr = h.mean() / h.std()
            ww = sr[ok].dropna().nlargest(k).clip(lower=0.0)
            if ww.sum() <= 0:
                ok = hist.iloc[-1].notna()
                ww = pd.Series(1.0, index=hist.columns[ok])
        if ww.sum() > 0:
            w.loc[t, ww.index] = ww / ww.sum()
    return w.reindex(rets.index).ffill().fillna(0.0)


def run_blend(rets: pd.DataFrame, kind: str, k: int = 3) -> pd.Series:
    weights = target_weights(rets, kind, k)
    held = weights.shift(1).fillna(0.0)
    gross = (held * rets.fillna(0.0)).sum(axis=1)
    turnover = held.diff().abs().sum(axis=1).fillna(held.abs().sum(axis=1))
    net = gross - turnover * COST_BPS / 1e4
    first = held.abs().sum(axis=1).gt(0).idxmax()
    return net.loc[first:]


# ------------------------------------------------------------------ scoring
def score(series: pd.Series) -> dict:
    s = stats(series.dropna())
    cut = series.dropna().index[int(len(series.dropna()) * 0.7)]
    h = stats(series.loc[cut:].dropna())
    return {"full": s, "holdout": h, "holdout_start": str(cut.date())}


def fmt(name: str, sc: dict) -> str:
    f, h = sc["full"], sc["holdout"]
    return (f"{name:<42} {f['CAGR %']:7.2f} {f['Vol %']:6.1f} {f['Sharpe']:6.2f} "
            f"{f['t-stat']:6.2f} {f['MaxDD %']:8.1f} | holdout {h['CAGR %']:7.2f} "
            f"{h['Sharpe']:6.2f} {h['MaxDD %']:8.1f}")


HEADER = (f"{'strategy / blend':<42} {'CAGR%':>7} {'Vol%':>6} {'Sharp':>6} "
          f"{'t':>6} {'MaxDD%':>8} | holdout {'CAGR%':>7} {'Sharp':>6} {'MaxDD%':>8}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--qt-file", default="returns/qt_momentum_returns.csv",
                    help="momentum family return file, relative to research/")
    ap.add_argument("--exclude", nargs="*", default=[], help="stream names to drop")
    ap.add_argument("--tag", default="", help="suffix for the output json")
    args = ap.parse_args()

    repo, qt = load_streams(args.qt_file)
    for frame in (repo, qt):
        drop = [c for c in args.exclude if c in frame.columns]
        if drop:
            frame.drop(columns=drop, inplace=True)
    out: dict = {"inputs": {"repo": list(repo.columns), "qt": list(qt.columns)}}
    print(f"repo streams: {repo.shape}, {repo.index[0].date()} -> {repo.index[-1].date()}")
    print(f"qt streams:   {qt.shape}, {qt.index[0].date()} -> {qt.index[-1].date()}")

    # ---- 1. every single strategy, ranked on its own full sample
    singles = {}
    for name, s in list(repo.items()) + list(qt.items()):
        singles[name] = score(s)
    out["singles"] = singles
    rank = sorted(singles.items(), key=lambda kv: kv[1]["full"].get("Sharpe", -9), reverse=True)
    print("\n== every strategy, full sample (ranked by Sharpe) ==")
    print(HEADER)
    for name, sc in rank:
        print(fmt(name, sc))

    # ---- 2. blends inside each family
    blends = {}
    for label, frame in (("repo", repo), ("qt", qt)):
        for kind, k in (("ew", 0), ("inv_vol", 0), ("top_sharpe", 3)):
            s = run_blend(frame, kind, k)
            blends[f"{label}:{kind}{'' if not k else '-top'+str(k)}"] = s
    # ---- 3. cross-family blends on the window both families share
    start = max(repo.dropna(how="all").index[0], qt.dropna(how="all").index[0])
    common = pd.concat([repo, qt], axis=1).loc[start:]
    cross = common.copy()
    # keep columns that have data from the common start
    usable = [c for c in cross.columns if cross[c].loc[start:].notna().sum() > 500]
    cross = cross[usable].loc[start:]
    for kind, k in (("ew", 0), ("inv_vol", 0), ("top_sharpe", 3)):
        blends[f"all:{kind}{'' if not k else '-top'+str(k)}"] = run_blend(cross, kind, k)
    best_qt = max(qt.columns, key=lambda c: singles[c]["full"].get("Sharpe", -9))
    repo_common = {c: stats(common[c].dropna()) for c in repo.columns}
    best_repo = max(repo_common, key=lambda c: repo_common[c]["Sharpe"])
    repo_ew = repo.mean(axis=1, skipna=True)
    pairs = {
        f"pair:{best_qt}+{best_repo}": (qt[best_qt].add(repo[best_repo], fill_value=0) / 2).dropna(),
        f"pair:{best_qt}+repo-ew": (qt[best_qt].add(repo_ew, fill_value=0) / 2).dropna(),
    }
    # pair our best with each of the best repo books on the common window
    top_repo = sorted(repo_common, key=lambda c: repo_common[c]["Sharpe"], reverse=True)[:5]
    for name in top_repo:
        if name != best_repo:
            pairs[f"pair:{best_qt}+{name}"] = (qt[best_qt].add(repo[name], fill_value=0) / 2).dropna()
    t1, t2 = top_repo[:2]
    pairs[f"triple:{best_qt}+{t1}+{t2}"] = pd.concat(
        [qt[best_qt], repo[t1], repo[t2]], axis=1).mean(axis=1).dropna()
    blends.update(pairs)
    out["cross_window"] = {"start": str(start.date()), "n_streams": len(usable)}

    summary = {name: score(s) for name, s in blends.items()}
    out["blends"] = summary
    print(f"\n== blends (held out on each stream's last 30%) ==")
    print(HEADER)
    for name, sc in sorted(summary.items(), key=lambda kv: kv[1]["full"].get("Sharpe", -9), reverse=True):
        print(fmt(name, sc))

    # ---- 4. fair ranking: every strategy on the window they all share
    common_rank = {}
    for c in common.columns:
        s = common[c].dropna()
        if len(s) > 500:
            common_rank[c] = stats(s)
    out["common_window_ranking"] = {"start": str(start.date()), "rows": common_rank}
    print(f"\n== every strategy on the common window ({start.date()} ->) ==")
    print(f"{'strategy':<28} {'CAGR%':>7} {'Vol%':>6} {'Sharp':>6} {'t':>6} {'MaxDD%':>8}")
    for c, sc in sorted(common_rank.items(), key=lambda kv: kv[1]["Sharpe"], reverse=True):
        print(f"{c:<28} {sc['CAGR %']:7.2f} {sc['Vol %']:6.1f} {sc['Sharpe']:6.2f} "
              f"{sc['t-stat']:6.2f} {sc['MaxDD %']:8.1f}")

    # ---- 5. diversification: where does the correlation help?
    both = pd.concat([repo, qt], axis=1).loc[start:]
    corr = both.corr(min_periods=250)
    out["correlation"] = {
        "avg_within_repo": float(corr.loc[repo.columns, repo.columns].where(
            ~np.eye(len(repo.columns), dtype=bool)).stack().mean()),
        "avg_within_qt": float(corr.loc[qt.columns, qt.columns].where(
            ~np.eye(len(qt.columns), dtype=bool)).stack().mean()),
        "avg_cross": float(corr.loc[qt.columns, repo.columns].stack().mean()),
        "best_repo_diversifier_of_qt_best": corr.loc[best_qt, repo.columns].idxmin(),
        "corr_of_that_pair": float(corr.loc[best_qt, repo.columns].min()),
    }
    print("\n== correlation (daily, common window) ==")
    for k, v in out["correlation"].items():
        print(f"  {k}: {v}")

    (HERE / "out").mkdir(exist_ok=True)
    out_path = HERE / "out" / (f"combinations{('_' + args.tag) if args.tag else ''}.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nsaved {out_path}")


if __name__ == "__main__":
    main()
