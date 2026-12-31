"""Section 10: Lemma 10.3 (constant pi), Lemma 10.2 (duality), invariance of N_delta under the ambient group."""
import cmath
import math
import random

import numpy as np
from scipy.optimize import linprog

from abgroup import AbGroup


def lemma_sumnorm():
    rng = np.random.default_rng(8)
    worst = 0.0
    for _ in range(400):
        M = rng.integers(1, 6)
        ps = []
        for _ in range(M):
            n = rng.integers(2, 6)
            p = rng.normal(size=n) + 1j * rng.normal(size=n)
            if rng.random() < 0.5:
                p = p * np.exp(rng.normal(size=n) * 2)
            ps.append(p - p.mean())
        total = np.array([0j])
        for p in ps:
            total = (total[:, None] + p[None, :]).ravel()
        worst = max(worst, sum(np.abs(p).max() for p in ps) / np.abs(total).max())
    print(f"Lemma 10.3: random mean-zero functions, largest quotient {worst:.4f} (bound pi = {math.pi:.4f})")
    # nearly extremal: one large value exp(i theta_m), all others small, theta_m equidistributed
    for M, n in [(4, 10), (8, 100), (64, 10 ** 4), (1000, 10 ** 6)]:
        th = 2 * np.pi * np.arange(M) / M
        best = 0
        for phi in np.linspace(0, 2 * np.pi, 2000, endpoint=False):
            v = np.cos(th - phi)
            best = max(best, np.where(v > 0, v, -v / (n - 1)).sum())
        print(f"   M = {M}, n = {n}: quotient {M / best:.5f}")


def lemma_AF():
    """||phi||_{A(F)} by linear programming on the primal side and on the dual side (polygonal approximation)."""
    rng = np.random.default_rng(4)
    bad = 0
    worst = 0.0
    dirs = 48
    e = np.exp(2j * np.pi * np.arange(dirs) / dirs)
    for orders in [[6], [8], [4, 2], [9]]:
        g = AbGroup(orders)
        ch = np.array([[cmath.exp(1j * g.char_value(a, x)) for x in range(g.size)] for a in range(g.size)])
        for _ in range(5):
            F = sorted(rng.choice(np.arange(1, g.size), size=rng.integers(1, min(5, g.size - 1)), replace=False))
            phi = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
            # primal: f = sum_k r_k(x) e_k with r_k >= 0; minimise mean of sum r_k subject to f^ = phi on F
            cols = np.array([[(e[k] * np.conj(ch[a, x])) / g.size for x in range(g.size) for k in range(dirs)] for a in F])
            Aeq = np.vstack([cols.real, cols.imag])
            beq = np.concatenate([phi.real, phi.imag])
            pr = linprog(np.full(g.size * dirs, 1 / g.size), A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
            # dual: maximise Re sum a_gamma phi(gamma) subject to Re(conj(e_k) p(x)) <= 1
            rows = []
            for x in range(g.size):
                for k in range(dirs):
                    z = np.conj(e[k]) * ch[F, x]
                    rows.append(np.concatenate([z.real, -z.imag]))
            du = linprog(-np.concatenate([phi.real, -phi.imag]), A_ub=np.array(rows), b_ub=np.ones(len(rows)), bounds=(None, None), method="highs")
            gap = abs(pr.fun + du.fun) / pr.fun
            worst = max(worst, gap)
            bad += gap > 0.01
    print(f"Lemma 10.2: 20 cases, primal and dual value agree up to the polygon error, largest relative gap {worst:.2e}, failures {bad}")


if __name__ == "__main__":
    lemma_sumnorm()
    lemma_AF()
