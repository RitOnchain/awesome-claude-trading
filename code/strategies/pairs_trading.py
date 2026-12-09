"""
Pairs trading with a rolling z-score (in the spirit of Gatev, Goetzmann & Rouwenhorst, 2006).
Estimate the hedge ratio between two related assets on a rolling window,
trade the spread when it is stretched (|z| > 2), exit when it returns to normal (|z| < 0.5).

Guide: strategies/equities/pairs-trading.md
By @RitOnchain · https://x.com/RitOnchain · maths at https://hft.md
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
from qtlib import base_args, load_prices, backtest, report, maybe_plot

def main():
    p = base_args(__doc__.splitlines()[1], ["KO", "PEP"], start="2010-01-01")
    p.add_argument("--window", type=int, default=120)
    p.add_argument("--entry", type=float, default=2.0)
    p.add_argument("--exit", type=float, default=0.5)
    a = p.parse_args()
    y_t, x_t = a.tickers[:2]
    px = load_prices([y_t, x_t], a.start, a.end, a.synthetic)
    ly, lx = np.log(px[y_t]), np.log(px[x_t])
    roll_y, roll_x = ly.rolling(a.window), lx.rolling(a.window)
    beta = roll_y.cov(lx) / roll_x.var()
    alpha = roll_y.mean() - beta * roll_x.mean()
    # Today's regression residual. Without alpha, small moves in beta times the log-price level swamp it.
    spread = ly - alpha - beta * lx
    resid_var = roll_y.var() - beta ** 2 * roll_x.var()          # residual variance in the same window
    z = spread / np.sqrt(resid_var.where(resid_var > 0))
    pos = pd.Series(0.0, index=px.index)
    state = 0.0
    for t in px.index:
        zt = z.at[t]
        if np.isnan(zt):
            pos.at[t] = 0.0; continue
        if state == 0 and zt > a.entry: state = -1.0      # spread rich: short y, long x
        elif state == 0 and zt < -a.entry: state = 1.0    # spread cheap: long y, short x
        elif state != 0 and abs(zt) < a.exit: state = 0.0
        pos.at[t] = state
    gross = 1 + beta.abs()
    w = pd.DataFrame({y_t: pos / gross, x_t: -pos * beta / gross}).fillna(0)
    res = backtest(px, w, a.cost_bps)
    report(res, f"pairs {y_t}/{x_t}")
    maybe_plot(res, f"pairs {y_t} {x_t}", a.plot)

if __name__ == "__main__":
    main()
