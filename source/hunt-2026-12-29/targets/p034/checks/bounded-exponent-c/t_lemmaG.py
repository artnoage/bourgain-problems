"""Second derivation I, step A: the grid measure  sigma = prod_j (1 + Re(z_j psi(S_j)))  on T^k x T^k.
Monte Carlo for the integral of P and for the coefficients at z^a y^v with |supp a| = 1, 2, 3."""
import math
import numpy as np
rng = np.random.default_rng(7)
def psi(u): return u / np.maximum(1.0, np.abs(u))
T = 400000
print("k | int P dsigma / k^{3/2}  (>= 1/4) | |J|=1: max coeff, bound k^{-1/2} | |J|=2: max v=0, max v=single/double | |J|=3 v=0 | MC error ~", 1 / math.sqrt(T))
for k in (4, 8, 16, 32, 64):
    th = np.exp(2j * np.pi * np.outer(np.arange(k), np.arange(k)) / k)
    y = np.exp(2j * np.pi * rng.random((T, k)))
    S = y @ th.T / math.sqrt(k)
    assert np.allclose((np.abs(S) ** 2).sum(axis=1), k)
    Q = psi(S)
    val = 0.5 * math.sqrt(k) * (np.conj(Q) * S).real.sum(axis=1).mean()
    # J = {j}: coefficients 1/2 E[psi(S_j) conj(y_l)]
    c1 = 0.5 * np.abs(Q.T @ np.conj(y) / T).max()
    c2 = 0.0; c2v = 0.0
    prs = [(0, 1), (0, k // 2), (1, 3), (1, k - 1), (2, k - 2 if k > 4 else 3)]
    for i, j in prs:
        for B in (Q[:, j], np.conj(Q[:, j])):
            f = 0.25 * Q[:, i] * B
            c2 = max(c2, abs(f.mean()))
            c2v = max(c2v, np.abs(f @ np.conj(y) / T).max(), np.abs((f[:, None] * np.conj(y)).T @ np.conj(y) / T).max(), np.abs((f[:, None] * np.conj(y)).T @ y / T * (1 - np.eye(k))).max())
    c3 = 0.0
    for tr in [(0, 1, 2), (0, 1, 3), (1, 2, k - 1)]:
        for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
            f = 0.125 * Q[:, tr[0]] * (np.conj(Q[:, tr[1]]) if s[0] else Q[:, tr[1]]) * (np.conj(Q[:, tr[2]]) if s[1] else Q[:, tr[2]])
            c3 = max(c3, abs(f.mean()))
    print(k, "| %.4f | %.4f %.4f | %.4f %.4f | %.4f" % (val / k ** 1.5, c1, k ** -0.5, c2, c2v, c3))
