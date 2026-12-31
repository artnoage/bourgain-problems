#!/usr/bin/env python3
"""Audit 1 of Part 9: Step 1 of 34.6 with weights, locally at one lattice point and for larger m.

Example system of Proposition 48.1 (constant U_j = u, W_j = w).  For one i we minimise the length from g_i - s_- v_{i-1} to g_i + s_+ v_i (s_+- z-length
about 25 L_1, chosen such that the end points are lattice points of the same kind), i.e. the sum of two consecutive terms of the chain, with P_{i-1}
and P_i differing by O(2^-m).  The minimiser must pass near g_i:  xi = X(z=z(g_i)) - g_i should be an interior point of G = {|y| <= 1/10, |e| <= r_e},
and it should tend to 0 with 2^-m.  Printed: |y(xi)|_oo, |e(xi)|_oo; the predicted order 2^-m.   Numerical illustration, not a proof."""
import sys, time
import numpy as np
from chain_min import setup, minimise, length, theta

def corner(m, i, u, w, cw, hh, turns):
    k, ck, E, A, B, V = setup(m, u, w, cw)
    v = [np.array([2.0**-q for q in range(m + 1)] + theta((i + s)/2**m, m)) for s in (-1, 0)]
    zl = 2*np.pi*turns; n = int(round(zl/hh)); z = np.arange(-n, n + 1)*zl/n
    X = np.where(z[:, None] < 0, z[:, None]*v[0], z[:, None]*v[1]); fixed = np.zeros(2*n + 1, bool); fixed[[0, -1]] = True
    Xm, F, it, res = minimise(X, V, ck, fixed); xi = Xm[n]
    dev = np.abs((Xm - X)).max(1)
    return np.abs(xi[m+1:2*m+2]).max(), np.abs(E @ xi).max(), it, res, dev[1:n//3].max(), Xm, V, ck, E, F, n, z

if __name__ == "__main__":
    u, w = float(sys.argv[1]), float(sys.argv[2]); Cgrow = float(sys.argv[3])
    for m in [int(x) for x in sys.argv[4].split(",")]:
        cw = np.minimum(1.0 + (Cgrow - 1)*np.arange(m + 2)/4, Cgrow)                      # 1, ..., C
        N = 2**(m - 1); rng = np.random.default_rng(m); out = []
        t0 = time.time()
        for i in sorted(set([1, N, N//2, N//2 + 1] + list(rng.integers(1, N + 1, 6)))):
            if not 1 <= i <= N: continue
            r = corner(m, i, u, w, cw, 0.12, max(8, int(round(25*w**-.5/(2*np.pi))))); out.append((i,) + r[:5])
        o = np.array(out)
        print(f"m={m} u={u} w={w} weights {np.round(cw, 2).tolist()}: over i in {o[:, 0].astype(int).tolist()}: max |y(xi)|_oo = {o[:, 1].max():.4f} (x 2^m = {o[:, 1].max()*2**m:.2f}), max |e(xi)|_oo = {o[:, 2].max():.5f}; r_e = {(w/u)**.25:.3f}; gradient {o[:, 4].max():.0e}, {time.time()-t0:.0f}s", flush=True)
