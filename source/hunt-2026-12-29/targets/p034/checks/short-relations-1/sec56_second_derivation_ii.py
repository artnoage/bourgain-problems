#!/usr/bin/env python3
"""Second derivation of step (ii) of Section 5 (no counting of tuples), and the class p_n <= C n^(-alpha).

V = earlier blocks V0 followed by the block I.  q_m = p_m/r <= 1/2.
F = prod_{V0} (1+2 q cos), H = prod_I (1+2 q cos), g = sum_I 2 q cos.
E(relations with at least one element in I, up to sign) = (int FH - int F)/2
   <= 1/2 ( e^{2Q0} * (1/2) e^{|g|} int g^2  +  2 max_I(q) e^{2Q0} ),   Q0 = sum_{V0} q, |g| = 2 sum_I q.
"""
import numpy as np

rng = np.random.default_rng(8)


def product_on_grid(ms, qs, L):
    j = np.arange(L)
    out = np.ones(L)
    for m, q in zip(ms, qs):
        out *= 1 + 2 * q * np.cos(2 * np.pi * ((m * j) % L) / L)
    return out


worst = 0.0
n_cases = 0
for trial in range(120):
    r = int(rng.integers(2, 13))
    n1 = int(rng.integers(5, 25))
    e1 = n1 + int(rng.integers(5, 40))
    n2 = e1 + int(rng.integers(1, 60))
    e2 = n2 + int(rng.integers(20, 250))
    kind = trial % 3
    N = np.arange(1, e2 + 1)
    if kind == 0:      # nonincreasing
        p = np.minimum(1, rng.uniform(0.3, 3) * np.log(N + 2) / N)
    elif kind == 1:    # p_n <= C n^-alpha, not monotone
        p = np.minimum(1, rng.uniform(0.3, 2) * N ** (-0.5)) * (rng.random(e2) < 0.4)
    else:              # random heights below n^-0.6
        p = np.minimum(1, 2 * N ** (-0.6)) * rng.random(e2)
    q = p / r
    if q.max() > 0.5:
        q = np.minimum(q, 0.5)
    V0, I = np.arange(n1 + 1, e1 + 1), np.arange(n2 + 1, e2 + 1)
    L = 1
    while L <= V0.sum() + I.sum():
        L *= 2
    F, H = product_on_grid(V0, q[V0 - 1], L), product_on_grid(I, q[I - 1], L)
    E = ((F * H).mean() - F.mean()) / 2
    Q0, gsup, g2 = q[V0 - 1].sum(), 2 * q[I - 1].sum(), 2 * (q[I - 1] ** 2).sum()
    bound = 0.5 * (np.exp(2 * Q0) * 0.5 * np.exp(gsup) * g2 + 2 * q[I - 1].max() * np.exp(2 * Q0))
    if bound > 0:
        worst = max(worst, E / bound)
        n_cases += 1
print("second derivation of (ii): %d cases, largest E/bound = %.3f" % (n_cases, worst), "ok" if worst <= 1 else "VIOLATION")

# The set {2^(j^2)+i : 1<=i<=j}: O(log n) elements in [1,n], but Hartman-distributed.
print("\nLambda = {2^(j^2)+i, 1<=i<=j}: J blocks, |Lambda|, |Lambda|/log(max), max over t of |D| for the 9 values of t")
from fractions import Fraction
import math
ts = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 7), Fraction(1, 16), Fraction(1, 100), Fraction(3, 1024), Fraction(12345, 99991), Fraction(618033988749895, 10 ** 15), Fraction(1, 50)]
for J in (5, 10, 20, 40, 80, 160):
    Lam = [2 ** (j * j) + i for j in range(1, J + 1) for i in range(1, j + 1)]
    assert len(set(Lam)) == len(Lam)
    D = []
    for t in ts:
        ph = [float((m * t) % 1) for m in Lam]
        D.append(abs(sum(complex(math.cos(2 * math.pi * x), math.sin(2 * math.pi * x)) for x in ph)) / len(Lam))
    bd = [2 / ((J + 1) * abs(math.sin(math.pi * float(t)))) for t in ts]
    assert all(d <= b + 1e-9 for d, b in zip(D, bd))
    print("J=%3d |L|=%5d  |L|/log max=%.3f   " % (J, len(Lam), len(Lam) / math.log(max(Lam))) + " ".join("%.3f" % d for d in D))
