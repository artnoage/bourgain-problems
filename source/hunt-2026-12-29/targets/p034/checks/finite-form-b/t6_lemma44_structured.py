"""Lemma 4.4 for h = 2, 3 with structured independent sets inside V = F_2^D (many relations, few common translates):
 path:  C_2 = {a_1, a_1+a_2, a_2+a_3, ..., a_{D-1}+a_D}
 flag:  C_2 = {a_1, a_1+a_2, a_1+a_2+a_3, ...}
 compl: C_2 = {S_even complement type: a_i + (sum of all a)}  (translate of C_1 by the sum: must NOT be small)
 rand:  random basis
Computed: max over T of |E[T phi_1 phi_2]|, max over T of |E[T phi_1 phi_2 phi_3]|, max_z |C_a cap (z+C_b)|, for random signs and all + signs.
Also the 'absolute' sum of (4.5): sup_T 2^{-h} sum' D^{-sum|B_j|/2} (all signs at once) = 2^{-h} sup_T E[T prod (g_{j,1}-1)].
"""
import numpy as np
from collections import Counter

rng = np.random.default_rng(11)


def par(a):
    a = a.copy()
    for s in (16, 8, 4, 2, 1):
        a ^= a >> s
    return a & 1


def fwht(a):
    n = len(a)
    h = 1
    a = a.copy()
    while h < n:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h] + a[:, h:]
        y = a[:, :h] - a[:, h:]
        a = np.concatenate([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def rank(vs):
    basis = {}
    r = 0
    for v in vs:
        v = int(v)
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def phi(C, eps, k):
    D = len(C)
    pts = np.arange(2 ** k, dtype=np.int64)
    z = np.ones(2 ** k, dtype=complex)
    g = np.ones(2 ** k)
    for c, e in zip(C, eps):
        ch = 1 - 2 * par(pts & c)
        z *= 1 + 1j * D ** -0.5 * e * ch
        g *= 1 + D ** -0.5 * ch
    return 0.5 * (1 + 1 / D) ** (-D / 2) * z.imag, g - 1


def sets(kind, D):
    a = [1 << i for i in range(D)]
    if kind == "path":
        return a, [a[0]] + [a[i] ^ a[i + 1] for i in range(D - 1)]
    if kind == "flag":
        return a, [(1 << (i + 1)) - 1 for i in range(D)]
    if kind == "compl":
        full = (1 << D) - 1
        return a, [x ^ full for x in a]
    while True:
        c = [int(x) for x in rng.choice(2 ** D - 1, size=D, replace=False) + 1]
        if rank(c) == D:
            return a, c


for kind in ("path", "flag", "rand", "compl"):
    for D in (4, 6, 8, 10, 12, 14, 16, 18):
        C1, C2 = sets(kind, D)
        if rank(C2) < D:
            continue
        t = max(Counter(x ^ y for x in C1 for y in C2).values())
        res = []
        for signs in ("rand", "plus"):
            e1 = rng.choice([-1, 1], size=D) if signs == "rand" else np.ones(D, dtype=int)
            e2 = rng.choice([-1, 1], size=D) if signs == "rand" else np.ones(D, dtype=int)
            p1, g1 = phi(C1, e1, D)
            p2, g2 = phi(C2, e2, D)
            res.append(np.abs(fwht(p1 * p2)).max() / 2 ** D)
        ab = 0.25 * np.abs(fwht(g1 * g2)).max() / 2 ** D
        print(f"{kind:6s} D={D:2d} max common translate {t:2d}: max_T|E[T phi1 phi2]| random signs {res[0]:.4f}, all + {res[1]:.4f}, bound (4.5) sup over all signs {ab:.4f}")
