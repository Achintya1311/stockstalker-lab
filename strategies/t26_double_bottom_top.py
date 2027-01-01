"""T26: double bottom / double top, signalled only on a confirmed neckline breakout (`cards/T26.yml`).

Textbook chart pattern (Edwards and Magee 1948; Bulkowski's pattern statistics), restated in the lab's own
words; no code copied. Nothing here is assumed to work (SPEC.md section 5).

Bullish, on adjusted daily bars up to the signal session S (bearish is the exact mirror):
  1. A swing low is a bar whose low is below the `SWING` lows before it and not above the `SWING` lows after it.
     It counts only once all `SWING` later bars are visible, so a signal is never dated before its last swing
     could be known.
  2. A and B are the two most recent swing lows, within `TOLERANCE` ATR of each other.
  3. The neckline is the highest high between them, at least `DEPTH` ATR above the higher low.
  4. S is the FIRST close above the neckline since B, at most `MAX_WAIT` sessions after B, and no close since B
     fell below the lower of the two lows. If the first close through came before B was confirmed, the pattern
     is spent and never signals.
  No breakout means no pattern: a shape still forming abstains.
Strength = (close at S - neckline) / ATR(14) at S. Bars, ATR and the judged symbols come from
`strategies/guru_core.py`. Reasoning text names conditions only, never a price level.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from strategies import guru_core as core

SWING = 5
TOLERANCE = 0.6
DEPTH = 1.8          # three tolerances
MAX_WAIT = 40


def _double_bottom(o, h, l, c) -> tuple[float, int, int] | None:
    """(strength, sessions between the lows, sessions from the second low to S), or None."""
    s = len(c) - 1
    if s + 1 < core.MIN_ROWS:
        return None
    w = np.lib.stride_tricks.sliding_window_view(l, 2 * SWING + 1)
    mid = w[:, SWING]
    swings = np.flatnonzero((mid < w[:, :SWING].min(axis=1)) & (mid <= w[:, SWING + 1:].min(axis=1))) + SWING
    if len(swings) < 2:
        return None
    a, b = int(swings[-2]), int(swings[-1])
    neck = h[a + 1:b].max()
    since = c[b + 1:s]
    if s - b > MAX_WAIT or c[s] <= neck or since.max() > neck or since.min() < min(l[a], l[b]):
        return None
    r = core.atr(h, l, c)
    known = r[b + SWING]   # the scale on the session B was confirmed
    if not (known > 0 and r[s] > 0) or abs(l[a] - l[b]) > TOLERANCE * known or neck - max(l[a], l[b]) < DEPTH * known:
        return None
    return float((c[s] - neck) / r[s]), b - a, s - b


def detect(o, h, l, c) -> tuple[int, float, int, int] | None:
    """(side, strength, gap, wait) for the pattern confirmed on the last bar; None when there is none."""
    hits = [(side, *hit) for side, bars in ((1, (o, h, l, c)), (-1, core.flip(o, h, l, c)))
            if (hit := _double_bottom(*bars)) is not None]
    return hits[0] if len(hits) == 1 else None


def _hits(history: pd.DataFrame) -> dict[str, tuple[int, float, int, int]]:
    found = {sym: detect(*core._bars(g)) for sym, g in core.tail(history).groupby("symbol", sort=False)}
    return {sym: hit for sym, hit in found.items() if hit is not None}


def score(history: pd.DataFrame) -> pd.Series:
    return pd.Series({sym: side * strength for sym, (side, strength, _, _) in _hits(history).items()}, dtype=float)


def rules_fired(history: pd.DataFrame, symbol: str) -> str:
    adj = core.tail(history)
    hit = detect(*core._bars(adj[adj["symbol"] == symbol]))
    if hit is None:
        return "T26 double bottom / top: no pattern confirmed by a breakout on the last session, abstain"
    side, strength, gap, wait = hit
    name, word = ("double bottom", "bullish") if side > 0 else ("double top", "bearish")
    return (f"T26 {name}: two matching swings {gap} sessions apart, first close through the neckline "
            f"{wait} sessions after the second; {strength:.2f} ATR beyond it -> score {side * strength:+.4f} ({word})")
