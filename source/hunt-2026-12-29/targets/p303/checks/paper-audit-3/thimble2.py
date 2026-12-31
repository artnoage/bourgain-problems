"""Exact combinatorial computation of G_0 by thimbles.  See thimble.py for the word -> vanishing cycles.
base point b near 0 at the angle of N_1.  Order at b (counterclockwise): n thimbles to infinity, letters 1..r, n thimbles to 0.
Classes are vectors in Z^24 (relative classes); x.y is the intersection form of ker(boundary) = H_2(X - F)/[F]."""
import itertools
import sys
import numpy as np
import sympy as sp
from fractions import Fraction as Fr
from thimble import run, ip, Tmat, sig


def build(q, s):
    letters, r, n, kap, cs, closes = run(*q, s)
    assert closes
    d0 = np.array([1, 0], dtype=object)
    cyc = [d0] * n + kap + [d0] * n        # infinity's, letters, zeros
    m = len(cyc)
    unit = lambda k: np.array([1 if a == k else 0 for a in range(m)], dtype=object)
    L = lambda k: n + k - 1                # index of letter k (1-based)
    Z = lambda k: n + r + k                # 0-thimbles, k = 0..n-1
    bd = lambda x: sum((x[a] * cyc[a] for a in range(m)), np.array([0, 0], dtype=object))

    def neg_loop(x, idx):
        """prepend the negative elementary loop around critical value idx to the path of the thimble x"""
        k = bd(x)
        return x + s * ip(cyc[idx], k) * unit(idx)

    def to_bd(x, v):
        k = bd(x)
        if (k == v).all():
            return x
        assert (k == -v).all(), (k, v)
        return -x
    return letters, r, n, kap, cs, cyc, m, unit, L, Z, bd, neg_loop, to_bd


def gram(q, s, eps):
    letters, r, n, kap, cs, cyc, m, unit, L, Z, bd, neg_loop, to_bd = build(q, s)
    i, j, i2, j2 = q
    d0 = np.array([1, 0], dtype=object)
    B = np.zeros((m, m), dtype=object)
    for a in range(m):
        B[a, a] = -2
        for b in range(a + 1, m):
            B[a, b] = B[b, a] = eps * ip(cyc[a], cyc[b])
    dot = lambda x, y: Fr(int(x @ B @ y), 2)
    # kernel lattice of the boundary map
    M = sp.Matrix([[int(c[0]) for c in cyc], [int(c[1]) for c in cyc]])
    # integral kernel basis via Smith/Hermite: use sympy nullspace of a saturated lattice
    from sympy.matrices.normalforms import smith_normal_form
    # build integral kernel by unimodular column operations
    U = np.eye(m, dtype=object); A = np.array(M.tolist(), dtype=object)
    row = 0; col = 0
    for row in range(2):
        while True:
            nz = [c for c in range(col, m) if A[row, c] != 0]
            if len(nz) <= 1:
                break
            p = min(nz, key=lambda c: abs(A[row, c]))
            for c in nz:
                if c != p:
                    f = A[row, c] // A[row, p]
                    A[:, c] -= f * A[:, p]; U[:, c] -= f * U[:, p]
        if nz:
            p = nz[0]
            A[:, [col, p]] = A[:, [p, col]]; U[:, [col, p]] = U[:, [p, col]]
            col += 1
    K = U[:, col:]
    Q = np.array([[dot(K[:, a], K[:, b]) for b in range(K.shape[1])] for a in range(K.shape[1])], dtype=object)
    integral = all(x.denominator == 1 for x in Q.ravel()); even = all(int(Q[a, a]) % 2 == 0 for a in range(len(Q)))
    sg = sig(sp.Matrix(Q.astype(float).tolist()))
    # classes
    cls = {}
    kN1 = 0
    k2 = 4 + 2 * (i + j)                        # number of letters between N_1 and N_2
    v1 = np.array([0, 1], dtype=object)
    # run 2: letters k2 (s_b), k2+1 (s_c), k2-1 (s_a) if j, k2+2 (s_d) if i2
    v2 = kap[k2 - 1]
    P = {t: to_bd(unit(L(t)), v2) for t in [k2, k2 + 1] + ([k2 - 1] if j else []) + ([k2 + 2] if i2 else [])}
    cls['b2'] = P[k2 + 1] - P[k2]
    if j: cls['a2'] = P[k2] - P[k2 - 1]
    if i2: cls['c2'] = P[k2 + 2] - P[k2 + 1]
    # run 1: letters r (s_b), 1 (s_c), r-1 (s_a) if j2, 2 (s_d) if i
    R = {t: unit(L(t)) for t in [1] + ([2] if i else [])}
    for t in [r] + ([r - 1] if j2 else []):
        x = unit(L(t))
        for z in range(n):
            x = neg_loop(x, Z(z))
        R[t - r] = x
    R = {t: to_bd(x, v1) for t, x in R.items()}
    cls['b1'] = R[1] - R[0]
    if j2: cls['a1'] = R[0] - R[-1]
    if i: cls['c1'] = R[2] - R[1]
    # hidden spheres: direction from 0 to infinity; circle delta_0 (h1), -delta_0 or delta_0 (h2)
    cls['h1'] = to_bd(unit(0), d0) - unit(Z(0))
    x = unit(1)
    for t in range(1, k2 + 1):
        x = neg_loop(x, L(t))
    cls['h2'] = to_bd(x, d0) - unit(Z(1))
    # g_j through the G phases
    kg1 = 2 + 2 * i
    x = unit(0)
    for t in range(1, kg1 + 1):
        x = neg_loop(x, L(t))
    cls['g1'] = to_bd(x, d0) - unit(Z(0))
    x = unit(1)
    for t in range(1, k2 + 2 + 2 * i2 + 1):
        x = neg_loop(x, L(t))
    cls['g2'] = to_bd(x, d0) - unit(Z(1))
    for nme, x in cls.items():
        assert (bd(x) == 0).all(), nme
    th = [unit(Z(a + 1)) - unit(Z(a)) for a in range(3)] + [unit(a + 1) - unit(a) for a in range(3)]
    Gt = sp.Matrix(6, 6, lambda a, b: sp.Rational(dot(th[a], th[b]).numerator, dot(th[a], th[b]).denominator))
    Gi = Gt.inv()
    names = [k for k in ('a1', 'b1', 'c1', 'h1', 'a2', 'b2', 'c2', 'h2', 'g1', 'g2') if k in cls]
    fr = lambda f: sp.Rational(f.numerator, f.denominator)
    G = sp.Matrix(len(names), len(names), lambda a, b: fr(dot(cls[names[a]], cls[names[b]]))
                  - (sp.Matrix([[fr(dot(cls[names[a]], t)) for t in th]]) * Gi * sp.Matrix([[fr(dot(cls[names[b]], t))] for t in th]))[0])
    # unimodularity of ker / radical : gcd of maximal minors via determinant on complement of radical
    Qm = sp.Matrix([[int(x) for x in rowx] for rowx in Q])
    snf = smith_normal_form(Qm, domain=sp.ZZ)
    d = sorted(abs(snf[a, a]) for a in range(Qm.shape[0]))
    return letters, r, integral, even, sg, d, names, G


if __name__ == '__main__':
    first = True
    for s in (1, -1):
        for eps in (1, -1):
            q = (1, 1, 1, 1)
            letters, r, integral, even, sg, d, names, G = gram(q, s, eps)
            print('s', s, 'eps', eps, letters, 'integral', integral, 'even', even, 'signature', sg, 'elementary divisors', set(d))
            sp.pprint((names, G))
