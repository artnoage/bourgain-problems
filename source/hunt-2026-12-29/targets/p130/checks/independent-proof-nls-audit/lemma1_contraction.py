"""Numerical test of (1.5): N(k*k') <= N(k) N(k') for the mixed norms O_{ii'}, R_i, with weights
W(m;xi) = sup over a family of decreasing profiles, as in (4.2), and of the shape count in Lemma 1(c).
Labels: Z = {0..J-1} x {+,-}; index xi in range(2J), bar = xi ^ 1, |xi| = xi//2 + 1."""
import numpy as np, itertools
rng = np.random.default_rng(1)
J = 3; Z = 2*J
lab = np.array([x//2+1 for x in range(Z)], float)
bar = np.array([x ^ 1 for x in range(Z)])

def profiles(rng):
    M2 = rng.uniform(2, 5); L = rng.uniform(0, M2-0.5)
    out = []
    for N in [1.0, 1.7, 2.4, np.inf]:
        rho = lab**(-M2) * (np.maximum(1, (lab/N)**L) if np.isfinite(N) else 1)
        for t in (0.0, 0.5): out.append(rho*lab**t)
    return np.array(out)               # out[4*...]; the largest one is N=1,t=.5

def norms(k, gam, prof):
    d = k.ndim; best = 0
    for i in range(d):
        # R_i
        km = np.moveaxis(k, i, 0)
        val = 0
        W = np.zeros((Z,)+(Z,)*(d-1))
        for ph in prof:
            w = np.ones((Z,)*(d-1))
            for a in range(d-1):
                sh = [1]*(d-1); sh[a] = Z; w = w*ph.reshape(sh)
            W = np.maximum(W, w[None]/ph.reshape((Z,)+(1,)*(d-1)))
        best = max(best, (W*km).reshape(Z, -1).sum(1).max())
        for i2 in range(d):
            if i2 == i: continue
            s = k.sum(axis=i2, keepdims=True).max(axis=i, keepdims=True)
            for a in range(d):
                if a in (i, i2): continue
                sh = [1]*d; sh[a] = Z; s = s*gam.reshape(sh)
            best = max(best, s.sum())
    return best

worst = 0
for trial in range(4000):
    prof = profiles(rng); gam = prof.max(axis=0)          # gamma = the largest profile, as j^3 rho_n
    d1, d2 = rng.integers(2, 5), rng.integers(2, 5)
    def rnd(d):
        k = rng.random((Z,)*d)**rng.integers(1, 12)
        k *= (rng.random((Z,)*d) < rng.choice([0.02, 0.1, 0.5, 1.0]))
        if rng.random() < .5:      # weight so that large labels dominate
            for a in range(d):
                sh = [1]*d; sh[a] = Z; k = k*(lab**rng.uniform(-3, 4)).reshape(sh)
        return k
    k1, k2 = rnd(d1), rnd(d2)
    e1, e2 = rng.integers(d1), rng.integers(d2)
    k2b = np.take(k2, bar, axis=e2)                       # entry zeta-bar in slot e2
    k3 = np.tensordot(k1, k2b, axes=([e1], [e2]))
    n1, n2, n3 = norms(k1, gam, prof), norms(k2, gam, prof), norms(k3, gam, prof)
    if n1*n2 > 0: worst = max(worst, n3/(n1*n2))
print("max of N(k*k')/(N(k)N(k')) over 4000 random pairs:", worst, "(must be <= 1)")

# shape count: sum over plane trees with l+1 vertices, slots and degrees, against (C/d^3)^l C/d^4
from math import comb, exp
from functools import lru_cache
def count(l, delta, dmax=400):
    # total = sum over shapes of 2 d*^2 e^{-delta (d*-2)}; bounded by  c_2(delta) * (sum over shapes prod e^{-(3delta/4)(d_h-2)})
    # generating function: vertex with c children: root sum_d comb(d,c) x^{d-2}, others d*comb(d-1,c) x^{d-2}
    x = exp(-0.75*delta)
    ds = np.arange(2, dmax)
    root = [sum(comb(int(d), c)*x**(d-2) for d in ds) for c in range(l+1)]
    oth  = [sum(int(d)*comb(int(d)-1, c)*x**(d-2) for d in ds) for c in range(l+1)]
    # number of forests: T_k = sum over trees (non-root vertex) with k vertices
    T = [0.0]*(l+1)
    def forests(c, k):        # ordered c-tuples of trees with k vertices in total
        if c == 0: return 1.0 if k == 0 else 0.0
        return sum(T[a]*forests(c-1, k-a) for a in range(1, k-c+2))
    for k in range(1, l+1):
        T[k] = sum(oth[c]*forests(c, k-1) for c in range(0, k))
    return sum(root[c]*forests(c, l) for c in range(1, l+1))
for delta in (1.0, 0.5, 0.25):
    r = [count(l, delta) for l in range(1, 9)]
    print("delta", delta, "l-th root of the shape sum * delta^3:", [round((v**(1/(i+1)))*delta**3, 2) for i, v in enumerate(r)])
