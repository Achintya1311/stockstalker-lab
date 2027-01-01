"""T26: fires only on the breakout session, never before its last swing is known, and finds no edge in noise."""

import numpy as np
import pandas as pd

from strategies import guru_core as core
from strategies import t26_double_bottom_top as t26
from strategies.t26_double_bottom_top_audit import run_all


def _bars(closes):
    c = np.asarray(closes, float)
    o = np.r_[c[0], c[:-1]]
    return o, np.maximum(o, c) + 0.5, np.minimum(o, c) - 0.5, c


def _path(second_low=90.0, rebound=(92, 94, 96, 97, 98, 98.5), last=101.0):
    """A base at 100, a low at 90, a peak near 99, a second low, a rebound, then `last`."""
    return _bars([100.0] * 60 + [98, 96, 94, 92, 90, 92, 94, 96, 98, 99, 98, 96, 94, 92, second_low, *rebound, last])


def _history(bars, symbol="AAA"):
    o, h, l, c = bars
    return pd.DataFrame({"date": pd.bdate_range("2016-01-01", periods=len(c)).strftime("%Y-%m-%d"), "symbol": symbol,
                         "open": o, "high": h, "low": l, "close": c, "prevclose": np.r_[c[0], c[:-1]], "volume": 1e6})


def test_double_bottom_fires_only_on_the_first_close_through_the_neckline():
    bars = _path()
    side, strength, gap, wait = t26.detect(*bars)
    assert (side, gap, wait) == (1, 10, 7)
    assert np.isclose(strength, (101.0 - 99.5) / core.atr(*bars[1:])[-1])
    assert t26.detect(*(x[:-1] for x in bars)) is None                   # the shape alone, before the breakout
    assert t26.detect(*_path(rebound=(92, 94, 96, 97, 98, 98.5, 101.0), last=102.0)) is None   # the day after it


def test_double_top_is_the_mirror():
    up, down = t26.detect(*_path()), t26.detect(*core.flip(*_path(), level=200.0))
    assert down[0] == -1 and np.isclose(down[1], up[1]) and down[2:] == up[2:]


def test_breakout_before_the_second_low_is_known_never_signals():
    fast = _path(rebound=(95, 101), last=102.0)                          # through the neckline two bars after B
    full = _bars(np.r_[fast[3], [103.0, 104.0, 105.0, 106.0]])
    for end in range(len(fast[3]) - 2, len(full[3]) + 1):
        assert t26.detect(*(x[:end] for x in full)) is None


def test_unequal_lows_and_a_broken_low_abstain():
    assert t26.detect(*_path(second_low=85.0)) is None
    assert t26.detect(*_path(rebound=(92, 94, 96, 97, 98, 89.0))) is None


def test_score_and_reasoning():
    h = pd.concat([_history(_path()), _history(_bars([100.0] * 82), "BBB")], ignore_index=True)
    s = t26.score(h)
    assert list(s.index) == ["AAA"] and s["AAA"] > 0
    assert "double bottom" in t26.rules_fired(h, "AAA") and "abstain" in t26.rules_fired(h, "BBB")
    assert t26.score(h.iloc[0:0]).empty


def test_audit():
    result = run_all()
    assert result["passed"], result


def noise_control(walks: int, seed: int = 0, n: int = 250, ahead: int = 5) -> tuple[int, int, float]:
    """Driftless random walks: (sessions judged, signals, share of signals right `ahead` sessions later)."""
    rng = np.random.default_rng(seed)
    judged, right = 0, []
    for _ in range(walks):
        ticks = 1000 + np.cumsum(rng.normal(0, 0.3, (n, 12)).ravel()).reshape(n, 12)
        c = ticks[:, -1]
        o = np.r_[1000.0, c[:-1]]
        h, l = np.maximum(o, ticks.max(1)), np.minimum(o, ticks.min(1))
        for s in range(core.MIN_ROWS, n - ahead):
            judged += 1
            hit = t26.detect(o[:s + 1], h[:s + 1], l[:s + 1], c[:s + 1])
            if hit:
                right.append(hit[0] * (c[s + ahead] - c[s]) > 0)
    return judged, len(right), float(np.mean(right))


def test_random_walk_control_shows_rare_signals_and_no_edge():
    judged, signals, hit_rate = noise_control(walks=200)
    assert 50 < signals < 0.02 * judged
    assert abs(hit_rate - 0.5) < 3 * 0.5 / signals ** 0.5               # an edge in noise would mean a leak
