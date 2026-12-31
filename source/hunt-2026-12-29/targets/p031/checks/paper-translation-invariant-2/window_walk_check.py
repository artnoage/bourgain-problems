"""Independent check of window_walk.cpp for small W, directly from the definition (functions on Z as Python callables, no bit tricks)."""
from itertools import product
import sys
def cosets(W, lo, hi):
    """points in [lo,hi) and residue classes with modulus < W"""
    return [("p", a, 0) for a in range(lo, hi)] + [("r", r, q) for q in range(1, W) for r in range(q)]
def val(D, j): return 0 if D is None else int(j == D[1]) if D[0] == "p" else int(j % D[2] == D[1])
def run(L, W):
    C = [None] + cosets(W, 0, W); pats = set(); ds = []
    for tup in product(C, repeat=L):
        for sg in product((1, -1), repeat=L):
            v = tuple(sum(s*val(D, j) for s, D in zip(sg, tup)) for j in range(W))
            if all(x in (0, 1) for x in v): pats.add(v); ds.append((tuple(sorted(zip(sg, map(str, tup)))), sg, tup, v))
    best = 0; seen_d = set()
    for key, sg, tup, v in ds:
        if key in seen_d: continue
        seen_d.add(key); per = 1
        for D in tup:
            if D and D[0] == "r": a, b = per, D[2]; g = a; h = b
            else: continue
            while h: g, h = h, g % h
            per = a*b//g
        F = {}; state = lambda t: t if t < W else W + (t-W) % per
        st = [(0, v)]; seen = {(0, v)}
        while st:
            t, p = st.pop()
            if t not in F: F[t] = [sum(s*val(D, t+x) for s, D in zip(sg, tup)) for x in range(W)]
            best = max(best, sum(a != b for a, b in zip(p, F[t]))); t2 = state(t+1)
            for b in (0, 1):
                p2 = p[1:]+(b,)
                if p2 in pats and (t2, p2) not in seen: seen.add((t2, p2)); st.append((t2, p2))
    return len(pats), best
for L, W in [(1, 4), (1, 6), (1, 9), (1, 12), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9)]:
    print("L=%d W=%2d: %d patterns, z(W) = %d" % ((L, W)+run(L, W)), flush=True)
