# Random tests of Lemma 6.1 and Lemma 6.2 (exact arithmetic, squares chosen so that all square roots are rational).
import random, itertools
from fractions import Fraction as F
from math import comb
from collections import defaultdict
random.seed(9)
def br(n): return 1+abs(n)
def ev(p, x):
    s = F(0)
    for m, v in p.items():
        w = v
        for a, b in zip(m, x): w *= b**a
        s += w
    return s
def d1(p, l):
    r = {}
    for m, v in p.items():
        if m[l]:
            b = list(m); b[l] -= 1; r[tuple(b)] = r.get(tuple(b), 0)+v*m[l]
    return r
def supdom(ph, Xh, rad):
    """upper bound for sup of a polynomial with nonnegative coefficients on {sum (X/Xh)^(1/2) <= rad}:
       X_n = Xh_n s_n^2, sum s_n = rad: monomials s^{2m}; sup of the sum <= sum of the sups (exact sup per monomial)"""
    tot = F(0); 
    for m, v in ph.items():
        M = sum(m)
        w = v
        for a, xh in zip(m, Xh):
            if a: w *= xh**a*(F(rad)*F(a, M))**(2*a)
        tot += w
    return tot
worst = defaultdict(float)
for trial in range(6000):
    d = random.choice([1, 2, 3]); modes = random.sample([0, 1, -1, 3, 10, -50, 1000], d)
    Xh = [F(1, random.randint(1, 1000))**2 for _ in range(d)]
    f = {}
    for _ in range(random.randint(1, 4)):
        m = tuple(random.choice([0, 1, 1, 2, 3, 5]) for _ in range(d))
        if sum(m) == 0: continue
        c = F(random.randint(1, 9))*random.choice([1, -1])
        for a, xh in zip(m, Xh): c /= xh**a
        if random.random() < .5:
            for a, n in zip(m, modes):
                if a == 1: c /= br(n)
        f[m] = c
    if not f: continue
    def hat(nu): return {m: abs(v)*(br(modes[nu]) if m[nu] == 1 else 1) for m, v in f.items()}
    # a LOWER bound for eps would be enough to falsify; to be safe against false alarms use many sample points
    eps = F(0)
    pts = []
    for _ in range(60):
        w = [random.randint(0, 6) for _ in range(d)]; S = sum(w)
        if S == 0: continue
        pts.append([Xh[n]*(F(3, 4)*F(w[n], S))**2 for n in range(d)])
    for nu in range(d):
        h = hat(nu)
        eps = max([eps]+[ev(h, p) for p in pts])
        # points used in the proof are added below
    eps_ub = max(supdom(hat(nu), Xh, F(3, 4)) for nu in range(d))
    # (b): choose X* with <n>|X*_n| <= w_n Xh_n, sum w^(1/2) <= 1/8
    ww = [random.randint(0, 5) for _ in range(d)]; S = sum(ww) or 1
    sq = [F(1, 8)*F(x, S) for x in ww]
    Xs = [random.choice([1, -1])*(sq[n]**2)*Xh[n]/br(modes[n]) for n in range(d)]
    for l in range(d):
        g = d1(f, l)
        q = abs(ev(g, Xs))/(2**7*eps/(br(modes[l])*Xh[l]))
        worst["6.1"] = max(worst["6.1"], float(q))
        for n in range(d):
            g2 = d1(g, n)
            den = 2**9*eps/(Xh[l]*Xh[n]*(max(br(modes[l]), br(modes[n])) if l != n else 1))
            worst["6.2"] = max(worst["6.2"], float(abs(ev(g2, Xs))/den))
            # (a)
            for nu in range(d):
                X = [Xh[j]*sq[j]**2 for j in range(d)]
                worst["6.1a"] = max(worst["6.1a"], float(ev(d1(d1(hat(nu), l), n), X)/(2**9*eps/(Xh[l]*Xh[n]))))
print("Lemma 6.1: worst quotients lhs/rhs (eps estimated from below by sampling, must stay <= 1):", dict(worst))
