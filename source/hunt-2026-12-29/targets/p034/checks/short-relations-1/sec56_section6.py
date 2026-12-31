#!/usr/bin/env python3
"""Section 6: constants, the exponential integral of a disjoint union of quasi-independent sets, and the
deduction of the second sentence.  Evidence only."""
import itertools
import math
import random

import numpy as np
from mpmath import iv, mp, mpf

iv.dps = 30
mp.dps = 40
ok = True


def chk(name, cond):
    global ok
    ok &= bool(cond)
    print("%-92s %s" % (name, "ok" if cond else "FAILS"))


# --- 1. constants of (iii), (iv) of Proposition R, interval arithmetic ---
eps = iv.mpf(1) / 576
chk("log 2 <= 800/576", iv.log(2) < iv.mpf(800) / 576)
chk("log 4 < 1600/1152", iv.log(4) < iv.mpf(1600) / 1152)
chk("1/288 - 2/1152 = 1/576", iv.mpf(1) / 288 - iv.mpf(2) / 1152 - eps in iv.mpf([-1e-25, 1e-25]))
# X >= beta M/6: b2 M (1/4 - b2/32 - 1/6) - log 2 >= 0 for b2 <= 1/72, b2 M >= 1600
chk("1600 (1/12 - 1/(72*32)) > log 2", 1600 * (iv.mpf(1) / 12 - iv.mpf(1) / (72 * 32)) > iv.log(2))
chk("beta^4 M/16 <= beta^2 M/1152 for beta^2 <= 1/72", iv.mpf(1) / (72 * 16) <= iv.mpf(1) / 1152 + iv.mpf(1e-25))
chk("his tau = L/M <= eps^2/4 <= 1/144", eps ** 2 / 4 < iv.mpf(1) / 144)
chk("short proof: tau = eps s/M <= eps <= 1/144", eps < iv.mpf(1) / 144)


# --- 2. exponential integral: F(tau) <= tau^2 M^2/(2 s) for a disjoint union of t quasi-independent sets ---
def F_exact_complete_graph_F2(n, tau):
    """A = {e_i+e_j} in F_2^n, n even: disjoint union of n-1 perfect matchings; S = ((sum x)^2 - n)/2."""
    tot = mpf(0)
    for k in range(n + 1):
        S = mpf((n - 2 * k) ** 2 - n) / 2
        tot += mp.binomial(n, k) * mp.exp(tau * S)
    return mp.log(tot / mpf(2) ** n)


worst = 0
for n in (4, 6, 8, 12, 20, 40, 80, 200, 400):
    M, s = n * (n - 1) // 2, n // 2
    for c in (0.01, 0.1, 0.3, 1, 3, 10):
        tau = mpf(c) / n
        r = F_exact_complete_graph_F2(n, tau) / (tau ** 2 * M ** 2 / mpf(2 * s))
        worst = max(worst, r)
chk("complete graphs over F_2, n <= 400: F(tau) <= tau^2 M^2/(2s), max ratio %.4f" % float(worst), worst <= 1)


def is_qi(B):
    """quasi-independence of a list of integers by the set of all signed sums"""
    sums = {0: 1}
    for b in B:
        new = dict(sums)
        for v, c in sums.items():
            for d in (b, -b):
                new[v + d] = new.get(v + d, 0) + c
        sums = new
    return sums[0] == 1


def greedy_cover(A, s, rnd):
    """disjoint quasi-independent subsets with s elements as long as they are found"""
    rest = list(A)
    fam = []
    fails = 0
    while len(rest) >= s and fails < 60:
        rnd.shuffle(rest)
        B = []
        for a in rest:
            if is_qi(B + [a]):
                B.append(a)
                if len(B) == s:
                    break
        if len(B) == s:
            fam.append(B)
            bs = set(B)
            rest = [a for a in rest if a not in bs]
            fails = 0
        else:
            fails += 1
    return fam


rnd = random.Random(3)
worst, cases, worstlev = 0, 0, 0
for A in ([*range(1, 41)], [*range(1, 121)], [k * k for k in range(1, 41)], [2 ** i + 2 ** j for i in range(9) for j in range(i)], sorted(rnd.sample(range(1, 2000), 60))):
    for s in (3, 4, 5, 6):
        fam = greedy_cover(A, s, rnd)
        if not fam:
            continue
        A0 = [a for B in fam for a in B]
        M, t = len(A0), len(fam)
        L = 2 * max(A0) * 8
        x = np.arange(L) / L
        SB = np.array([sum(np.cos(2 * np.pi * b * x) for b in B) for B in fam])
        Stot = SB.sum(axis=0)
        for u in (0.05, 0.2, 0.5, 1.0, 2.0, 4.0):
            tau = u / t
            F = math.log(np.exp(tau * Stot).mean())
            worst = max(worst, F / (tau ** 2 * M ** 2 / (2 * s)))
            for e in (0.3, 0.5, 0.7):  # level sets: union bound of the text, and the averaged one
                lev = (Stot >= e * M).mean()
                union = min(1, t * math.exp(-e * e * s / 2))
                if lev > 0:
                    worstlev = max(worstlev, lev / union)
            cases += 1
chk("sets of integers, %d cases: F(tau) <= tau^2 M^2/(2s), max ratio %.4f" % (cases, worst), worst <= 1)
chk("the same sets: |{S >= e M}| <= t exp(-e^2 s/2), max ratio %.4f" % worstlev, worstlev <= 1)

# --- 3. deduction of the second sentence, random parameters ---
bad = 0
rnd = random.Random(11)
for _ in range(200000):
    C6 = math.exp(rnd.uniform(0, 30))
    eta = rnd.uniform(1e-3, 1)
    etap = eta / (2 * math.sqrt(C6))
    lK1 = rnd.uniform(math.log(1000), 40)      # log K(Lambda, eta)
    lK2 = rnd.uniform(lK1, 60)                 # log K(Lambda, eta')
    lK = max(lK1, 2 * lK2)
    # d >= d(A) >= 1, |A| <= C6 d(A)^2, |A| >= K d, |A| > d^2
    ldA = rnd.uniform(0, 200)
    lA = rnd.uniform(0, math.log(C6) + 2 * ldA)
    ld = rnd.uniform(ldA, max(ldA, lA / 2))
    if not (lA >= lK + ld and lA > 2 * ld):
        continue
    ldp = lA / 2
    if not (ld <= ldp and lK2 + ldp <= lA + 1e-9):
        bad += 1
    left = math.log(etap) + ldp - math.log(lA - ldp)
    right = math.log(eta) + ld - math.log(lA - ld)
    if left > right + 1e-9:
        bad += 1
chk("second sentence, 200000 random parameter sets, violations: %d" % bad, bad == 0)


# --- 4. d(A) for complete graphs over F_2 (sharpness of d(A) >= c min q(A')) ---
rng = np.random.default_rng(1)
print("\ncomplete graph, F_2^n: |A|, q(A)=n-1, d(A) (mean over random omega), d(A)/n, |A|/d(A)^2")
for n in (6, 8, 10, 12, 14, 16):
    X = np.array(list(itertools.product((1, -1), repeat=n - 1)), dtype=np.float32)
    X = np.hstack([np.ones((len(X), 1), dtype=np.float32), X])
    vals = []
    for _ in range(12):
        W = np.zeros((n, n), dtype=np.complex64)
        iu = np.triu_indices(n, 1)
        W[iu] = np.exp(2j * np.pi * rng.random(len(iu[0])))
        vals.append(np.abs(np.einsum("ki,ki->k", X @ W, X)).max())
    M = n * (n - 1) / 2
    dA = np.mean(vals) ** 2 / M
    print("n=%2d |A|=%3d q=%2d d=%.2f d/n=%.3f |A|/d^2=%.3f" % (n, M, n - 1, dA, dA / n, M / dA ** 2))
print("\nALL OK" if ok else "\nSOMETHING FAILS")
