"""Test D: (44.15) with the second method (w-plane), comparison with the first method (z-plane), and
the bound which the second derivation gives:  |S.dV3| <= C kappa^2 rho_j/(j+1)."""
import numpy as np, time
import chain, comb
from testC_4415 import setup, make_I, rho

rng = np.random.default_rng(11)
print("A. comparison of the two methods, p=2 chain")
for m in (1, 3, 8):
    n, blk, D, Y, tau, M = setup(m)
    for kappa in (0.01, 0.1):
        for kind in ("max", "random", "corr+"):
            I = make_I(kind, blk, D, Y, tau, M, kappa, rng)
            a = chain.solve(n, I, Q=6)['dV3']; b = comb.solve(n, I, Q=6)['dV3']
            Sa = np.array([2 * np.dot(tau, a[S[j]]) for S in (D, Y) for j in S]); Sb = np.array([2 * np.dot(tau, b[S[j]]) for S in (D, Y) for j in S])
            print("  m=%d kappa=%.2g %-6s max|a-b|/max|a| = %.1e   max over S of |S.a-S.b|/max|S.a| = %.1e" % (m, kappa, kind, np.max(np.abs(a - b)) / np.max(np.abs(a)), np.max(np.abs(Sa - Sb)) / np.max(np.abs(Sa))))
print("B. sup over all S of |S.dV3|(j+1)/(kappa^2 rho_j) and |S.dV3|/(kappa^1.5 rho_j) with the second method (Q=4)")
for (r, nu, ms) in ((5, 0, (1, 4, 16, 38)), (7, 1, (1, 3))):
    for m in ms:
        n, blk, D, Y, tau, M = setup(m, r=r, nu=nu)
        for kappa in (0.001, 0.03):
            for kind in ("max", "random", "corr+", "blockD"):
                t0 = time.time()
                I = make_I(kind, blk, D, Y, tau, M, kappa, rng)
                s = comb.solve(n, I, Q=4)
                val = []; val2 = []
                for S in (D, Y):
                    for j in S:
                        x = abs(2 * np.dot(tau, s['dV3'][S[j]]))
                        val.append(x * (j + 1) / (kappa ** 2 * rho(j, M))); val2.append(x / (kappa ** 1.5 * rho(j, M)))
                # single modes: sup |dV3_n| n/(kappa^2) (no cancellation needed for the size O(kappa^2))
                print("  r=%d nu=%d m=%2d |E|=%5d kappa=%.3g %-6s: (j+1)/(kappa^2 rho_j): %.3e   /(kappa^1.5 rho_j): %.3e   j>=1 only: %.3e  [%.1fs]" % (
                    r, nu, m, len(n), kappa, kind, max(val), max(val2), max(v for i, v in enumerate(val) if i not in (0, m + 1)), time.time() - t0), flush=True)
