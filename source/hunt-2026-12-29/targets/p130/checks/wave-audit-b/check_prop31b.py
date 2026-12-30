"""The bound of Section 3.2 at all times, with eps <= 1/8, in both norms (i=0: modulus; i=1: modulus + sum_j |d/dtv_j|),
for lambda_j = j + tv_j (derivatives by central differences of the whole flow).
Prints n(sup_t w P)/eps (claimed <= 2) and max_t U(t)/eps with U(t) = max_k n_k(w(t)P(t)) (second derivation: <= 1)."""
import numpy as np, math
from check_prop31_core import Sys

for N, DEG in [(2, 10), (3, 8)]:
    for target in [0.12, 0.9]:
        base = np.arange(1, N + 1) + np.array([0.05, -0.03, 0.02])[:N] / np.arange(1, N + 1)
        rho = 3.0
        ts = np.linspace(0, 1, 101)

        def flowP(lam, mu):
            S = Sys(N, DEG, lam, mu)
            S.flow()
            return S, S.sol.sol(ts)

        S, Y = flowP(base, 1.0)
        h = 1e-5

        def norms(mu):
            S, Y = flowP(base, mu)
            D = np.zeros(Y.shape)
            for j in range(N):
                e = np.zeros(N); e[j] = h
                _, Yp = flowP(base + e, mu)
                _, Ym = flowP(base - e, mu)
                D += np.abs(Yp - Ym) / (2 * h)
            return S, np.abs(Y), np.abs(Y) + D

        S, n0, n1 = norms(1.0)
        eps1 = max(S.nk(n0[:, 0], 0, rho).max(), S.nk(n1[:, 0], 1, rho).max())
        mu = target / eps1
        S, n0, n1 = norms(mu)
        eps = max(S.nk(n0[:, 0], 0, rho).max(), S.nk(n1[:, 0], 1, rho).max())
        for i, nn in [(0, n0), (1, n1)]:
            w = np.array([(math.exp(-6 * t) * rho) ** (S.deg - 2.0) * np.exp(t * np.abs(S.p) / 4) for t in ts]).T
            tilde = (w * nn).max(1)
            full = S.nk(tilde, i, 1.0).max()
            U = [S.nk(w[:, a] * nn[:, a], i, 1.0).max() for a in range(len(ts))]
            hi = S.nk(tilde * (S.deg > 4), i, 1.0).max()
            print(f"N={N} DEG={DEG} eps={eps:.3f} norm i={i}: n(sup_t)/eps = {full/eps:.4f}  (degrees > 4 alone: {hi/eps:.2e});  max_t U(t)/eps = {max(U)/eps:.4f}, U nonincreasing: {all(np.diff(U) <= 1e-12)}")
