"""Exact formulas (1.6), (2.1), (2.3), (6.1) by enumeration of all potentials and a grid solution of (1.8)."""
import numpy as np
from common import *

rng = np.random.default_rng(1)


def eig_counts(V, E):
    n = V.shape[1]
    H = np.zeros((V.shape[0], n, n))
    i = np.arange(n)
    H[:, i, i] = V
    H[:, i[:-1], i[1:]] = 1
    H[:, i[1:], i[:-1]] = 1
    ev = np.linalg.eigvalsh(H)
    return ev


for lam, n in [(1.3, 11), (0.4, 11), (0.25, 11)]:
    V = all_potentials(lam, n)
    ev = eig_counts(V, 0)
    print(f"--- lambda={lam}, n={n}")
    for E in [-1.7, -0.6, 0.137, 0.9, 1.55]:
        L = Law(lam, E, M=2 ** 19)
        NE, spread = L.N()
        # (1.6)
        c = count_le(V, E)
        c0 = (ev <= E).sum(1)
        bad = int((c != c0).sum())
        # (6.1)
        lhs = c0.mean()
        rhs = n * NE - L.rho(theta(V, E)).mean()
        print(f"E={E:6.3f}  N(E)={NE:.8f} osc of drift (2.1)={spread:.1e}  (1.6) mismatches={bad}  "
              f"(6.1): E X_n={lhs:.8f}, nN-E rho={rhs:.8f}, diff={lhs-rhs:+.1e}")
    # (2.3): N(b)-N(a) = P(a <= v + tan X_a + tan X_b <= b)
    for a, b in [(-0.6, -0.5), (0.137, 0.2), (0.9, 1.4)]:
        La, Lb = Law(lam, a, M=2 ** 19), Law(lam, b, M=2 ** 19)
        dN = Lb.N()[0] - La.N()[0]
        m = 8_000_000
        ta = La.tan_quantile_sample(rng.random(m))
        tb = Lb.tan_quantile_sample(rng.random(m))
        v = lam * (2 * rng.integers(0, 2, m) - 1)
        s = v + ta + tb
        p = np.mean((s >= a) & (s <= b))
        se = np.sqrt(p * (1 - p) / m)
        # deterministic quadrature of (2.2): E[h_a(F_{v,a}(X_b)) - h_a(F_{v,b}(X_b))]
        q = (np.arange(400000) + .5) / 400000
        Xb = PI / 2 - np.interp(q, Lb.h, Lb.x)
        p2 = np.mean([La.H(F(vv, a, Xb)) - La.H(F(vv, b, Xb)) for vv in (lam, -lam)])
        # wrong orientation, as a control: replace v by nothing/other sign of tan
        sw = v - ta - tb
        pw = np.mean((sw >= a) & (sw <= b))
        print(f"(2.2)/(2.3) a={a}, b={b}: dN={dN:.6f}, (2.2)={p2:.6f}, (2.3) MC={p:.6f}+-{se:.6f}   [control with wrong sign: {pw:.6f}]")
