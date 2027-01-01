"""HMM_A05B: A05B week-bullish picks kept only when the market is in the HMM's turbulent state.

`cards/HMM_A05B.yml`; model in `strategies/hmm_regime.py`. One verdict per date for every pick, like
G5 (`strategies/g_gates.py`), which this is meant to beat. Compare with A05B alone, with G_A05B_G5 and
with the complement `strategies/hmm_a05b_not.py`.
"""

from __future__ import annotations

import pandas as pd

from strategies import a05b_max_effect_ranked as a05b, g_gates
from strategies.hmm_regime import turbulent_probability

THRESHOLD = 0.5


def probability(history: pd.DataFrame) -> float | None:
    return turbulent_probability(g_gates.universe_returns(g_gates._adjusted_tail(history)))


def gated(history: pd.DataFrame, turbulent: bool) -> pd.Series:
    base = g_gates.trigger_side_scores("a05b", history)
    p = None if base.empty else probability(history)
    return base if p is not None and (p > THRESHOLD) == turbulent else base.iloc[0:0]


def fired(history: pd.DataFrame, symbol: str, turbulent: bool) -> str:
    name = "HMM_A05B" if turbulent else "HMM_A05B_NOT"
    if symbol not in gated(history, turbulent).index:
        return f"{name}: no A05B bullish pick, or the market state does not match, abstain"
    return f"{name}: market in the {'turbulent' if turbulent else 'calm'} state. " + a05b.rules_fired(history, symbol)


def score(history: pd.DataFrame) -> pd.Series:
    return gated(history, True)


def rules_fired(history: pd.DataFrame, symbol: str) -> str:
    return fired(history, symbol, True)
