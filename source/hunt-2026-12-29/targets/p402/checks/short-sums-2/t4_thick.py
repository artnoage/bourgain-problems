"""Numerical evidence only: a thicker group (discs almost touching). Window counts of 5.3, decay in Lemma 1, sums of
Corollaries 1 and 2 on a fine grid of T (search for exceptional T)."""
import numpy as np
from fractions import Fraction as F
from schottky import Schottky
from t3_counts import FloatWords, maxcount

rng = np.random.default_rng(4)
G = Schottky([(-3, F(19, 20)), (-1, F(19, 20)), (1, F(19, 20)), (3, F(19, 20))], [(1, 0), (1, 0)])
W = FloatWords(G)
tmin = 2e-6
Q, first, last, ln, a, b, par = W.all(tmin)
ts = np.logspace(-2, np.log10(tmin*2), 8)
N = np.array([(ln >= t).sum() for t in ts])
delta = np.polyfit(np.log(1/ts[2:]), np.log(N[2:]), 1)[0]
print("thick group: words", len(ln), "delta ~ %.3f" % delta)
for t in ts[::2]:
    k = (ln >= t/2) & (ln <= 2*t)
    q = Q[k]
    print("  t=%.1e N=%6d N*t^delta=%.2f | max count*(t/rho)^delta: I_v %.2f  x_v %.2f" % (
        t, k.sum(), k.sum()*t**delta, maxcount((a[k]+b[k])/2, t, delta), maxcount(-q[:, 3]/q[:, 2], t, delta)))
bl = 1
y0 = W.lo[bl]+0.37*(W.hi[bl]-W.lo[bl])
m = last != W.barr[bl]
u = -2*np.log(np.abs(Q[m][:, 2]*y0+Q[m][:, 3]))
for X in (1e3, 1e4, 1e5):
    v = np.sort(u[(u+np.log(X) > 0) & (u+np.log(X) < 1)]+np.log(X))
    s = []
    for rho in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        c = (np.searchsorted(v, v+rho, side="right")-np.arange(len(v))).max()
        s.append("%.3g:%.4f" % (rho, c/len(v)))
    print("  X=%.0e N=%d  largest fraction of the u_a in a window of length rho: %s" % (X, len(v), " ".join(s)))
    w = np.ones(len(v))
    for kap in (1.0, 2/3, 0.5, 1/3):
        T0 = X**(1/kap)
        if T0 > 1e11:
            continue
        T = T0*(1+rng.random())+0.2*np.arange(20000)
        best = 0
        for i in range(0, len(T), 500):
            best = max(best, np.abs(np.exp(1j*np.outer(T[i:i+500], v)).sum(1)).max()/len(v))
        print("     kappa=%.3f T~%.1e  max over 20000 values of T (step 0.2) of |sum|/N = %.4f   random model %.4f" % (
            kap, T[0], best, np.sqrt(np.log(20000)/len(v))))
tau = 3*tmin
k = (ln <= tau) & (par > tau)
pts, wt, f0 = (a[k]+b[k])/2, ln[k]**delta, first[k] == 0
p, w = pts[f0], wt[f0]/wt[f0].sum()
h = W.hi[0]-W.lo[0]
y = p[len(p)//3]
s = (p-y)/h
print("  Lemma 1, number of points", len(p))
for j in (1, 2, 3, 5):
    r = []
    for R in (1e1, 1e2, 1e3, 1e4):
        vals = [abs((w*np.exp(1j*R*c*s**j)).sum()) for c in rng.uniform(1, 2, 200)]
        r.append("%.0e: %.3f (%.3f)" % (R, max(vals), R**(-delta/j)))
    print("  f=R s^%d  max|mean| (R^{-delta/j}): %s" % (j, "  ".join(r)))
