"""Audit 2 of Part 10B, Lemma 57.3 for KdV (u_t = -u_xxx + 6 u u_x on R/Z).

1. Integrals J_p, p = 1..5, from the WKB recursion, exact rational arithmetic; reduction modulo total
   derivatives to the form  1/2 (d^p u)^2 + P(u, ..., d^{p-1} u).
2. Exact checks: form, weight 2p+4, at most two factors d^{p-1}u, conservation along KdV.
3. (57.6), (57.7) for u = low part + A N^{-(p-1)} (high part), N -> infinity, i.e. |u|_{p-1} bounded, |u|_p ~ N.

A differential polynomial is a dict {(e_0, e_1, ..., e_K): coefficient}, e_j = exponent of d^j u.
"""
from fractions import Fraction as Fr
from collections import defaultdict
import math
import numpy as np


def trim(e):
    e = list(e)
    while e and e[-1] == 0:
        e.pop()
    return tuple(e)


def add(a, b, s=1):
    r = defaultdict(Fr, a)
    for k, v in b.items():
        r[k] += s * v
    return {k: v for k, v in r.items() if v != 0}


def mul(a, b):
    r = defaultdict(Fr)
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            n = max(len(k1), len(k2))
            k = tuple((k1[i] if i < len(k1) else 0) + (k2[i] if i < len(k2) else 0) for i in range(n))
            r[trim(k)] += v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def D(a):
    r = defaultdict(Fr)
    for k, v in a.items():
        for i, e in enumerate(k):
            if e:
                n = list(k) + [0]
                n[i] -= 1
                n[i + 1] += 1
                r[trim(n)] += v * e
    return {k: v for k, v in r.items() if v != 0}


def Dn(a, n):
    for _ in range(n):
        a = D(a)
    return a


def reduce_density(a):
    """Normal form modulo total derivatives: the highest derivative occurs with an exponent >= 2."""
    a = dict(a)
    out = {}
    while a:
        k = max(a, key=lambda e: (len(e), e))
        v = a.pop(k)
        if len(k) == 0:
            out[k] = out.get(k, Fr(0)) + v
            continue
        if len(k) == 1:
            out[k] = out.get(k, Fr(0)) + v
            continue
        if k[-1] >= 2:
            out[k] = out.get(k, Fr(0)) + v
            continue
        m = len(k) - 1
        e = k[m - 1]
        b = {trim(k[: m - 1]): Fr(1)}
        db = D(b)
        t = mul(db, {tuple([0] * (m - 1) + [e + 1]): Fr(-1, 1) * v / (e + 1)})
        a = add(a, t)
    return {k: v for k, v in out.items() if v != 0}


def partial(a, j):
    r = {}
    for k, v in a.items():
        if j < len(k) and k[j]:
            n = list(k)
            n[j] -= 1
            r[trim(n)] = r.get(trim(n), Fr(0)) + v * k[j]
    return r


def variational(a):
    r = {}
    n = max(len(k) for k in a)
    for j in range(n):
        r = add(r, Dn(partial(a, j), j), (-1) ** j)
    return r


def weight(k):
    return sum((j + 2) * e for j, e in enumerate(k))


U = {(1,): Fr(1)}
sigma = [None, U]
NMAX = 2 * 5 + 3
for n in range(1, NMAX):
    s = {k: -v for k, v in D(sigma[n]).items()}
    for j in range(1, n):
        s = add(s, mul(sigma[j], sigma[n - j]), -1)
    sigma.append(s)

J = {}
for p in range(0, 6):
    d = reduce_density(sigma[2 * p + 3])
    lead = d[tuple([0] * p + [2])]
    J[p] = {k: v / (2 * lead) for k, v in d.items()}

KdV = add({(0, 0, 0, 1): Fr(-1)}, {(1, 1): Fr(6)})
print("p  leading  weights  max order in P  max factors d^{p-1}u  monomials  conserved")
for p in range(1, 6):
    d = J[p]
    lead = tuple([0] * p + [2])
    P = {k: v for k, v in d.items() if k != lead}
    w = sorted(set(weight(k) for k in d))
    order = max(len(k) - 1 for k in P)
    fac = max((k[p - 1] if len(k) > p - 1 else 0) for k in P)
    cons = reduce_density(mul(variational(d), KdV))
    print(p, d[lead], w, order, fac if p > 1 else "-", len(P), cons == {})
print("J_1 =", {k: str(v) for k, v in J[1].items()})
print("J_2 =", {k: str(v) for k, v in J[2].items()})
print("J_3 =", {k: str(v) for k, v in J[3].items()})
print("a nonhomogeneous change of the sixth coefficient is seen by the test:",
      reduce_density(mul(variational(add(J[3], {(1, 0, 2): Fr(1)})), KdV)) != {})


def spectral_derivs(u, m):
    n = len(u)
    k = 2 * np.pi * np.fft.rfftfreq(n, 1.0 / n)
    uh = np.fft.rfft(u)
    return [np.fft.irfft(uh * (1j * k) ** j, n) for j in range(m + 1)]


def evaluate(poly, ders):
    r = np.zeros_like(ders[0])
    for k, v in poly.items():
        t = float(v) * np.ones_like(ders[0])
        for j, e in enumerate(k):
            if e:
                t = t * ders[j] ** e
        r += t
    return r


def f1(x, s):
    return np.sin(3.0 * s) * (1 + np.cos(2 * np.pi * x)) + s ** 4 * np.sin(4 * np.pi * x) + np.exp(s)


def test(p, seed, Ns):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(4, 2))
    ph = rng.uniform(0, 2 * np.pi, size=3)
    P = {k: v for k, v in J[p].items() if k != tuple([0] * p + [2])}
    dP = [partial(P, j) for j in range(p)]
    rows = []
    for N in Ns:
        n = 16 * N if N >= 64 else 1024
        x = np.arange(n) / n
        u = np.zeros(n)
        for j in range(1, 4):
            u += 0.3 * (a[j, 0] * np.cos(2 * np.pi * j * x) + a[j, 1] * np.sin(2 * np.pi * j * x)) / j ** 2
        amp = 20.0 * (2 * np.pi * N) ** (-(p - 1))
        u += amp * (np.cos(2 * np.pi * N * x + ph[0]) + np.cos(2 * np.pi * (N + 1) * x + ph[1])
                    + 0.7 * np.sin(2 * np.pi * (2 * N + 1) * x + ph[2]) / 2 ** (p - 1))
        d = spectral_derivs(u, p + 1)
        phi = f1(x, u)
        dphi = spectral_derivs(phi - phi.mean(), p + 1)
        np1 = np.sqrt(np.mean(d[p - 1] ** 2))
        npp = np.sqrt(np.mean(d[p] ** 2))
        dJ = np.mean(d[p] * dphi[p + 1])
        parts = [dJ]
        for j in range(p):
            t = np.mean(evaluate(dP[j], d) * dphi[j + 1])
            parts.append(t)
            dJ += t
        Jp = 0.5 * npp ** 2 + np.mean(evaluate(P, d))
        rows.append((N, np1, npp, abs(Jp - 0.5 * npp ** 2), abs(dJ) / (1 + npp ** 2),
                     max(abs(q) for q in parts) / (1 + npp ** 2), np.sqrt(np.mean(dphi[p + 1] ** 2)) * npp / (1 + npp ** 2)))
    return rows


for p in (3, 4):
    print(f"\np = {p}:   N   |u|_(p-1)    |u|_p     |J_p - |u|_p^2/2|   |dJ_p[d_x f]|/(1+|u|_p^2)   largest single term   product of the norms (without the cancellation)")
    for seed in (1, 2, 3):
        for r in test(p, seed, [8, 32, 128, 512, 2048]):
            print("   %6d  %9.3f  %11.4g   %12.5g   %14.6g   %14.6g   %14.6g" % r)
