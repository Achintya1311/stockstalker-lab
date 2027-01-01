"""T26: internal bar strength, faded (`cards/T26.yml`).

IBS = (close - low) / (high - low) of the last bar, and score = 0.5 - IBS: a close near the
day's low is bullish, near its high bearish. A trading convention (the published template buys an
index when IBS is under 0.2); re-implemented from the definition, no code copied (SPEC.md section 5).

One bar only, so no split adjustment is needed. A bar with no range, or a close at its midpoint,
abstains. NSE's official close is the last half hour's average price, not the last trade, so
an IBS of exactly 0 or 1 is rare and the top five are seldom settled by ties.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def _ibs(last: pd.DataFrame) -> pd.Series:
    width = (last["high"] - last["low"]).astype(float)
    return (last["close"] - last["low"]) / width.where(width > 0)


def score(history: pd.DataFrame) -> pd.Series:
    """0.5 - IBS of each symbol's last visible bar."""
    if history.empty:
        return pd.Series(dtype=float)
    if "has_future" in history.columns:  # performance prefilter, as strategies/t01_sma_crossover.py
        eligible = history.loc[history["has_future"].fillna(False).astype(bool), "symbol"].unique()
        history = history[history["symbol"].isin(eligible)]
    last = history.sort_values("date").groupby("symbol", sort=False).tail(1).set_index("symbol")
    out = 0.5 - _ibs(last)
    return out[out.notna() & ~np.isclose(out, 0.0)].astype(float)


def rules_fired(history: pd.DataFrame, symbol: str) -> str:
    s = score(history[history["symbol"] == symbol])
    if symbol not in s.index:
        return "T26 internal bar strength: no range, or a close at the midpoint, abstain"
    return f"T26 internal bar strength: close at {0.5 - s[symbol]:.0%} of the day's range, {'bullish' if s[symbol] > 0 else 'bearish'}"
