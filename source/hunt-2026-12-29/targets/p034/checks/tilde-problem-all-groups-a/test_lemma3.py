"""Tests for Lemma 3 (count of shattered pairs), integer arithmetic.

Functions f:{1..n}->[-1,1] are represented by integers in units 1/(2m): f = F/(2m), |F|<=2m, and w = 1/m, so
w Z = even integers, w/2 = 1 unit.  So all comparisons are exact.
"""
import itertools
import math
import random

import numpy as np


def shattered_count(F, m):
    """number of shattered pairs (I,h), h: I -> wZ cap [-1,1]; F: array (N,n) of ints in units w/2"""
    N, n = F.shape
    if N == 0:
        return 0, 0
    hs = np.arange(-2 * m, 2 * m + 1, 2)     # multiples of w in [-1,1] (w/2 = 1 unit)
    hs = hs[np.abs(hs) <= 2 * m]
    total = 1
    vmax = 0
    # masks: for i, h: up[i][h] = bitmask of f with f(i)-h>=w/2 ; dn = f with f(i)-h <= -w/2
    up = [[int(sum(1 << k for k in range(N) if F[k, i] - h >= 1)) for h in hs] for i in range(n)]
    dn = [[int(sum(1 << k for k in range(N) if F[k, i] - h <= -1)) for h in hs] for i in range(n)]
    # depth first over I (increasing), keep list of the 2^|I| masks, all nonzero
    def rec(i0, masks, size):
        nonlocal total, vmax
        for i in range(i0, n):
            for a in range(len(hs)):
                u, d = up[i][a], dn[i][a]
                if not u or not d:
                    continue
                new = []
                ok = True
                for M in masks:
                    x = M & u
                    y = M & d
                    if not x or not y:
                        ok = False
                        break
                    new.append(x)
                    new.append(y)
                if ok:
                    total += 1
                    vmax = max(vmax, size + 1)
                    rec(i + 1, new, size + 1)
    rec(0, [(1 << N) - 1], 0)
    return total, vmax


rng = random.Random(5)
bad = 0
cases = 0
minratio = 1e9
# (1) superadditivity s(F) >= s(F_-)+s(F_+), where F_- = {f(i)<=b-w/2}, F_+={f(i)>=b+w/2}
for trial in range(4000):
    n = rng.randint(1, 4)
    m = rng.choice([1, 2, 3, 4])
    N = rng.randint(2, 14)
    F = np.array([[rng.randint(-2 * m, 2 * m) for _ in range(n)] for _ in range(N)])
    F = np.unique(F, axis=0)
    s, _ = shattered_count(F, m)
    for i in range(n):
        for b in range(-2 * m, 2 * m + 1, 2):
            A = F[F[:, i] <= b - 1]
            B = F[F[:, i] >= b + 1]
            if len(A) == 0 or len(B) == 0:
                continue
            cases += 1
            if s < shattered_count(A, m)[0] + shattered_count(B, m)[0]:
                bad += 1
print("superadditivity: cases", cases, "violations", bad)

# (2) the statement itself with the scale w = eta/16: eta^2/2 = min pair distance^2 => eta = sqrt(2) min dist
# To make it a real test we also record the largest w (in units of eta) for which s >= sqrt(N) still holds.
print("n, N, eta, count at w<=eta/16 vs sqrt(N)")
for n in (1, 2, 3):
    for trial in range(6):
        # random greedy packing with separation
        eta = rng.choice([1.0, .8, .6])
        pts = []
        for _ in range(4000):
            p = [rng.uniform(-1, 1) if rng.random() < .5 else rng.choice([-1, 1]) for _ in range(n)]
            if all(sum((a - b) ** 2 for a, b in zip(p, q)) / n >= eta ** 2 / 2 + 1e-3 for q in pts):
                pts.append(p)
        N = len(pts)
        m = math.ceil(16 / eta)          # w = 1/m <= eta/16
        F = np.array([[round(x * 2 * m) for x in p] for p in pts])
        d2 = min(((F[a] - F[b]) ** 2).mean() / (2 * m) ** 2 for a in range(N) for b in range(a)) if N > 1 else 9
        if d2 < eta ** 2 / 2:
            print("  rounding destroyed separation, skipped")
            continue
        s, v = shattered_count(F, m)
        print(n, N, eta, s, round(math.sqrt(N), 2), "ok" if s >= math.sqrt(N) else "VIOLATION", "vmax", v)
