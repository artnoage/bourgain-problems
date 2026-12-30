#!/usr/bin/env python3
"""Control of the remark 4.7 of AUDIT-COTYPE-STRIPS.md: random gluing of strands (1-Lipschitz maps of [0,L]xC onto equal-path graphs)
does not reduce Theorem H to Theorem 1.3 of arXiv:2612.21110v1.
C = {-1,1}^k1, d = r_k = 2^-k (k = first different coordinate), T_k = (pi/2) k1 r_k, m_k(t) = sin(2 pi t/T_k)/2.
y = vertical current (p_t - q_t) dt, p_t, q_t = product measures with the means m_k(t), -m_k(t).
Lower bound in F([0,L]xC): <f,y>/L with the explicit 1-Lipschitz f.  Upper bound after gluing:
(1/L) int (|p_t-p'_t|_1 + |q_t-q'_t|_1) dt, where the means are frozen between two gluing times of the level k."""
import numpy as np

rng = np.random.default_rng(1)

def prod(m):
    p = np.ones(1)
    for x in m: p = np.concatenate([p*(1+x)/2, p*(1-x)/2])
    return p

for k1 in (2, 4, 8, 12, 16):
    r = 2.**-np.arange(1, k1+1); T = np.pi/2*k1*r; L = T[0]*4
    x = rng.random(k1)*r                                             # the shifts
    ts = rng.random(300 if k1 < 16 else 60)*L
    low = up = 0.
    for t in ts:
        m = .5*np.sin(2*np.pi*t/T)
        low += np.sum(np.sin(2*np.pi*t/T)*2*m)/k1                    # sum_c d_t f (p-q)
        t0 = np.maximum(0, x+np.floor((t-x)/r)*r)                    # last gluing time of the level k (or 0)
        up += 2*np.abs(prod(m)-prod(.5*np.sin(2*np.pi*t0/T))).sum()  # p and q give the same number by symmetry
    low /= len(ts); up /= len(ts)
    print("k1 = %2d: ||y||/L >= %.3f,  ||Phi_x y||/L <= %.3f = %.2f k1^(-1/2)" % (k1, low, up, up*k1**.5))
