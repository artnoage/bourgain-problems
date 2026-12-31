#!/usr/bin/env python3
"""The complete chain of Section 4.4 of my report in the infinite group Z (floating point).  Own program of the first auditor.
For T in Z: greedy Y, rho, E, L, n, Q_beta;  R_K = mean of Q_{beta_K}(.-t) over T_0,  R_k(u) = sum_y R_{k+1}(y) Q_{beta_k}(u-2y);
Delta_k = max over x in m_k T_0 of D(Q_{beta_k}(.-x)||R_k).  Checked for every k:
   Delta_k <= Delta_{k+1} + 2 log2 beta_k m_k + (8/3) n(beta_{k+1}),   and   log|MT_0| <= Delta_0 + H(Q_2) <= (41/3)a + log2 + 16 log2 M.
"""
import math, random
import numpy as np
theta = 1 + 2 * sum(2.0 ** (-k * k) for k in range(1, 30))
rng = random.Random(11)

def run(T, Kmax):
    T0 = sorted({0} | set(T) | {-t for t in T}); tmax = max(abs(t) for t in T0)
    H = 60 * tmax + 200; size = 2 * H + 1                      # window [-H,H] for rho
    f = np.zeros(size); f[H] = 1.0; m = 0
    while True:
        c = [t for t in T if f[H + t] < 0.5 * f[H] * (1 - 1e-12)]
        if not c: break
        t = rng.choice(c); g = f.copy()
        for k in range(1, 25):
            s = k * abs(t)
            if s >= size: break
            g[s:] += 2.0 ** (-k * k) * f[:-s]; g[:-s] += 2.0 ** (-k * k) * f[s:]
        f = g; m += 1
    rho = f / f[H]; a = m * math.log(theta) - math.log(f[H])
    pos = rho > 1e-120; E = np.where(pos, -np.log(np.where(pos, rho, 1)), np.inf)
    # radius of the window on which rho is used
    rad = min(H, int(max(abs(i - H) for i in np.where(rho > 1e-60)[0])) if m else 0)
    E = E[H - rad:H + rad + 1]
    L = lambda b: math.log(np.exp(-b * E[np.isfinite(E)]).sum())
    def Q(b):
        q = np.where(np.isfinite(E), np.exp(-b * np.where(np.isfinite(E), E, 0)), 0.0); return q / q.sum()
    def n(b):
        q = Q(b); s = np.isfinite(E); return b * float((q[s] * E[s]).sum())
    out = []
    for K in range(1, Kmax + 1):
        M = 2 ** K; beta = [2 * 1.5 ** k for k in range(K + 1)]
        W = 2 * M * tmax + 6 * rad                            # window for R_k
        q = Q(beta[K]); R = np.zeros(2 * W + 1)
        for t in T0: R[W + t - rad:W + t + rad + 1] += q / len(T0)
        def sums(mm):
            S = {0}
            for _ in range(mm): S = {x + t for x in S for t in T0}
            return sorted(S)
        def Delta(k, R):
            q = Q(beta[k]); s = q > 1e-40; best = 0.0; xs = sums(2 ** (K - k))
            for x in xs:
                r = R[W + x - rad:W + x + rad + 1]
                assert (r[s] > 0).all(); best = max(best, float((q[s] * np.log(q[s] / r[s])).sum()))
            return best, len(xs)
        D, _ = Delta(K, R); assert D <= math.log(len(T0)) + 1e-9 and len(T0) <= 2 * math.exp(a)
        slack = 9e9
        for k in range(K - 1, -1, -1):
            q = Q(beta[k]); R2 = np.zeros(2 * W + 1)
            for i in np.where(R > 1e-200)[0]:
                c = 2 * (i - W) + W
                lo, hi = c - rad, c + rad + 1
                if lo >= 0 and hi <= 2 * W + 1: R2[lo:hi] += R[i] * q
            R = R2; D2, N = Delta(k, R)
            slack = min(slack, D + 2 * math.log(2) * beta[k] * 2 ** (K - k) + 8 / 3 * n(beta[k + 1]) - D2); D = D2
        q = Q(2); HQ = -float((q[q > 0] * np.log(q[q > 0])).sum())
        assert abs(HQ - L(2) - n(2)) < 1e-9
        bound = 41 / 3 * a + math.log(2) + 16 * math.log(2) * M
        assert slack > 0 and math.log(N) <= D + HQ + 1e-9 and D + HQ <= bound
        out.append((M, round(math.log(N), 2), round(D + HQ, 2), round(bound, 1), round(slack, 2)))
    print("T =", T, " m = %d, a = %.3f;  (M, log|MT_0|, Delta_0+H(Q_2), bound, smallest slack in one step):" % (m, a), out)

run([1], 6); run([1, 2, 3], 5); run([1, 3], 5); run([2, 5, 7], 5); run([1, 2, 4, 8, 16], 4); run([3, 4, 9, 11, 14], 4)
