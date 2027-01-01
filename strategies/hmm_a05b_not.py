"""HMM_A05B_NOT: the complement of `strategies/hmm_a05b.py` (A05B week-bullish picks in the calm state)."""

from strategies.hmm_a05b import fired, gated


def score(history):
    return gated(history, False)


def rules_fired(history, symbol):
    return fired(history, symbol, False)
