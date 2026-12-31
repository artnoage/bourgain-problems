# Numerical test of Lemma 5.2: exact algebra for ad_F^r G in a frame, sup of D_i[.]^nu on a grid of the domain.
import random, itertools, sys
import numpy as np
from math import comb, factorial
from collections import defaultdict
rng = random.Random(4)
def br(n): return 1+abs(n)
class Fr: pass
def mulmono(fr, a, b):
    """product of J^m u^k and J^m' u^k' -> dict"""
    (k, m), (k2, m2) = a, b
    facs = []
    for n in range(fr.d):
        c = (abs(k[n])+abs(k2[n])-abs(k[n]+k2[n]))//2
        facs.append([(m[n]+m2[n]+j, comb(c, j)*fr.xi[n]**(c-j)) for j in range(c+1)] if fr.inner[n] else [(m[n]+m2[n]+c, 1.0)])
    kk = tuple(x+y for x, y in zip(k, k2))
    out = {}
    for t in itertools.product(*facs):
        w = 1.0
        for x in t: w *= x[1]
        if w: out[(kk, tuple(x[0] for x in t))] = w
    return out
def bracket(fr, P, F):
    """{P,F} divided by i (real coefficients)"""
    out = defaultdict(float)
    for a, v in P.items():
        for b, w in F.items():
            (k, m), (k2, m2) = a, b
            for n in range(fr.d):
                c = m[n]*k2[n]-m2[n]*k[n]
                if c:
                    # i c J^{m+m'-1} u^k u^k'
                    aa = (k, tuple(x-(1 if j == n else 0) for j, x in enumerate(m))) if m[n] else a
                    bb = b if m[n] else (k2, tuple(x-(1 if j == n else 0) for j, x in enumerate(m2)))
                    for key, z in mulmono(fr, aa, bb).items(): out[key] += c*v*w*z
                if k[n]*k2[n] < 0:
                    # {u^k,u^k'} = +- i k k' I^{c-1} u^{k+k'} ; sign: k>0,k'<0: i k k'; k<0,k'>0: -i k k'
                    s = (1 if k[n] > 0 else -1)*k[n]*k2[n]
                    aa = (tuple(x-(np.sign(x) if j == n else 0) for j, x in enumerate(k)), m)
                    bb = (tuple(x-(np.sign(x) if j == n else 0) for j, x in enumerate(k2)), m2)
                    aa = (tuple(int(x) for x in aa[0]), m); bb = (tuple(int(x) for x in bb[0]), m2)
                    for key, z in mulmono(fr, aa, bb).items(): out[key] += s*v*w*z
    return {k: v for k, v in out.items() if v != 0}
def w_t(fr, nu, k, m): return br(fr.modes[nu]) if (k[nu], m[nu]) == (0, 1) else 1
def w_tt(fr, nu, k, m): return br(fr.modes[nu]) if k[nu] != 0 or (k[nu], m[nu]) == (0, 1) else 1
def Dmaj(fr, P, weight, nu, Y):
    """D_i [P]^nu at the points Y (array npts x d)"""
    if not P: return np.zeros(len(Y))
    S = np.array([[abs(k[n])+2*m[n] for n in range(fr.d)] for (k, m) in P])
    c = np.array([abs(v)*weight(fr, nu, k, m)*np.prod([fr.eps[n]**m[n] for n in range(fr.d)]) for (k, m), v in P.items()])
    res = np.zeros(len(Y))
    logY = np.log(Y)
    mon = np.exp(logY @ S.T)
    for n in range(fr.d):
        res += (mon*(S[:, n]*c)[None, :]).sum(1)*fr.R[n]/Y[:, n]
    return res
def points(fr, delta, npts):
    """points of the domain Y^delta : mostly on the face sum y/R = 1-delta"""
    base = np.array([fr.zeta[n]/fr.R[n] if fr.inner[n] else 1e-9 for n in range(fr.d)])
    tot = 1-delta-base.sum()
    W = np.random.default_rng(1).dirichlet([0.6]*fr.d, npts)
    W = np.vstack([W, np.eye(fr.d), np.ones((1, fr.d))/fr.d])
    return (base+tot*W)*fr.R
worstb = worstl = 0; cnt = 0
for trial in range(400):
    fr = Fr(); d = fr.d = rng.choice([1, 2, 2, 3]); fr.modes = rng.sample([0, 1, -1, 2, 7, 40], d)
    fr.inner = [rng.random() < .6 for _ in range(d)]
    fr.R = np.array([rng.choice([1.0, .5, .1, .03]) for _ in range(d)])
    fr.zeta = np.array([fr.R[n]*rng.choice([.01, .1, .2])/d for n in range(d)])
    fr.xi = [fr.zeta[n]**2/(4*br(fr.modes[n]))*rng.choice([0, .5, 1]) if fr.inner[n] else 0.0 for n in range(d)]
    fr.eps = [rng.choice([.25, .05, .01]) if fr.inner[n] else 1.0 for n in range(d)]
    def rnd(maxk, nm):
        out = {}
        for _ in range(nm):
            k = tuple(rng.randint(-maxk, maxk) for _ in range(d)); m = tuple(rng.choice([0, 0, 1, 2]) for _ in range(d))
            if all(x == 0 for x in k) and all(x == 0 for x in m): continue
            sc = np.prod([fr.R[n]**(abs(k[n])+2*m[n])*fr.eps[n]**m[n] for n in range(d)])
            out[(k, m)] = rng.choice([-1, 1])*rng.random()/sc
        return out
    F = rnd(2, rng.randint(1, 2)); G = rnd(2, rng.randint(1, 2))
    if not F or not G: continue
    dp = rng.choice([0, .1, .25]); de = rng.choice([.05, .1, .25])
    Pbig = points(fr, dp, 1500)
    nF = max(Dmaj(fr, F, w_tt, nu, Pbig).max() for nu in range(d))
    nG = max(Dmaj(fr, G, w_t, nu, Pbig).max() for nu in range(d))
    pref = max(1/(fr.eps[n]*fr.R[n]**2) for n in range(d))
    chi = de/4*rng.choice([1, 1, .3])
    F = {k: v*chi/(pref*nF) for k, v in F.items()}
    Psm = points(fr, dp+de, 400)
    H = bracket(fr, G, F)
    nH = max(Dmaj(fr, H, w_t, nu, Psm).max() for nu in range(d))
    worstb = max(worstb, nH/(2*chi/de*nG))
    ad = [G, H]
    rmax = 6 if d == 1 else (5 if d == 2 else 4)
    for r in range(2, rmax+1):
        ad.append(bracket(fr, ad[-1], F))
        if len(ad[-1]) > 3000: break
    tot = 0
    for nu in range(d):
        s = sum(Dmaj(fr, A, w_t, nu, Psm)/factorial(r) for r, A in enumerate(ad))
        tot = max(tot, s.max())
    worstl = max(worstl, tot/((1+4*chi/de)*nG)); cnt += 1
print("Lemma 5.2: trials", cnt, " max quotient bracket:", worstb, " max quotient Lie series (|t|=1, all absolute values):", worstl)
