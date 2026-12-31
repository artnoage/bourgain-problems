#!/usr/bin/env python3
"""Checks of Lemma S.1 (all n up to a large index) and of Lemma S.3 / (S.12) with the constant from its proof."""
import random, math
from mpmath import mp, mpf, log, exp, floor, ceil, power
mp.dps = 80
random.seed(7)
LN2 = log(mpf(2))
M0 = mpf(10)**15

# ---------- Lemma S.1 : convex piecewise linear L, L(0)=0, slopes nondecreasing between M0 and C*(1+t)^a
def make(a, Cs, tmax, npts):
    ts = sorted(random.uniform(0, 1)**3*tmax for _ in range(npts))
    pts = [mpf(0)] + [mpf(t) for t in ts]
    slopes = []; s = M0
    for t in pts:
        ub = Cs*(1+t)**a
        s = max(s, min(ub, s + (ub-s)*mpf(random.random())**random.choice([1, 4, 20]))) if ub > s else s
        slopes.append(s)
    vals = [mpf(0)]
    for i in range(1, len(pts)): vals.append(vals[-1] + slopes[i-1]*(pts[i]-pts[i-1]))
    return pts, slopes, vals
def Linv(L, y):
    pts, slopes, vals = L
    lo, hi = 0, len(pts)-1
    while lo < hi:
        mid = (lo+hi+1)//2
        if vals[mid] <= y: lo = mid
        else: hi = mid-1
    return pts[lo] + (y-vals[lo])/slopes[lo]
def Lf(L, t):
    pts, slopes, vals = L
    i = max(k for k in range(len(pts)) if pts[k] <= t)
    return vals[i] + slopes[i]*(t-pts[i])
kap = mpf(1)/25; mu = mpf(1)/1000
worst_b = mpf('-inf'); worst_c = mpf('-inf'); cnt = 0; cntc = 0; bada = 0
for trial in range(24):
    a = mpf(random.choice([0, 0.3, 0.7, 0.95])); Cs = M0*random.choice([1, 2, 50])
    L = make(a, Cs, random.choice([5, 60, 4000]), random.choice([1, 5, 40]))
    G = lambda x: Linv(L, x*LN2)/LN2
    m0 = mpf(int(10**random.uniform(4, 21))); m = m0
    for lA in [-(mpf('0.99')*m0+3), -(mpf('0.99')*m0+2)]:       # log2 A at both ends of (5.1)
        m = m0
        for n in range(0, 12000):
            m1 = ceil((1+mu)*m)
            if n % 37 == 0 or n < 60:
                lK = G(m1)/2                                  # log2 K_{n+1}
                assert lK <= m1/(2*M0)*(1+mpf(10)**-60)
                # w_n = min{ <j> : bar a_j < 2^{-0.99 m_n} } ; bar a_j < 2^{-.99m} <=> L(log<j>) > (lA+0.99m) ln2
                y = lA + mpf('0.99')*m
                if y < 0: lw = mpf(0)
                else:
                    x = Linv(L, y*LN2)
                    lw = log(floor(exp(x))+1)/LN2 if x < 100 else x/LN2
                b = lK - lw - (m0+4)/M0; worst_b = max(worst_b, b)
                assert b <= 0
                assert kap*lA + lK - lw <= kap*lA/2 or m0 < 600
                cnt += 1
                if lw < 5 + lK:
                    cntc += 1
                    # the two alternatives of the proof: K<2^10 or K <= 2^{(2.2 m0+9)/M0}
                    assert lK < 10 or lK <= (mpf('2.2')*m0+9)/M0, (trial, n)
                    assert lK <= -kap*lA/2 or m0 < 600
            m = m1
print('Lemma S.1 (b): %d pairs (L,n), max of log2(K/w)-(m0+4)/M0 = %s ; (c): %d cases with w_n<32K' % (cnt, mp.nstr(worst_b, 5), cntc))

# ---------- (S.12) with constants from the proof
def C_const(M, Cs, a, r):
    """constant c(r) such that E <= c(r) + (M/4) log o, following the proof literally"""
    # (i) 2 C_* r sup_w (1+log w)^a w^{-1/2} ; (ii) C_*(1+log 4r^2)^a log r ; (iii) Young with eta=M/(8C_*)
    sup = max((1+math.log(w))**a*w**-0.5 for w in [math.exp(x/20) for x in range(0, 400)])
    c1 = 2*Cs*r*sup*1.001; c2 = Cs*(1+math.log(4*r*r))**a*math.log(r)
    eta = M/(8*Cs); y = math.log(r)
    # sup_x x^a y - eta x
    if a > 0:
        x = (a*y/eta)**(1/(1-a)); yv = x**a*y - eta*x
    else: yv = y
    return max(c1, c2, M/8 + Cs*max(yv, 0))
bad = 0; tot = 0; mx = 0
for M, Cs, a, fL in [(4., 4., 0., lambda t: 4*t), (4., 5., 0.5, lambda t: 4*t+((1+t)**1.5-1)/1.5), (2., 6., 0.9, lambda t: 2*t+4*((1+t)**1.9-1)/1.9), (10., 11., 0.5, lambda t: 10*t+((1+t)**1.5-1)/1.5)]:
    for _ in range(60000):
        r = random.choice([4, 6, 8, 12])
        c = int(10**random.uniform(0, 8)); os = [int(c**random.random()*random.choice([0, 1, 1])) for _ in range(r-2)]
        n = c + (sum(os) if random.random() < .7 else random.randint(0, sum(os)))
        E = fL(math.log(max(1, n))) - fL(math.log(max(1, c)))
        o = max(1, max(os)); rhs = C_const(M, Cs, a, r) + M/4*math.log(o)
        tot += 1
        if E > rhs + 1e-9: bad += 1
        mx = max(mx, E/rhs)
print('(S.12): %d random tuples, violations %d, max E/rhs %.3f' % (tot, bad, mx))
