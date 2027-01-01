"""Causality check for `strategies/t26_ibs.py` (SPEC.md section 5): an extra trailing row for `BBB`
must leave `AAA`'s and `CCC`'s scores unchanged."""

from __future__ import annotations

import numpy as np
import pandas as pd

from strategies import t26_ibs
from strategies.f05_close_location_change_audit import location_bar
from strategies.t17_keltner_breakout_audit import frame


def check_cross_symbol_causality(n_rows: int = 12) -> dict:
    a, c = location_bar("AAA", n_rows, 99.5), location_bar("CCC", n_rows, 100.5)
    walk = 100.0 * np.exp(np.cumsum(np.random.default_rng(3).normal(0, 0.01, n_rows + 1)))
    before = t26_ibs.score(pd.concat([a, frame("BBB", walk[:n_rows]), c], ignore_index=True))
    after = t26_ibs.score(pd.concat([a, frame("BBB", walk), c], ignore_index=True))
    same = {s: bool(s in before and s in after and before[s] == after[s]) for s in ("AAA", "CCC")}
    return {"passed": all(same.values()), "symbols": same}


if __name__ == "__main__":
    result = check_cross_symbol_causality()
    print(result)
    raise SystemExit(0 if result["passed"] else 1)
