#!/usr/bin/env python3
"""Model test for item (e): the classification of Section 8 of RESULT.md on sets of caps with very many scales.

n = 3, d = 2, U = identity.  All positions, masses and comparisons are EXACT (Python integers).
A slab of scale r is the set of caps in a closed strip of half-width r; every r >= 2s is admissible here.
A set lies in a closed strip of half-width r iff its width is <= 2r, and the minimal width of a convex polygon is
attained by a strip with one side along an edge.  So the normals of the lines through two caps are enough directions.

Three waves F_1, F_2, F_3 with different sets of caps are classified at the same time (n = 3 indices i):
  comb      : c_k = sum_{l<=k} g^{-l} v_l, one branching per scale, M scales
  cantor    : binary Cantor type set, one binary branching per scale, 2^depth caps
  clusters  : clusters, the k-th of them of diameter g^{-k}
Checked: (8.1)-(8.4), the partition property, the number of blocks against 1 + n Y^2 a^{eps_B},
and the dependence of the number of blocks on the number of scales.
"""
import sys
from math import isqrt
from fractions import Fraction
import random


class Wave:
    def __init__(self, pts, mass):
        """pts: integer pairs (common denominator 2^L), mass: integers"""
        self.pts, self.mass = pts, mass
        self.N = len(pts)
        self.tot = sum(mass)
        dirs = {}
        for i in range(self.N):
            for j in range(i + 1, self.N):
                dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
                assert (dx, dy) != (0, 0)
                dirs[(i, j)] = (-dy, dx)
        self.dirs = []
        for D in dirs.values():
            pr = [D[0] * p[0] + D[1] * p[1] for p in pts]
            order = sorted(range(self.N), key=lambda k: pr[k])
            self.dirs.append((D[0] * D[0] + D[1] * D[1], [(pr[k], k) for k in order]))

    def heaviest(self, alive, r):
        """largest mass of the alive caps in a closed strip of half-width r (r integer, same unit), and the caps"""
        best, bset = -1, None
        for (D2, lst) in self.dirs:
            W = isqrt(4 * r * r * D2)          # |proj difference| <= 2 r |D|
            L = [(p, k) for (p, k) in lst if alive[k]]
            a, cur = 0, 0
            for b in range(len(L)):
                cur += self.mass[L[b][1]]
                while L[b][0] - L[a][0] > W:
                    cur -= self.mass[L[a][1]]
                    a += 1
                if cur > best:
                    best, bset = cur, [k for (_, k) in L[a:b + 1]]
        return best, bset


INF = 10 ** 9


def classify(w, scales, invbetas):
    """scales: list of integers r from the finest to the coarsest; invbetas[j-1] = 1/beta_j (integers)
    returns r_j(theta) as index into scales (INF = never) and the number of slabs used"""
    res, slabs = [], []
    for ib in invbetas:
        alive = [True] * w.N
        rj = [INF] * w.N
        used = []
        for si, r in enumerate(scales):
            while True:
                if not any(alive):
                    break
                m, S = w.heaviest(alive, r)
                if m * ib >= w.tot:            # mass >= beta_j
                    for k in S:
                        alive[k] = False
                        rj[k] = si
                    used.append((si, S))
                else:
                    break
        assert len(used) <= ib
        res.append(rj)
        slabs.append(used)
    return res, slabs


def blocks(waves, rjs, nsc, inv_eps, Y):
    """greedy blocks; inv_eps = alpha^{eps_B} (integer)"""
    def change(i, a, b):                       # mass of Ch_{i,[a..b]}
        w = waves[i]
        return sum(w.mass[k] for k in range(w.N) if any(a < rjs[i][j][k] <= b for j in range(Y)))
    out, a = [], 0
    while a < nsc:
        b = a
        while b + 1 < nsc and all(change(i, a, b + 1) * inv_eps <= waves[i].tot for i in range(len(waves))):
            b += 1
        out.append((a, b))
        a = b + 1
    return out, change


def comb(M, g, seed):
    rnd = random.Random(seed)
    pts, x, y = [], 0, 0
    for k in range(1, M + 1):
        vx, vy = rnd.randint(-7, 7), rnd.randint(-7, 7)
        if vx == vy == 0:
            vx = 5
        x += vx * g ** (M - k)
        y += vy * g ** (M - k)
        pts.append((x, y))
    return list(dict.fromkeys(pts)), M


def cantor(depth, g, seed, total_exp):
    rnd = random.Random(seed)
    vs = [(rnd.randint(1, 7), rnd.randint(-7, 7)) for _ in range(depth)]
    pts = [(0, 0)]
    for k in range(depth):
        f = g ** (depth - 1 - k)
        pts = [(p[0] + e * vs[k][0] * f, p[1] + e * vs[k][1] * f) for p in pts for e in (0, 1)]
    return list(dict.fromkeys(pts))


def clusters(K, per, g, seed):
    """K clusters, cluster k has diameter about g^{-k}"""
    rnd = random.Random(seed)
    pts = []
    for k in range(1, K + 1):
        cx, cy = rnd.randint(-10 ** 4, 10 ** 4) * g ** K, rnd.randint(-10 ** 4, 10 ** 4) * g ** K
        for _ in range(per):
            pts.append((cx + rnd.randint(-50, 50) * g ** (K - k), cy + rnd.randint(-50, 50) * g ** (K - k)))
    return list(dict.fromkeys(pts))


def scale_to(pts, L):
    """rescale so that the diameter is comparable to 2^L (exact, multiplication by a power of 2)"""
    m = max(max(abs(p[0]), abs(p[1])) for p in pts)
    e = L - m.bit_length()
    assert e >= 0
    return [(p[0] << e, p[1] << e) for p in pts]


def min_sep(pts):
    return min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for i, p in enumerate(pts) for q in pts[:i])


def run(M, g, inv_eta, Y, inv_eps, depth, seed=1):
    P1, _ = comb(M, g, seed)
    P2 = cantor(depth, g ** max(1, M // depth), seed + 1, None)
    P3 = clusters(M // 8, 6, g ** 8, seed + 2)
    L = 12 + max(max(max(abs(a), abs(b)) for a, b in P).bit_length() for P in (P1, P2, P3))
    P1, P2, P3 = (scale_to(P, L) for P in (P1, P2, P3))
    sep2 = min(min_sep(P) for P in (P1, P2, P3))
    s2 = isqrt(sep2) // 2                      # separation >= 2 s
    # dyadic scales from 2s to the unit 2^{L+2}
    lo = max(0, (2 * s2).bit_length())
    scales = [1 << e for e in range(lo, L + 3)]
    rnd = random.Random(seed + 5)
    waves = [Wave(P1, [1] * len(P1)), Wave(P2, [rnd.randint(1, 9) for _ in P2]), Wave(P3, [1] * len(P3))]
    invb = [inv_eta ** j for j in range(1, Y + 1)]
    rjs, used = [], []
    for w in waves:
        a, b = classify(w, scales, invb)
        rjs.append(a)
        used.append(b)
    B, change = blocks(waves, rjs, len(scales), inv_eps, Y)
    bound = 1 + 3 * Y * Y * inv_eps
    assert len(B) <= bound
    # (8.1), (8.3): independent check in every block and for every group
    for i, w in enumerate(waves):
        for (a, b) in B:
            assert a == b or change(i, a, b) * inv_eps <= w.tot
            Ch = [k for k in range(w.N) if any(a < rjs[i][j][k] <= b for j in range(Y))]
            rest = [k for k in range(w.N) if k not in set(Ch)]
            group = {}
            for k in rest:
                jj = next((j for j in range(Y) if rjs[i][j][k] <= a), None)
                for j in range(Y):
                    assert rjs[i][j][k] <= a or rjs[i][j][k] > b
                group.setdefault(jj, []).append(k)
            for jj, ks in group.items():
                al = [False] * w.N
                for k in ks:
                    al[k] = True
                m, _ = w.heaviest(al, scales[b])
                jeff = Y if jj is None else jj          # group j=jj+1: mass <= beta_{j-1}
                assert m * inv_eta ** jeff <= w.tot
                if jj is not None:                      # (8.4)
                    pieces = [S for (si, S) in used[i][jj] if si <= a]
                    assert len(pieces) <= inv_eta ** (jj + 1)
                    cover = set(k for S in pieces for k in S)
                    assert set(ks) <= cover
                    assert sum(len(S) for S in pieces) == len(cover)
    distinct = [len(set(x for rj in rjs[i] for x in rj if x != INF)) for i in range(3)]
    print(f"M={M:4d} g={g} caps={[w.N for w in waves]} dyadic scales={len(scales):5d} a^eta={inv_eta} Y={Y} "
          f"a^epsB={inv_eps}: blocks={len(B):3d} (bound {bound}), scales with a change per wave={distinct}")
    sys.stdout.flush()


if __name__ == "__main__":
    for inv_eps in (2, 4, 8):
        for M in (16, 32, 48, 64):
            run(M, 8, 2, 5, inv_eps, 5)
