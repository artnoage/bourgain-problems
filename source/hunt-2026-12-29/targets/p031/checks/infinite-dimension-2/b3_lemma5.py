"""Lemma 5 (5.6): exact tests in rational arithmetic.
(1) the text's multipliers theta, u_1, u_2, R_i: f = f_1+f_2+f_3, (i), (ii), R_i: X(H_i) -> X(S), R_i f_i = f_i;
(2) the reduction and the simple cases, for all gamma in a box, all signs, zero entries and non primitive vectors;
(3) my second derivation: mu_1+mu_2+mu_3 = 1 on S, mu_i = 0 on H_i minus S (diagonal embedding);
(4) norms: total variation of the measure with transform rho, L1 norms of the kernels."""
import itertools
from fractions import Fraction as F

import numpy as np


def sig(b, c, x):
    """sigma_{b,c}(x), x >= 0"""
    if x <= b:
        return F(1)
    if x >= c:
        return F(0)
    return (c - x) / (c - b)


def rho(x):
    if x <= 0 or x >= 4:
        return F(0)
    if x < F(1, 6):
        return 6 * x
    if x <= 3:
        return F(1)
    return 4 - x


def tri(x):
    return max(F(0), 1 - abs(x))


def normalize(g, N):
    """the reductions of the text; returns ('empty'|'simple0'|'cone'|'rest', g, N, permutation)"""
    g = list(g)
    if N < 0:
        g, N = [-a for a in g], -N
    if N == 0:
        if all(a >= 0 for a in g) or all(a <= 0 for a in g):
            return "simple0", g, N, (0, 1, 2)
        if sum(a > 0 for a in g) != 1:
            g = [-a for a in g]
        assert sum(a > 0 for a in g) == 1
        i = [a > 0 for a in g].index(True)
        p = (i,) + tuple(j for j in range(3) if j != i)
        return "cone", [g[j] for j in p], N, p
    pos = [i for i in range(3) if g[i] > 0]
    if not pos:
        return "empty", g, N, (0, 1, 2)
    p = tuple(pos) + tuple(j for j in range(3) if j not in pos)
    h = [g[j] for j in p]
    return ("cone" if len(pos) == 1 else "rest"), h, N, p


stats = {}


def check(g, N, B):
    kind, h, N, p = normalize(g, N)
    stats[kind] = stats.get(kind, 0) + 1
    if kind == "empty":
        return
    rng = range(-B, B + 1)
    H = [k for k in itertools.product(rng, rng, rng) if h[0] * k[0] + h[1] * k[1] + h[2] * k[2] == N]
    S = {k for k in H if min(k) >= 0}
    if kind == "simple0":
        Z = {k for k in itertools.product(range(B + 1), repeat=3) if all(k[i] == 0 for i in range(3) if h[i] != 0)}
        assert S == Z
        return
    if not S:
        return
    Hi = [{k for k in H if all(k[j] >= 0 for j in range(3) if j != i)} for i in range(3)]
    if kind == "cone":
        assert h[0] > 0 and h[1] <= 0 and h[2] <= 0
        assert Hi[0] == S
        return
    assert h[0] > 0 and h[1] > 0 and N > 0
    b = lambda i, k: F(h[i] * k[i], N)
    neg = h[2] < 0

    def mult(k):
        th = sig(F(1), F(2), abs(b(2, k))) if neg else F(1)
        u1 = 1 - sig(F(1, 6), F(1, 3), abs(b(0, k)))
        u2 = 1 - sig(F(1, 6), F(1, 3), abs(b(1, k)))
        return th * u1, th * (1 - u1) * u2, 1 - th + th * (1 - u1) * (1 - u2)

    def R(i, k):
        if i == 2 and neg:
            return 1 - sig(F(1), F(2), abs(b(0, k) + b(1, k)))
        return rho(b(i, k))

    for k in S:
        m = mult(k)
        assert sum(m) == 1
        if m[0] != 0:
            assert F(1, 6) <= b(0, k) <= 3
        if m[1] != 0:
            assert F(1, 6) <= b(1, k) <= 3
        if h[2] == 0:
            assert m[2] == 0
        if m[2] != 0:
            assert (F(1, 3) <= b(2, k) <= 1) if h[2] > 0 else abs(b(2, k)) >= 1
        for i in range(3):
            if m[i] != 0:
                assert R(i, k) == 1
    for i in range(3):
        if i == 2 and h[2] == 0:
            continue
        for k in Hi[i]:
            if R(i, k) != 0:
                assert k in S, (h, N, i, k)
    # second derivation: diagonal embedding
    def mu(i, k):
        x = b(i, k)
        if not neg:
            return tri(x - 1)
        if i == 0:
            return tri(b(2, k)) * (tri(b(0, k) - 1) + tri(b(0, k) - 2))
        if i == 1:
            return tri(b(2, k)) * tri(b(0, k))
        return 1 - sig(F(1), F(2), abs(b(0, k) + b(1, k)))

    idx = [i for i in range(3) if h[i] != 0]
    for k in S:
        assert sum(mu(i, k) for i in idx) == 1, (h, N, k, [mu(i, k) for i in idx])
    for i in idx:
        for k in Hi[i] - S:
            assert mu(i, k) == 0, (h, N, i, k)


named = [((1, 1, -1), n) for n in range(1, 9)] + [((2, 3, 5), n) for n in (5, 7, 11, 23, 30)] + [((1, 1, 0), n) for n in (1, 2, 5, 9)] \
    + [((3, 5, -7), n) for n in (1, 2, 4, 8, 15, 22)] + [((2, 2, 2), 6), ((4, 6, -2), 8), ((1, 1, 1), 1), ((1, 1, 1), 12), ((1, 7, -9), 3)]
for g, N in named:
    check(g, N, 26)
print("named examples:", len(named), "all assertions hold;", stats)
stats.clear()
cnt = 0
for g in itertools.product(range(-3, 4), repeat=3):
    if g == (0, 0, 0):
        continue
    for N in range(-6, 7):
        check(g, N, 9)
        cnt += 1
print("all gamma in [-3,3]^3, |N| <= 6:", cnt, "cases, all assertions hold;", stats)

# (4) -----------------------------------------------------------------
def tv(fun, L=4000.0, h=0.01, sup=(-1, 6)):
    """L1 norm of the inverse Fourier transform of a piecewise linear function with compact support, by direct quadrature"""
    xs = np.linspace(sup[0], sup[1], 14001)
    dx = xs[1] - xs[0]
    f = fun(xs)
    ys = np.arange(-60, 60, 0.01)
    val = np.array([np.sum(f * np.exp(1j * xs * y)) * dx / (2 * np.pi) for y in ys])
    return np.sum(np.abs(val)) * 0.01


rf = lambda x: np.interp(x, [0, 1 / 6, 3, 4], [0, 1, 1, 0], left=0, right=0)
print("norm of the measure with transform rho (quadrature on |y|<60): about %.2f" % tv(rf))
print("norm of the multiplier with transform tri(x-1): 1 (tri is positive definite); check: %.3f" % tv(lambda x: np.maximum(0, 1 - np.abs(x - 1))))
