"""Lemma 4.4 with h = 3 for structured independent sets in F_2^D (D <= 18).
Printed: largest common translate max_{a<b,z} |C_a cap (z+C_b)|, max_T |E[T phi1 phi2 phi3]| for random and for all + signs, and the
sign-free bound (4.5):  2^{-3} max_T E[T prod_j (g_{j,1}-1)].
"""
import itertools
from collections import Counter
import numpy as np

rng = np.random.default_rng(17)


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
    for v in vs:
        v = int(v)
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return len(basis)


def make(kind, D):
    a = [1 << i for i in range(D)]
    if kind == "basis":
        return a
    if kind == "path":
        return [a[0]] + [a[i] ^ a[i + 1] for i in range(D - 1)]
    if kind == "path2":
        return [a[0], a[1]] + [a[i] ^ a[i + 2] for i in range(D - 2)]
    if kind == "flag":
        return [(1 << (i + 1)) - 1 for i in range(D)]
    if kind == "triples":
        return [a[0], a[0] ^ a[1]] + [a[i] ^ a[i + 1] ^ a[i + 2] for i in range(D - 2)]
    if kind == "rand":
        while True:
            c = [int(x) for x in rng.choice(2 ** D - 1, size=D, replace=False) + 1]
            if rank(c) == D:
                return c


def phi_g(C, eps, D):
    pts = np.arange(2 ** D, dtype=np.int64)
    S = np.zeros(2 ** D)
    lg = np.zeros(2 ** D)
    for c, e in zip(C, eps):
        ch = 1 - 2 * par(pts & c)
        S += e * ch
        lg += np.log(1 + D ** -0.5 * ch)
    return 0.5 * np.sin(np.arctan(D ** -0.5) * S), np.exp(lg) - 1


for kinds in (("basis", "path", "path2"), ("basis", "path", "flag"), ("basis", "path", "triples"), ("basis", "rand", "rand"), ("path", "flag", "rand")):
    for D in (6, 9, 12, 15, 18):
        Cs = [make(k, D) for k in kinds]
        assert all(rank(C) == D for C in Cs)
        t = max(max(Counter(x ^ y for x in A for y in B).values()) for A, B in itertools.combinations(Cs, 2))
        out = []
        for s in ("rand", "plus"):
            pr = np.ones(2 ** D)
            ab = np.ones(2 ** D)
            for C in Cs:
                e = rng.choice([-1, 1], size=D) if s == "rand" else np.ones(D)
                p, g = phi_g(C, e, D)
                pr = pr * p
                ab = ab * g
            out.append(np.abs(fwht(pr)).max() / 2 ** D)
        bound = np.abs(fwht(ab)).max() / 2 ** D / 8
        print("+".join(kinds), f"D={D:2d} common translate {t}: random signs {out[0]:.4f}, all + {out[1]:.4f}, sign-free bound {bound:.4f}")
