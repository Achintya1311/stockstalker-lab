import pandas as pd

from strategies import t26_ibs
from strategies.f05_close_location_change_audit import location_bar
from strategies.t26_ibs_audit import check_cross_symbol_causality


def test_hand_computed_sides():
    """L 99, H 101: C 99.5 is IBS 0.25, score +0.25; C 100.5 is 0.75, score -0.25."""
    s = t26_ibs.score(pd.concat([location_bar("A", 5, 99.5), location_bar("B", 5, 100.5)]))
    assert abs(s["A"] - 0.25) < 1e-9 and abs(s["B"] + 0.25) < 1e-9


def test_no_range_and_midpoint_abstain():
    flat = location_bar("F", 5, 100.0)
    flat[["high", "low"]] = 100.0
    assert t26_ibs.score(pd.concat([flat, location_bar("M", 5, 100.0)])).empty
    assert t26_ibs.score(flat.iloc[0:0]).empty


def test_non_fno_symbols_are_dropped():
    f = location_bar("F", 5, 99.5)
    hist = pd.concat([f, f.assign(symbol="CASH")])
    hist["has_future"] = hist["symbol"] == "F"
    assert list(t26_ibs.score(hist).index) == ["F"]


def test_causality_and_reason():
    assert check_cross_symbol_causality()["passed"]
    assert t26_ibs.rules_fired(location_bar("A", 5, 99.5), "A").endswith("25% of the day's range, bullish")
