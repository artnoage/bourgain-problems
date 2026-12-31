"""Numerical evidence only (double precision):
(1) Lemma 5(b): max over x, rho of #{v: |I_v| in [t/2,2t], dist(x,point) <= rho}*(t/rho)^delta for the intervals I_v, for the
    reversed words (points x_v) and for the orbit points w_v;
(2) count of 5.3: max over windows of length rho of #{a: u_a in window}/(N*rho^s);
(3) Lemma 1: |mean of e^{if}| for f=R*s^j, y_* in the limit set, against R^{-delta/j} (upper limit for eps_F)."""
import numpy as np
from schottky import *

rng = np.random.default_rng(3)


def fl(M):
    return tuple(float(x) for x in M)


class FloatWords:
    def __init__(self, G):
        self.G = G
        self.n = G.n
        self.g = np.array([fl(m) for m in G.g])
        self.lo = np.array([float(a) for a, b in G.I])
        self.hi = np.array([float(b) for a, b in G.I])
        self.barr = np.array([G.bar(a) for a in range(G.n)])

    def all(self, tmin):
        """all words with |I_w| >= tmin: matrices, last letter, first letter, length of the interval, parent length"""
        g = self.g
        M = g.copy(); last = np.arange(self.n); first = last.copy()
        out = []
        # interval of w=w'c: gamma_{w'}(I_c); carry the matrix of w' and the last letter
        P = np.tile(np.array([1., 0, 0, 1]), (self.n, 1))
        par = np.full(self.n, np.inf)
        while len(P):
            lo, hi = self.lo[last], self.hi[last]
            a = (P[:, 0]*lo+P[:, 1])/(P[:, 2]*lo+P[:, 3])
            b = (P[:, 0]*hi+P[:, 1])/(P[:, 2]*hi+P[:, 3])
            det = P[:, 0]*P[:, 3]-P[:, 1]*P[:, 2]
            ln = det*(hi-lo)/((P[:, 2]*lo+P[:, 3])*(P[:, 2]*hi+P[:, 3]))
            k = ln >= tmin
            P, last, first, ln, a, b, par = P[k], last[k], first[k], ln[k], a[k], b[k], par[k]
            if not len(P):
                break
            Q = np.stack([P[:, 0]*g[last, 0]+P[:, 1]*g[last, 2], P[:, 0]*g[last, 1]+P[:, 1]*g[last, 3],
                          P[:, 2]*g[last, 0]+P[:, 3]*g[last, 2], P[:, 2]*g[last, 1]+P[:, 3]*g[last, 3]], axis=1)
            Q /= np.sqrt(np.abs(Q[:, 0]*Q[:, 3]-Q[:, 1]*Q[:, 2]))[:, None]
            out.append((Q, first, last, ln, a, b, par))
            NP, NL, NF, NR = [], [], [], []
            for e in range(self.n):
                m = last != self.barr[e]
                NP.append(Q[m]); NL.append(np.full(m.sum(), e)); NF.append(first[m]); NR.append(ln[m])
            P, last, first, par = np.concatenate(NP), np.concatenate(NL), np.concatenate(NF), np.concatenate(NR)
        return [np.concatenate([o[i] for o in out]) for i in range(7)]


def maxcount(p, t, delta, yy=None):
    best = 0
    p = np.sort(p)
    for j in range(0, 40):
        rho = t*2.0**j
        if rho > 1:
            break
        i = np.searchsorted(p, p+2*rho, side="right")-np.arange(len(p))
        best = max(best, i.max()*(t/rho)**delta)
    return best


for which in range(3):
    G = example(which)
    W = FloatWords(G)
    tmin = 1e-7 if which != 2 else 3e-6
    Q, first, last, ln, a, b, par = W.all(tmin)
    ts = np.logspace(-2, np.log10(tmin*2.5), 6)
    N = np.array([(ln >= t).sum() for t in ts])
    delta = np.polyfit(np.log(1/ts[1:]), np.log(N[1:]), 1)[0]
    print("\ngroup", which, "words", len(ln), "delta ~ %.3f" % delta)
    o = (0.3, 9.0)
    for t in ts:
        k = (ln >= t/2) & (ln <= 2*t)
        q = Q[k]
        mid = (a[k]+b[k])/2
        xv = -q[:, 3]/q[:, 2]                      # pole, in I of the reversed word
        # w_v = gamma_v^{-1}(o)
        A, B, C, D = q[:, 3], -q[:, 1], -q[:, 2], q[:, 0]
        den = (C*o[0]+D)**2+(C*o[1])**2
        re = ((A*o[0]+B)*(C*o[0]+D)+A*C*o[1]**2)/den
        im = o[1]/den
        print("  t=%.1e N=%6d N*t^delta=%.2f | max count*(t/rho)^delta: I_v %.2f  x_v %.2f  Re w_v %.2f | Im w_v/|I_v| in [%.2f,%.2f]"
              % (t, k.sum(), k.sum()*t**delta, maxcount(mid, t, delta), maxcount(xv, t, delta), maxcount(re, t, delta),
                 (im/ln[k]).min(), (im/ln[k]).max()))
    # (2) windows of u_a = log(X gamma_a'(y0))
    bl = 1
    y0 = W.lo[bl]+0.37*(W.hi[bl]-W.lo[bl])
    m = last != W.barr[bl]
    u = -2*np.log(np.abs(Q[m][:, 2]*y0+Q[m][:, 3]))
    for X in (1e3, 1e4, 1e5):
        v = np.sort(u[(u+np.log(X) > 0) & (u+np.log(X) < 2)]+np.log(X))
        if len(v) < 30:
            continue
        s = []
        for rho in (0.3, 0.1, 0.03, 0.01, 0.003):
            c = (np.searchsorted(v, v+rho, side="right")-np.arange(len(v))).max()
            s.append("%.3g:%.3f" % (rho, c/len(v)))
        print("  X=%.0e N=%d  largest fraction of the u_a in a window of length rho: %s" % (X, len(v), " ".join(s)))
    # (3) Lemma 1 on Z(tau), tau=3*tmin, weights by |I|^delta (approximation of mu)
    tau = 3*tmin
    k = (ln <= tau) & (par > tau)
    pts = (a[k]+b[k])/2
    wt = ln[k]**delta
    f0 = first[k] == 0
    p, w = pts[f0], wt[f0]/wt[f0].sum()
    h = W.hi[0]-W.lo[0]
    y = p[len(p)//3]
    s = (p-y)/h
    for j in (1, 2, 3, 5):
        r = []
        for R in (1e1, 1e2, 1e3, 1e4):
            vals = [abs((w*np.exp(1j*R*c*s**j)).sum()) for c in rng.uniform(1, 2, 200)]
            r.append("%.0e: %.3f (R^-d/j=%.3f)" % (R, max(vals), R**(-delta/j)))
        print("  f=R s^%d  max|mean|: %s" % (j, "  ".join(r)))
