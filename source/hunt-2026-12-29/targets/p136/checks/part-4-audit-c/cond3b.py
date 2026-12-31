"""Numerical illustration of condition 3 in Section 21.4 (evidence, not proof).

J_n = B^{-|n|} X_n, X_n i.i.d. exponential, K = 6.  For each p: distribution of
    rho_p = min { |k'.J| : k' != 0 integer, supp k' in [-p,p], |k'|_1 <= K } / (2 K w_p^2),   w_p^2 = B^{-p}.
Section 21.4 claims: P(rho_p > delta_1) >= 1/2 for some delta_1 > 0 and ALL p.
Also: comparison of the empirical P(rho_p <= d) with the bound (21.3) summed over m.
"""
import numpy as np, math, itertools, sys


def vectors(dim, K):
    """all integer vectors of length dim with l1 norm <= K, as rows (int8)"""
    rows = [np.zeros((1, 0), dtype=np.int8)]
    norms = [np.zeros(1, dtype=np.int8)]
    cur, nor = rows[0], norms[0]
    for _ in range(dim):
        parts, pn = [], []
        for c in range(-K, K + 1):
            mask = nor + abs(c) <= K
            a = cur[mask]
            parts.append(np.hstack([a, np.full((a.shape[0], 1), c, dtype=np.int8)]))
            pn.append(nor[mask] + abs(c))
        cur, nor = np.vstack(parts), np.concatenate(pn).astype(np.int8)
    return cur, nor


rng = np.random.default_rng(1)
K = 6
for B in (math.e, 10.0, 30.0):
    print("B =", round(B, 4))
    S = 300
    for p in range(1, 9):
        V, nor = vectors(2*p + 1, K)
        # keep one of k', -k'
        first = np.zeros(V.shape[0], dtype=np.int8)
        for j in range(V.shape[1]):
            first = np.where(first == 0, V[:, j], first)
        V = V[first > 0].astype(np.float64)
        w2 = np.array([B**(-abs(n)) for n in range(-p, p + 1)])
        X = rng.exponential(size=(S, 2*p + 1))
        J = (X*w2).T
        mins = np.full(S, np.inf)
        step = 400000
        for s in range(0, V.shape[0], step):
            mins = np.minimum(mins, np.abs(V[s:s + step] @ J).min(axis=0))
        rho = mins/(2*K*B**(-p))
        q = np.quantile(rho, [0.1, 0.25, 0.5, 0.75])
        print(f"   p={p}: vectors {V.shape[0]:8d}  quantiles 10/25/50/75% of rho_p: " + " ".join(f"{v:.2e}" for v in q))
