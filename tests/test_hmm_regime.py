import numpy as np
import pandas as pd
import pytest

from strategies import g_gates, hmm_a05b, hmm_a05b_not
from strategies.hmm_regime import MIN_RETURNS, turbulent_probability
from strategies.t17_keltner_breakout_audit import frame


def _returns(last_sigma: float, seed: int = 0) -> np.ndarray:
    """Calm, turbulent, calm, then 40 days at `last_sigma`."""
    rng = np.random.default_rng(seed)
    return np.concatenate([rng.normal(0, s, n) for s, n in ((0.005, 100), (0.03, 60), (0.005, 100), (last_sigma, 40))])


@pytest.mark.parametrize("seed", range(5))
def test_recovers_the_planted_state(seed):
    assert turbulent_probability(_returns(0.03, seed)[:-1].tolist() + [0.05]) > 0.9
    assert turbulent_probability(_returns(0.005, seed)[:-1].tolist() + [0.0]) < 0.1


def test_scale_free_and_repeatable():
    r = _returns(0.03)
    assert turbulent_probability(r) == turbulent_probability(r)
    assert turbulent_probability(r) == pytest.approx(turbulent_probability(r * 100))


def test_too_short_or_constant_gives_no_verdict():
    assert turbulent_probability(np.random.default_rng(0).normal(size=MIN_RETURNS - 1)) is None
    assert turbulent_probability(np.zeros(300)) is None


def _market(last_sigma: float) -> pd.DataFrame:
    rng, market = np.random.default_rng(1), _returns(last_sigma)
    return pd.concat([frame(f"S{i}", 100 * np.exp(np.cumsum(market + rng.normal(0, 0.002, len(market))))) for i in range(6)])


@pytest.mark.parametrize("sigma,on,off", [(0.03, hmm_a05b, hmm_a05b_not), (0.005, hmm_a05b_not, hmm_a05b)])
def test_gate_and_complement_split_the_trigger(sigma, on, off):
    hist = _market(sigma)
    base = g_gates.trigger_side_scores("a05b", hist)
    assert not base.empty
    pd.testing.assert_series_equal(on.score(hist), base)
    assert off.score(hist).empty
    assert "A05B" in on.rules_fired(hist, base.index[0]) and off.rules_fired(hist, base.index[0]).endswith("abstain")


def test_short_history_abstains_in_both():
    hist = _market(0.03).groupby("symbol").head(100)
    assert hmm_a05b.score(hist).empty and hmm_a05b_not.score(hist).empty
