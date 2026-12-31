#!/usr/bin/env python3
"""Audit 1 of Part 7, outside my part, because Step 2 rests on it: (B3), (B4), (39.3), (40.17) for random real trigonometric polynomials,
with the truncated matrix of L_u on the Hardy space; the one-gap wave as an exact test of the frequency omega_1 = 1 - 2 gamma_1;
the limit in Theorem 14 (iv) from (40.17) applied to the limits of the actions.  Double precision; experiment, not a proof."""
import numpy as np
from fractions import Fraction as Fr
rng = np.random.default_rng(5)

def actions(uh, N=400):
    """uh[k] = u-hat_k, k = 1..d; returns gamma_1.. from gamma_n = lambda_n - lambda_{n-1} - 1"""
    L = np.diag(np.arange(N, dtype=float)).astype(complex)
    for k, c in enumerate(uh, 1):
        L -= np.diag(np.full(N - k, c), -k) + np.diag(np.full(N - k, np.conj(c)), k)    # (L e_k)_n = k delta - u-hat_{n-k}
    lam = np.linalg.eigvalsh(L)[:N // 2]
    return lam, np.diff(lam) - 1, L

worst = np.zeros(4)
for _ in range(20):
    d = rng.integers(1, 5); uh = (rng.normal(size=d) + 1j * rng.normal(size=d)) * rng.uniform(0.1, 1.2) / np.arange(1, d + 1)
    lam, g, L = actions(uh); n = np.arange(1, len(g) + 1); S = np.cumsum(g[::-1])[::-1]
    full = {k: c for k, c in enumerate(uh, 1)}; full.update({-k: np.conj(c) for k, c in enumerate(uh, 1)})
    norm2 = 2 * sum(abs(uh) ** 2)
    cubic = sum(full[a] * full[b] * full[-a - b] for a in full for b in full if -a - b in full).real
    H = sum(k * abs(c) ** 2 for k, c in enumerate(uh, 1)) - cubic / 3
    e0 = np.zeros(L.shape[0], complex); e0[0] = 1; v = L @ (L @ e0); E4 = np.vdot(v, v).real; E2 = np.vdot(e0, L @ (L @ e0)).real
    worst = np.maximum(worst, [abs(np.sum(n * g) - norm2 / 2), abs(np.sum(n**2 * g) - np.sum(S**2) - H), max(-g.min(), 0) + np.max(abs(lam[:-1] - (n - 1 - S))),
                               abs(np.sum(n**3 * g) - 3 * np.sum((n - .5) * S**2) + np.sum(S**3) - (E4 - E2**2 / 2)) / (1 + E4)])
print("20 random trigonometric polynomials: errors of (B4), (B3), (39.3), (40.17):", worst)

# one-gap wave u = 2 sum q^k cos kx: the equation c u' = H u'' - (u^2)' with u(t,x) = u(x + c t); exact rational arithmetic up to the tail of the sum
q = Fr(1, 3); gam = q * q / (1 - q * q)
for k in range(1, 12):
    conv = (k - 1) * q**k + 2 * q**(k + 2) / (1 - q * q)
    assert (k * q**k - conv) / q**k == 1 - 2 * gam
print("one-gap wave: speed 1 - 2 gamma_1 = omega_1 exactly (gamma_1 = q^2/(1-q^2) =", gam, "):", abs(actions([float(q)**k for k in range(1, 40)])[1][0] - float(gam)) < 1e-12)

def E4red(P_d, P_y, m, kap):
    top = 24 * (2 * (m + 1) + 1) + 40; J = np.zeros(top)
    for j in range(m + 2):
        for t, p, use in ((48 * j + 1, P_d, j <= m), (48 * j + 13, P_y, True)):
            if not use: continue
            for a, s in ((0, 1), (1, -1), (2, -1), (4, 1), (7, 1), (9, -1), (10, -1), (11, 1)):
                J[t + a] += (12 if a in (4, 7) else 6) * 2.0**-j + 2 * s * p[j]
    g = kap * J[1:]; n = np.arange(1, top); S = np.cumsum(g[::-1])[::-1]
    return np.sum(n**3 * g) - 3 * np.sum((n - .5) * S**2) + np.sum(S**3)
m = 60; w = 2.0**-np.arange(m + 2); y = np.zeros(m + 2); y[:2] = .5
for kap in (0.1, 1.0, 3.0):
    ch = E4red(np.sqrt(6 / 11) * w, np.sqrt(6 / 11) * y, m, kap) - E4red(np.sqrt(.75) * w, 0 * y, m, kap)
    print(f"kappa = {kap}: change of E_4 in the limit {ch:.6f}, claimed {-4320/11*kap**2 - 14580/11*kap**3:.6f}")
