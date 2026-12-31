"""Audit A of NOTE-MARYLAND-MODEL.md: bad points along orbits (Lemma 3), D=1, h from (7.1). A test, not a proof.
A point b is bad iff |F_k(vartheta+b*omega)| <= kappa for some 0<|k|_1<=m with supp k in {|y|<=R}."""
import itertools, math
import numpy as np
om = (math.sqrt(5) - 1) / 2; g = 1.0; eps = 1.0

def h(t):
    t = t - np.round(t)
    return -np.cos(np.pi * t) / np.sin(np.pi * t) * np.sqrt(g * g + 4 * eps * eps * np.sin(np.pi * t) ** 2)

def vectors(n, m):
    out = []
    def rec(i, left, cur):
        if i == n:
            if any(cur): out.append(tuple(cur))
            return
        for v in range(-left, left + 1):
            rec(i + 1, left - abs(v), cur + [v])
    rec(0, m, [])
    # k and -k give the same condition
    return np.array([k for k in out if next(x for x in k if x) > 0], float)

for m, R in ((3, 4), (4, 3), (4, 5)):
    K = vectors(2 * R + 1, m)
    for theta in (0.0, 0.1234, om / 2 + 1e-7):
        L = 20000
        b = np.arange(-L, L + 1)
        E = h((theta + .5) + (b[:, None] + np.arange(-R, R + 1)[None, :]) * om)
        mn = np.empty(len(b)); 
        for i in range(0, len(b), 500):
            mn[i:i + 500] = np.min(np.abs(E[i:i + 500] @ K.T), axis=1)
        line = []
        for kap in (1e-3, 1e-4, 1e-5, 1e-6, 1e-8):
            bad = b[mn <= kap]
            c = np.zeros(2 * L + 2); c[bad + L + 1] = 1; c = np.cumsum(c)
            ell = 100
            mx = max(c[j + 2 * ell + 1] - c[j] for j in range(0, 2 * L + 1 - 2 * ell))
            line.append((kap, len(bad), int(mx), bad.tolist() if len(bad) <= 12 else '...'))
        print(f"m={m} R={R} #k={len(K)} theta={theta:.7f}")
        for l in line: print("    kappa=%.0e  bad in |b|<=20000: %d   max in a box of radius 100: %d   %s" % l)
