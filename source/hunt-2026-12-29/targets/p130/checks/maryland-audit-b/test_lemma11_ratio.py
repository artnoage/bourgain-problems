"""
Second estimator for the measure ratio of Step 2 in the second derivation of Lemma 11(2):

    R_j = |saturation of U_N along v_j inside H|' / |U_N|',   H = {0.48 a_j <= v_j/B_jj <= 1.03 a_j}.

test_lemma11.py, part C, uses R_j = E[|H|/|fibre|] for u uniform in U_N.  That variable is unbounded (short fibres), so
its empirical standard error is not reliable.  Here points are uniform in the enlarged product set

    S = prod_{x != j} {1/2 - 0.67 eps_x <= |q_x|^2/a_x <= 1 + 0.67 eps_x} x {|q_j|^2 <= 1.78 a_j},

which contains E_N^{-1}(saturation) by Step 2, and both sets are counted (bounded indicator variables).
Also counted: points of the saturation found on lines through S; the bound of Step 2 is R_j <= 3.66.
The matrices are produced by the same function as in test_lemma11.py; 'worst' takes ||E-1||_rho = e_* = 1/100.
"""
import numpy as np

rng = np.random.default_rng(777)


def make_X(n, gam, M, es, mode):
    x = np.arange(n) - n // 2
    D = np.abs(x[:, None] - x[None, :]).astype(float)
    R = np.exp(gam * D / 2) * (1 + D) ** (M / 2)
    X = (np.exp(-gam * D) if mode == "exp" else 1 / R) * np.exp(2j * np.pi * rng.random((n, n)))
    nr = max((R * abs(X)).sum(0).max(), (R * abs(X)).sum(1).max())
    return x, D, X * es / nr


def fibre_len(q, b, r0, aj, av):
    lo, hi = np.sqrt(0.48 * aj) / r0 - 1, np.sqrt(1.03 * aj) / r0 - 1
    A2, B1, C0 = abs(b) ** 2, (np.conj(q) * b).real, abs(q) ** 2
    pts = [lo, hi]
    for lev in (0.5, 1.0):
        disc = B1 ** 2 - A2 * (C0 - lev * av)
        good = (disc > 0) & (A2 > 0)
        sq = np.sqrt(disc[good])
        pts += list((-B1[good] + sq) / A2[good]) + list((-B1[good] - sq) / A2[good])
    pts = np.array(sorted(p for p in pts if lo <= p <= hi))
    mid = 0.5 * (pts[1:] + pts[:-1])
    val = abs(q[None, :] + mid[:, None] * b[None, :]) ** 2
    ins = ((val >= 0.5 * av) & (val <= av)).all(1)
    return ((1 + pts[1:]) ** 2 - (1 + pts[:-1]) ** 2)[ins].sum() * r0 ** 2


NS = 20000
for n in (3, 5, 9, 17, 33, 65):
    res = []
    for mode in ("exp", "heavy"):
        M, gam, es = 5.0, 0.5, 0.01
        x, D, X = make_X(n, gam, M, es, mode)
        E = np.eye(n) + X
        Ei = np.linalg.inv(E)
        a = np.maximum(1, abs(x)).astype(float) ** (-M)
        for jj in sorted({n // 2, n // 2 + 1, n - 1}):
            eps = (1 + D[:, jj]) ** (M / 2) * abs((Ei - np.eye(n))[:, jj])
            lo, hi = 0.5 - 0.67 * eps, 1 + 0.67 * eps
            lo[jj], hi[jj] = 0.0, 1.78
            q = np.sqrt(a * (lo + (hi - lo) * rng.random((NS, n)))) * np.exp(2j * np.pi * rng.random((NS, n)))
            u = q @ E.T
            inU = ((abs(q) ** 2 >= 0.5 * a) & (abs(q) ** 2 <= a)).all(1)
            hull = (abs(u[:, jj]) ** 2 >= 0.48 * a[jj]) & (abs(u[:, jj]) ** 2 <= 1.03 * a[jj])
            sat = np.array([bool(h) and fibre_len(q[i], u[i, jj] * Ei[:, jj], abs(u[i, jj]), a[jj], a) > 0
                            for i, h in enumerate(hull)])
            assert (sat | ~inU).all()                       # U_N is contained in its saturation
            r = sat.sum() / inU.sum()
            err = r * np.sqrt(abs(1 / inU.sum() - 1 / sat.sum()) + 1e-12)      # sat contains U_N
            res.append((r, err, mode, jj))
    b = max(res)
    print("sites %3d : R_j between %.4f and %.4f; largest %.4f +- %.4f (%s, j index %d); bound 3.66"
          % (n, min(res)[0], b[0], b[0], b[1], b[2], b[3]), flush=True)
