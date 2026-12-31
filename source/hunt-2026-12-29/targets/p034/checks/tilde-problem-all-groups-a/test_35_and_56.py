"""(I) Section 3.5, first step, for real families of characters: number of shattered pairs (I,h) of {f_x : x in X}, w=eta/16,
    compared with N^(1/2), and inequality (3.1): log N <= 2 v log(66 e k/(eta v)).
(II) the volume comparison (5.6): vol K(g_0..g_3) <= vol K_0 for A_1 with n=1,2 elements in Z_M (exact polytopes, qhull)."""
import itertools
import math

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, HalfspaceIntersection

rng = np.random.default_rng(2)


def count_pairs(F, w):
    N, n = F.shape
    m = int(math.floor(1 / w + 1e-12))
    hs = np.arange(-m, m + 1) * w
    up = [[sum(1 << k for k in range(N) if F[k, i] - h >= w / 2) for h in hs] for i in range(n)]
    dn = [[sum(1 << k for k in range(N) if h - F[k, i] >= w / 2) for h in hs] for i in range(n)]
    total, vmax = 1, 0

    def rec(i0, masks, size):
        nonlocal total, vmax
        for i in range(i0, n):
            seen = {}
            for a in range(len(hs)):
                key = (up[i][a], dn[i][a])
                if not key[0] or not key[1]:
                    continue
                seen[key] = seen.get(key, 0) + 1        # identical masks counted with multiplicity
            for (u, d), mult in seen.items():
                new = []
                ok = True
                for M in masks:
                    x, y = M & u, M & d
                    if not x or not y:
                        ok = False
                        break
                    new += [x, y]
                if ok:
                    t0 = total
                    total += 1
                    vmax = max(vmax, size + 1)
                    rec(i + 1, new, size + 1)
                    total = t0 + mult * (total - t0)
    rec(0, [(1 << N) - 1], 0)
    return total, vmax


def separated(vals, eta):
    alive = np.ones(len(vals), bool)
    idx = []
    for m in range(len(vals)):
        if alive[m]:
            idx.append(m)
            alive &= (np.abs(vals - vals[m]) ** 2).mean(1) >= eta ** 2
    return idx


def cyc(M, chars):
    return np.exp(2j * np.pi * np.outer(np.arange(M), chars) / M)


print("(I)")
fams = [("Z_60: 1,2", cyc(60, [1, 2])), ("Z_60: 0,1,30 (trivial, order 60, order 2)", cyc(60, [0, 1, 30])),
        ("Z_60: 20,40,1 (order 3, minus it, order 60)", cyc(60, [20, 40, 1])), ("Z_64: 1,2,3", cyc(64, [1, 2, 3])),
        ("Z_81: 1,3,9", cyc(81, [1, 3, 9]))]
X4 = np.array(list(itertools.product((0, 1), repeat=4)))
fams.append(("F_2^4: basis", (1. - 2 * X4).astype(complex)))
for name, V in fams:
    for eta in (1.0, .7):
        idx = separated(V, eta)
        N = len(idx)
        if N < 2:
            continue
        F = np.hstack([V[idx].real, V[idx].imag])
        k = V.shape[1]
        s, v = count_pairs(F, eta / 16)
        rhs = 2 * v * math.log(66 * math.e * k / (eta * v))
        print(f"  {name:45s} eta={eta} N={N:3d} pairs={s:9d} >= {math.sqrt(N):5.2f}   v={v}  log N={math.log(N):.2f} <= {rhs:.2f}")
        assert s >= math.sqrt(N) and math.log(N) <= rhs

print("(II)")
cs = math.exp(-2) / (3 * math.sqrt(2))


def volume(A1, M, gs):
    """polytope {h=sum_{A1} (a+ib) gamma : Re(i^j h) <= 3cs+Re g_j on Z_M}"""
    n = len(A1)
    E = np.exp(2j * np.pi * np.outer(np.arange(M), A1) / M)     # M x n
    rows, rhs = [], []
    for j in range(4):
        Z = (1j ** j) * E
        rows.append(np.hstack([Z.real, -Z.imag]))
        rhs.append(3 * cs + gs[j].real)
    A = np.vstack(rows)
    b = np.concatenate(rhs)
    nr = np.linalg.norm(A, axis=1)
    keep = nr > 1e-9
    if (b[~keep] < 0).any():
        return 0.
    A, b, nr = A[keep], b[keep], nr[keep]
    r = linprog(c=[0] * (2 * n) + [-1], A_ub=np.hstack([A, nr[:, None]]), b_ub=b, bounds=[(None, None)] * (2 * n) + [(None, None)], method="highs")
    if r.status != 0 or r.x[-1] <= 1e-9:
        return 0.
    hs = HalfspaceIntersection(np.hstack([A, -b[:, None]]), r.x[:-1])
    return ConvexHull(hs.intersections).volume


worst = 0
cnt = 0
for trial in range(400):
    M = int(rng.integers(5, 14))
    n = int(rng.integers(1, 3))
    A1 = rng.choice(np.arange(1, M), size=n, replace=False)
    zero = [np.zeros(M, complex)] * 4
    v0 = volume(A1, M, zero)
    if v0 <= 0:
        continue
    S = rng.choice(np.arange(1, M), size=int(rng.integers(1, min(5, M - 1))), replace=False)
    scale = 10 ** rng.uniform(-3, -0.3)
    gs = []
    for j in range(4):
        c = (rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))) * scale
        gs.append(np.exp(-2j * np.pi * np.outer(np.arange(M), S) / M) @ c)
    v = volume(A1, M, gs)
    cnt += 1
    worst = max(worst, v / v0)
print("  cases", cnt, " largest vol K(g)/vol K_0 =", worst, " (must be <= 1)")
# control: with 0 in S (a constant term) the inequality must fail
gs = [np.full(5, .1 + 0j)] * 4
print("  control with a constant term (0 in S):", volume(np.array([1]), 5, gs) / volume(np.array([1]), 5, [np.zeros(5, complex)] * 4))
