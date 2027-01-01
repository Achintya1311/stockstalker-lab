"""Causality check for `strategies/t26_double_bottom_top.py` (SPEC.md section 5), on the synthetic panel of
`strategies/g_gates_audit.py`, at every one of its last `n_dates` dates:

1. Wild rows on and after the pick date change no score.
2. Rescaling every price of one symbol changes no other symbol's score.
"""

from __future__ import annotations

from engine.replay import truncate
from strategies import t26_double_bottom_top as t26
from strategies.g_gates_audit import _poison_from, synthetic_panel


def run_all(n_dates: int = 80) -> dict:
    panel = synthetic_panel()
    other = panel.copy()
    cols = ["open", "high", "low", "close", "prevclose"]
    other.loc[other["symbol"] == "S01", cols] *= 3.7
    failures, picks = [], 0
    for d in sorted(panel["date"].unique())[-n_dates:]:
        base = t26.score(truncate(panel, d))
        picks += len(base)
        if not base.equals(t26.score(truncate(_poison_from(panel, d), d))):
            failures.append(f"future rows visible on {d}")
        if not base.drop("S01", errors="ignore").equals(t26.score(truncate(other, d)).drop("S01", errors="ignore")):
            failures.append(f"cross-symbol leak on {d}")
    return {"passed": not failures and picks > 0, "failures": failures, "picks": picks}


if __name__ == "__main__":
    result = run_all()
    print(result)
    raise SystemExit(0 if result["passed"] else 1)
