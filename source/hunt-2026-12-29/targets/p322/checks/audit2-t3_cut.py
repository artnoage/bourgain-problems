"""(1.4), (1.7), the eigenvalue criteria at a cut, the deterministic part of Lemma 10.1, and the exact identity for
E[D|F_c], D = X_n(I)-X_{[1,c]}(I)-X_{[c+1,n]}(I), used in the independent derivation."""
import numpy as np
from common import *

rng = np.random.default_rng(7)


def eigs(V):
    n = V.shape[1]
    H = np.zeros((V.shape[0], n, n))
    i = np.arange(n)
    H[:, i, i] = V
    H[:, i[:-1], i[1:]] = 1
    H[:, i[1:], i[:-1]] = 1
    return np.linalg.eigvalsh(H)


def cnt(ev, a, b):
    return ((ev > a) & (ev <= b)).sum(1)


def dist(x):
    return np.abs(x - PI * np.round(x / PI))


tot = ok = bad14 = bad17 = badlem = 0
for trial in range(400):
    lam = rng.uniform(0.05, 1.9)
    n = int(rng.integers(6, 60))
    c = int(rng.integers(1, n))
    V = lam * (2.0 * rng.integers(0, 2, (400, n)) - 1)
    a = rng.uniform(-2.2, 2.2)
    b = a + 10 ** rng.uniform(-4, 0.3)
    ev, e1, e2 = eigs(V), eigs(V[:, :c]), eigs(V[:, c:])
    X, X1, X2 = cnt(ev, a, b), cnt(e1, a, b), cnt(e2, a, b)
    ta, tb = theta(V[:, :c], a), theta(V[:, :c], b)
    pa, pb = phi(V[:, c:], a), phi(V[:, c:], b)      # phi_c
    G = np.floor((pb - tb) / PI) - np.floor((pa - ta) / PI)
    bad14 += int((G != X).sum())
    # (1.7)
    tr = theta(V[:, c:][:, ::-1], a)
    bad17 += int((np.abs(pa - (PI / 2 - tr)) > 1e-6).sum())
    for eps in (0.099, 0.05, 0.02):
        g = (dist(ta - tb) <= 2 * eps) & (dist(pb - pa) <= 2 * eps) & (dist(ta - PI / 2) > 5 * eps) \
            & (dist(pa) > 5 * eps) & (dist(pa - ta) > 5 * eps)
        tot += g.size
        ok += int(g.sum())
        badlem += int((X[g] != X1[g] + X2[g]).sum())
print(f"(1.4) violations {bad14}, (1.7) violations {bad17}; Lemma 10.1: {ok} configurations with (g1)-(g5) of {tot}, violations {badlem}")

# exact identity for E[D|F_c]
for lam, a, b, n, c in [(0.8, 0.3, 0.55, 14, 6), (1.3, -0.4, 0.1, 14, 7), (0.4, 0.9, 1.3, 14, 8)]:
    La, Lb = Law(lam, a, M=2 ** 18), Law(lam, b, M=2 ** 18)
    V = all_potentials(lam, n)           # bit j of k = site j+1
    ev, e1, e2 = eigs(V), eigs(V[:, :c]), eigs(V[:, c:])
    D = cnt(ev, a, b) - cnt(e1, a, b) - cnt(e2, a, b)
    k = np.arange(2 ** n) & (2 ** c - 1)
    lhs = np.bincount(k, weights=D, minlength=2 ** c) / 2 ** (n - c)
    Vc = all_potentials(lam, c)
    Vr = all_potentials(lam, n - c)
    t1 = Lb.rho(theta(Vc, b)) - La.rho(theta(Vc, a))
    full = Lb.rho(theta(V, b)) - La.rho(theta(V, a))
    t2 = np.bincount(k, weights=full, minlength=2 ** c) / 2 ** (n - c)
    t3 = (Lb.rho(theta(Vr, b)) - La.rho(theta(Vr, a))).mean()
    rhs = t1 - t2 + t3
    print(f"lambda={lam} I=({a},{b}] n={n} c={c}: max|E[D|F_c]-formula| = {np.abs(lhs-rhs).max():.2e};  max|D|={np.abs(D).max()},"
          f" E|D|={np.abs(D).mean():.4f}, E D={D.mean():+.4f}, E|E[D|F_c]|={np.abs(lhs).mean():.4f}, 8P(X>=2)={8*(cnt(ev,a,b)>=2).mean():.4f}")
