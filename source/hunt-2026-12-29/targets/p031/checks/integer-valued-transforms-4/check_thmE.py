#!/usr/bin/env python3
"""Exact check of the examples in Section 11 (integers and Fractions only).

For given N and m it expands the product of Fejer kernels prod_{j<=m} K_N(v_j.x) directly as a dictionary
frequency -> coefficient and does not use the claim of the text. Then it tests every frequency."""
from fractions import Fraction as Fr
from itertools import product, combinations
import sys


def conv(P, v, N):
    """multiply the trigonometric polynomial P by K_N(v.x)"""
    R = {}
    for n in range(-N, N + 1):
        c = 1 - Fr(abs(n), N + 1)
        for f, a in P.items():
            g = tuple(f[i] + n * v[i] for i in range(len(v)))
            R[g] = R.get(g, 0) + a * c
    return R


def in_Omega0(x):
    x1, x2, x3 = x
    return x1 > 0 and x2 > x1 * x1 - 1 and x1 * (x3 + 1) > x2 * x2


def in_Omega_m(x, tau):
    x1, x2, x3 = x
    return x1 > 0 and all(t * t - 2 * t * x1 + x2 > -1 and t * t * x1 - 2 * t * x2 + x3 > -1 for t in tau)


def in_K0(y):
    y0, y1, y2, y3 = y
    return min(y) > 0 and y1 * y1 <= y0 * y2 and y2 * y2 <= y1 * y3


def h(x, tau):
    x1, x2, x3 = x
    return (x1 - 1,) + tuple(t * t - 2 * t * x1 + x2 for t in tau) + tuple(t * t * x1 - 2 * t * x2 + x3 for t in tau)


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))


def run(N, m, subsets=True):
    q = 4 * N + 1
    tau = [q ** j for j in range(1, m + 1)]
    v = [(t, t ** 2, t ** 3) for t in tau]
    P = {(0, 0, 0): Fr(1)}
    for w in v:
        P = conv(P, w, N)
    assert len(P) == (2 * N + 1) ** m, "frequencies are not distinct"
    assert P[(0, 0, 0)] == 1 and all(a > 0 for a in P.values())
    fac = 1 + Fr(1, N)
    V = set(v)
    # Omega_0 subset of Omega_m on the frequencies; V in Omega_0
    assert all(in_Omega0(x) for x in V)
    cnt0 = cntm = 0
    for x, a in P.items():
        o0, om = in_Omega0(x), in_Omega_m(x, tau)
        assert (not o0) or om
        cnt0 += o0
        cntm += om
        if om:
            assert x in V and fac * a == 1, (x, a)
        # the cone: first coordinate 1
        if in_K0((1,) + x):
            assert o0
        hx = h(x, tau)
        assert (min(hx) >= 0) == om
    assert cnt0 == cntm == m
    assert all(in_K0((1,) + x) for x in V)
    # any four points of V affinely independent (at most three in a plane)
    for a, b, c, d in combinations(v, 4):
        assert det3(*[tuple(p[i] - a[i] for i in range(3)) for p in (b, c, d)]) != 0
    if subsets and m <= 5:
        for r in range(m + 1):
            for W in combinations(v, r):
                Q = {(0, 0, 0): Fr(1)}
                for w in W:
                    Q = conv(Q, w, N)
                assert {x for x in Q if in_Omega_m(x, tau)} == set(W)
    print(f"N={N}, m={m}, q={q}: {len(P)} frequencies, exactly {cntm} of them in Omega_m (the points of V), norm {fac}; cone, map h and subsets W ok")


for N, m in [(1, 1), (1, 4), (1, 9), (2, 5), (2, 7), (3, 6), (5, 5), (10, 4)]:
    run(N, m)

# Is q = 4N+1 needed? Smallest base q for which the statement (11.3) still holds (information only)
for N in (1, 2, 3):
    for q in range(2, 4 * N + 2):
        ok = True
        for m in range(2, 5):
            tau = [q ** j for j in range(1, m + 1)]
            v = [(t, t ** 2, t ** 3) for t in tau]
            seen = {}
            for n in product(range(-N, N + 1), repeat=m):
                x = tuple(sum(n[j] * v[j][i] for j in range(m)) for i in range(3))
                if in_Omega_m(x, tau) and x not in v:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            print(f"N={N}: the claim (for m <= 4) already holds for q={q}")
            break
