"""Two-state Gaussian hidden Markov model of the equal-weight universe return (`cards/HMM_A05B.yml`).

Textbook Baum-Welch (Rabiner 1989) with scaled forward-backward passes, written from the
equations; no code copied. Fitted afresh on each pick date from `g_gates.universe_returns` over the
visible tail (`g_gates.TAIL_DATES`, about 299 returns), so every parameter is re-learned from past
data only (SPEC.md section 4). On the last date the smoothed state probability equals the filtered
one, so the reading uses nothing later than the last visible close.

Turbulent = the state with the larger variance. The start is fixed (calm half / volatile half of the
sample by absolute deviation), so a refit on the same data always gives the same answer.
"""

from __future__ import annotations

import numpy as np

MIN_RETURNS = 250
MAX_ITER, TOL = 100, 1e-6


def turbulent_probability(returns) -> float | None:
    """P(turbulent state) on the last date, or None with under `MIN_RETURNS` returns or no variation."""
    x = np.asarray(returns, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < MIN_RETURNS or x.std() == 0:
        return None
    x = (x - x.mean()) / x.std()
    n = len(x)
    calm = np.abs(x) <= np.median(np.abs(x))
    mu = np.zeros(2)
    var = np.array([x[calm].var(), x[~calm].var()]) + 1e-3
    trans = np.array([[0.95, 0.05], [0.05, 0.95]])
    start = np.array([0.5, 0.5])
    previous = -np.inf
    for _ in range(MAX_ITER):
        log_b = -0.5 * (np.log(2 * np.pi * var) + (x[:, None] - mu) ** 2 / var)
        peak = log_b.max(axis=1, keepdims=True)
        b = np.exp(log_b - peak)
        alpha, beta, c = np.empty((n, 2)), np.ones((n, 2)), np.empty(n)
        a = start * b[0]
        for t in range(n):
            if t:
                a = (alpha[t - 1] @ trans) * b[t]
            c[t] = a.sum()
            alpha[t] = a / c[t]
        for t in range(n - 2, -1, -1):
            beta[t] = trans @ (b[t + 1] * beta[t + 1]) / c[t + 1]
        loglik = float(np.log(c).sum() + peak.sum())
        if loglik - previous < TOL * n:
            break
        previous = loglik
        gamma = alpha * beta
        xi = trans * (alpha[:-1].T @ (b[1:] * beta[1:] / c[1:, None]))
        weight = gamma.sum(axis=0)
        start = gamma[0] / gamma[0].sum()
        trans = xi / xi.sum(axis=1, keepdims=True)
        mu = gamma.T @ x / weight
        var = (gamma * (x[:, None] - mu) ** 2).sum(axis=0) / weight + 1e-3  # floor: no state may collapse on one day
    return float(alpha[-1, int(np.argmax(var))])
