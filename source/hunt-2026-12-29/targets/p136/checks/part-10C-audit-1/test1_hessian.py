"""Test 1 (special point (h)): formula (60.5) for two and three open gaps.

The 2N branch points are found by Newton's method (Jacobian by differences, nothing of Lemma 60.1 is used) from
   w(G_k) = pi n_k   and   I_k = given,
H_S = -8 c_3 is read from the expansion of w, and H_S is differentiated twice by central differences in the actions.
"""
import sys
import time
import mpmath as mp
from fg import Curve

mp.mp.dps = 45


def F(beta, ns, I0, M, ML):
    c = Curve(beta, M, ML)
    w, E = c.values()
    I = c.actions()
    return [w[k] - mp.pi * ns[k] for k in range(len(ns))] + [I[k] - I0[k] for k in range(len(ns))], c, E


def solve(ns, I0, start=None, M=80, ML=40, tol=mp.mpf(10) ** (-38), J=None):
    n = 2 * len(ns)
    if start is None:
        beta = []
        for k, nn in enumerate(ns):
            beta += [mp.pi * nn - mp.sqrt(I0[k]), mp.pi * nn + mp.sqrt(I0[k])]
    else:
        beta = list(start)
    for it in range(60):
        f, c, E = F(beta, ns, I0, M, ML)
        err = max(abs(x) for x in f)
        if err < tol:
            return beta, c, E, J
        if J is None or err > mp.mpf(10) ** (-6):
            J = mp.matrix(n, n)
            d = mp.mpf(10) ** (-20)
            for j in range(n):
                b2 = list(beta)
                b2[j] += d
                f2, _, _ = F(b2, ns, I0, M, ML)
                for i in range(n):
                    J[i, j] = (f2[i] - f[i]) / d
        dx = mp.lu_solve(J, mp.matrix(f))
        lam = mp.mpf(1)
        while True:
            nb = [beta[i] - lam * dx[i] for i in range(n)]
            if all(nb[i] < nb[i + 1] for i in range(n - 1)):
                break
            lam /= 2
        beta = nb
    raise RuntimeError('no convergence')


def test(ns, I0, hs, M=80, ML=40, cont=0):
    t = time.time()
    I0 = [mp.mpf(x) for x in I0]
    if cont:
        b0 = None
        for f in range(1, cont + 1):       # continuation in the actions
            b0, c0, E0, J = solve(ns, [x * mp.mpf(f) / cont for x in I0], start=b0, M=M, ML=ML,
                                  tol=mp.mpf(10) ** (-38 if f == cont else -6))
    else:
        b0, c0, E0, J = solve(ns, I0, M=M, ML=ML)
    print('gaps n =', ns, ' actions =', [mp.nstr(x, 6) for x in I0])
    print('  branch points', [mp.nstr(x, 12) for x in b0])
    a1, c1, c2, c3 = c0.c123()
    H0 = -8 * c3
    print('  coefficient of 1/lam in w\' (must be 0):', mp.nstr(a1, 3))
    print('  sum I + 2 c1 =', mp.nstr(mp.fsum(I0) + 2 * c1, 3),
          '   4 sum J_3 + 8 c3 =', mp.nstr(4 * mp.fsum(c0.third()) + 8 * c3, 3))
    print('  H_S =', mp.nstr(H0, 20), '  sum (2 pi n)^2 I + 2 (sum I)^2 - sum I^2 =',
          mp.nstr(mp.fsum((2 * mp.pi * n) ** 2 * x for n, x in zip(ns, I0)) + 2 * mp.fsum(I0) ** 2 - mp.fsum(x * x for x in I0), 12))
    print('  mu', [mp.nstr(x, 10) for x in c0.mus()], ' rho', [mp.nstr(x, 6) for x in c0.rho()])
    s = mp.mpf(10) ** (-7)
    for h in hs:
        h = [mp.mpf(x) for x in h]
        vals = {}
        for m in (-2, -1, 1, 2):
            _, c, _, _ = solve(ns, [I0[k] + m * s * h[k] for k in range(len(ns))], start=b0, J=J, M=M, ML=ML)
            vals[m] = -8 * c.c123()[3]
        d1 = (8 * (vals[1] - vals[-1]) - (vals[2] - vals[-2])) / (12 * s)
        d2 = (-vals[2] - vals[-2] + 16 * (vals[1] + vals[-1]) - 30 * H0) / (12 * s * s)
        g = 4 * mp.fsum(E0[k] * h[k] for k in range(len(ns)))
        q = c0.hess(h)
        ph = c0.ph(h)
        lead = mp.fsum(ph[j] for j in range(len(ns)))
        print('  h =', [mp.nstr(x, 4) for x in h])
        print('     leading coefficient of p + (sum h)/2 =', mp.nstr(lead + mp.fsum(h) / 2, 3))
        print('     dH/ds by differences ', mp.nstr(d1, 22), '   4 sum e_k h_k =', mp.nstr(g, 22), '  diff', mp.nstr(d1 - g, 3))
        print('     d2H/ds2 by differences', mp.nstr(d2, 18), '  right side of (60.5) =', mp.nstr(q, 18), '  diff', mp.nstr(d2 - q, 3))
    print('  time %.1f s' % (time.time() - t), flush=True)


if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'a':
        test([0, 1], ['0.8', '1.3'], [[1, 0], [0, 1], [1, -1], ['0.7', '-1.9']], M=90, ML=40)
    if which == 'b':
        test([-1, 0, 2], ['0.6', '1.1', '0.9'], [[1, 0, 0], [0, 1, 0], [0, 0, 1], ['0.4', '-1.3', '0.8'], [1, 1, -2]], M=90, ML=40)
    if which == 'c':
        # strongly nonlinear: large actions, narrow bands; one very small gap
        test([0, 1, 2], ['4.0', '7.5', '0.002'], [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, -1, '0.3'], ['-0.2', '0.5', -1]], M=170, ML=60, cont=8)
