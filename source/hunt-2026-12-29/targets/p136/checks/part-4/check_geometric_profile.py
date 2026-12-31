#!/usr/bin/env python3
"""Sanity check (no part of a proof) for Lemma 21.3 of NOTE-PART-4-3.md, for critical k.
J_n = B^{-|n|} for |n| <= L (symmetric case) or 0 <= n <= L (one-sided case), r = c1*B^{-L}.
Enumerates all k in R_6 (three plus, three minus indices, no cancellation) with |indices| <= R and
0 < |k.J^L| <= 12*r, and prints
  min mu  = minimum of (1/L) sum_i min(|q_i|, L) over the six indices q_i
            (one-sided case: negative indices count as L).
            Pi(k) is comparable with B^{-mu*L/2} = r^{mu/2}. Lemma 21.3 says, up to O(1/L):
            mu >= 4 if B^{-y}+B^{-z} != 1 for all y,z >= 1;  mu >= 18/5 for every B;  mu = 6 in the one-sided case.
            (The constant in O(1/L) is large for B near 1, for instance for the plastic number B=1.3247.)
  min number of tail indices = minimal number of indices q with |q| >= L-l (or q < 0 in the one-sided case)."""
import sys, math, itertools
from collections import defaultdict

def run(B, L, R, one_sided=False, c1=1.0, l=None):
    lo = -R
    idx = range(lo, R+1)
    J = {n: ((B**(-abs(n))) if abs(n) <= L and (n >= 0 or not one_sided) else 0.0) for n in idx}
    groups = defaultdict(list)
    for t in itertools.combinations_with_replacement(idx, 3):
        groups[(sum(t), sum(x*x for x in t))].append(t)
    r = c1*B**(-L)
    best_mu, best_cnt, arg_mu, arg_cnt, ncrit = 9, 9, None, None, 0
    m_min = 10**9
    for g in groups.values():
        if len(g) < 2: continue
        for i in range(len(g)):
            si = set(g[i]); Ji = sum(J[x] for x in g[i])
            for j in range(i+1, len(g)):
                if si & set(g[j]): continue
                S = Ji - sum(J[x] for x in g[j])
                if abs(S) < 1e-13: continue
                if abs(S) <= 12*r:
                    ncrit += 1
                    q = g[i]+g[j]
                    mu = sum(min(abs(x), L) for x in q)/L
                    if one_sided:
                        mu = sum((min(abs(x), L) if x >= 0 else L) for x in q)/L
                    if mu < best_mu: best_mu, arg_mu = mu, (g[i], g[j], S/r)
                    if l is not None:
                        cnt = sum(1 for x in q if (abs(x) >= L-l or (one_sided and x < 0)))
                        if cnt < best_cnt: best_cnt, arg_cnt = cnt, (g[i], g[j], S/r)
    print(f"B={B:.6f} L={L} R={R} one_sided={one_sided}: critical={ncrit} min mu={best_mu:.3f} at {arg_mu}; min number of tail indices (l={l}) = {best_cnt} at {arg_cnt}")

if __name__ == "__main__":
    phi = (1+5**.5)/2
    plast = 1.324717957244746
    for B, l in [(math.pi, 4), (4.0, 3), (3.3, 4), (2.0, 4), (phi, 7), (math.exp(0.9), 5), (plast, 12)]:
        for L in (14, 20):
            run(B, L, int(1.6*L), False, 1.0, l)
    for B, l in [(math.pi, 4), (math.exp(0.9), 5)]:
        for L in (14, 20):
            run(B, L, int(1.6*L), True, 1.0, l)
