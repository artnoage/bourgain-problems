"""Lemma 3, construction of e,e' for large V: solve (6) with minimal sup norm (LP), truncate at J*, check z_j - eps_j."""
import numpy as np
from scipy.optimize import linprog
import common as cm

rng = np.random.default_rng(1)
A = 900


def minimal_sup(Bfull, r):
    """min s s.t. Bfull x = r, |x_i|<=s"""
    m, n = Bfull.shape
    c = np.zeros(n + 1); c[-1] = 1
    Aeq = np.hstack([Bfull, np.zeros((m, 1))])
    Aub = np.vstack([np.hstack([np.eye(n), -np.ones((n, 1))]), np.hstack([-np.eye(n), -np.ones((n, 1))])])
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(2 * n), A_eq=Aeq, b_eq=r, bounds=[(None, None)] * n + [(0, None)], method='highs')
    assert res.status == 0, res.message
    return res.x[:-1], res.x[-1]


def test(name, V, breaks=(), N=300, Jstar=60, only_even=False, ntry=4):
    c = cm.cos_integrals_numeric(V, 2 * A, breaks=breaks)
    lam, U = cm.eig(c, A)
    Bk = cm.Bmat(U, N, 2 * N + 1)
    B, Bp = cm.split(Bk, N)
    E = B - np.eye(N)
    if only_even:
        Bp = 0 * Bp
    worst = 0; worstC = 0
    for t in range(ntry):
        eps = rng.integers(-1, 2, size=N).astype(float)
        eps2 = eps.copy(); eps2[:Jstar] = 0
        r = np.zeros(N); r[:Jstar] = (eps - E @ eps2)[:Jstar]
        if only_even:
            x = np.linalg.solve(B, r); s = np.abs(x).max(); eh, ehp = x, np.zeros(N)
        else:
            x, s = minimal_sup(np.hstack([B, Bp]), r); eh, ehp = x[:N], x[N:]
        e = eps2.copy(); e[:Jstar] = eh[:Jstar]
        ep = np.zeros(N); ep[:Jstar] = ehp[:Jstar]
        z = B @ e + Bp @ ep
        worst = max(worst, np.abs(z - eps).max()); worstC = max(worstC, s, np.abs(e).max())
    print('%-42s N=%d J*=%d only_even=%s: sup|e|,|e''| = %.3g,  max_j |z_j-eps_j| = %.4f' % (name, N, Jstar, only_even, worstC, worst))


V1 = lambda x: 8 * np.cos(x) - 6 * np.cos(3 * x) + 5 * np.sin(2 * x)
test('V=8cos x-6cos3x+5 sin2x', V1, Jstar=60)
test('V=8cos x-6cos3x+5 sin2x', V1, Jstar=120)
test('V=8cos x-6cos3x+5 sin2x', V1, Jstar=120, only_even=True)
V2 = lambda x: 10 * np.sign(x - 1.0)
test('V=10 sign(x-1)', V2, breaks=(1.0,), Jstar=60)
test('V=10 sign(x-1)', V2, breaks=(1.0,), Jstar=120)
test('V=10 sign(x-1)', V2, breaks=(1.0,), Jstar=120, only_even=True)
V3 = lambda x: 3 * np.pi ** 2 / 8 * np.cos(x)
test('V=3pi^2/8 cos x (Remark 2)', V3, Jstar=60)
test('V=3pi^2/8 cos x (Remark 2)', V3, Jstar=60, only_even=True)
V4 = lambda x: 60 * np.cos(4 * x) + 0.01 * x
test('double well 60cos4x+0.01x', V4, Jstar=60)
test('double well 60cos4x+0.01x', V4, Jstar=120)
