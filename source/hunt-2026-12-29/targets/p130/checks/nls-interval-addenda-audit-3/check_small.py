#!/usr/bin/env python3
"""Small exact checks (integers / rationals) with the mode 0 present, and with odd modes only.
They try to break single statements; they are not proofs.
(i)   Lemma 3.2(a) with the mode 0.
(ii)  Lemma 3.2(b), r=6, three large letters and three letters in {-1,0,1}.
(iii) |kappa|=4, D=0, sum kappa=0 with the mode 0 allowed: only quadruples a^2+b^2=c^2+d^2.
(iv)  |kappa|=2 with the mode 0: D != 0.
(v)   parity (N.2): in every monomial with (2.5) the number of letters with an even mode is even.
(vi)  sign of kappa.omega at the constant solution for all quadruples with a>=1, b<=300 (50 digits), c=+-1/10, +-1/100.
(vii) the same for a=0: kappa.omega = -c+O(c^2).
"""
from itertools import combinations_with_replacement as cwr
from math import isqrt
from mpmath import mp, mpf, sqrt
mp.dps = 50

# (i)
R = 60; bad = 0; cnt = 0; cnt0 = 0
for a in range(-R, R+1):
    for b in range(a, R+1):
        s = a+b
        for c in range(max(-R, s-R), min(R, s+R)+1):
            d = s-c
            if d < c: break
            if (c, d) == (a, b): continue
            D = abs(a*a+b*b-c*c-d*d)
            jap = [max(1, abs(x)) for x in (a, b, c, d)]
            w1 = max(jap)
            cnt += 1; cnt0 += 0 in (a, b, c, d)
            if D < 2 or not (8*D >= w1 or 2*min(jap) >= w1): bad += 1
print("(i)   Lemma 3.2(a): %d monomials, %d with the mode 0, violations: %d" % (cnt, cnt0, bad))

# (ii) r=6, w_4<=w_1^{1/2}/48 , so w_4=1 needs w_1>=2304
bad = 0; cnt = 0
small = [(n, s) for n in (-1, 0, 1) for s in (1, -1)]
for w1 in list(range(2304, 2330)) + [3001, 4096, 5003]:
    for tr in cwr(small, 3):
        q = sum(s for n, s in tr); p = sum(s*n for n, s in tr); e = sum(s*n*n for n, s in tr)
        for s2 in (1, -1):
            for s3 in (1, -1):
                if 1+s2+s3+q != 0: continue
                for n2 in list(range(-w1, w1+1)):
                    # w1 + s2 n2 + s3 n3 + p = 0
                    n3 = -(w1+s2*n2+p)*s3
                    if abs(n3) > abs(n2): continue
                    # index k != 0 with largest mode w1 : exclude cancellation of w1
                    if (s2 == -1 and n2 == w1) or (s3 == -1 and n3 == w1): continue
                    D = abs(w1*w1+s2*n2*n2+s3*n3*n3+e)
                    cnt += 1
                    if 2*D < w1: bad += 1
print("(ii)  Lemma 3.2(b): %d monomials, violations: %d" % (cnt, bad))

# (iii), (iv)
N = 40; bad = 0; q0 = 0; q1 = 0
for a in range(0, N+1):
    for b in range(a, N+1):
        for c in range(0, N+1):
            for d in range(c, N+1):
                if (a, b) == (c, d): continue
                if {a, b} & {c, d}:      # |kappa|=2
                    x = [a, b]; y = [c, d]
                    for z in list(x):
                        if z in y: x.remove(z); y.remove(z)
                    if x and x[0]**2 == y[0]**2: bad += 1
                    continue
                if a*a+b*b == c*c+d*d:
                    if min(a, c) == 0: q0 += 1
                    else: q1 += 1
print("(iii),(iv) modes <=%d: |kappa|=2 with D=0: %d;  quadruples (ordered pairs of sides): %d with the mode 0, %d without" % (N, bad, q0, q1))

# (v)
bad = 0; cnt = 0; T = 4
L = [(n, s) for n in range(-T, T+1) for s in (1, -1)]
for r in (2, 4, 6):
    for lam in cwr(L, r):
        if sum(s for n, s in lam) or sum(s*n for n, s in lam): continue
        cnt += 1
        ev = sum(1 for n, s in lam if n % 2 == 0)
        if ev % 2: bad += 1
print("(v)   parity: %d monomials of degree 2,4,6 with modes |n|<=%d, violations: %d" % (cnt, T, bad))

# (vi), (vii)
def quads(B, amin):
    out = []
    sq = {}
    for x in range(amin, B+1):
        for y in range(x, B+1): sq.setdefault(x*x+y*y, []).append((x, y))
    for v in sq.values():
        for i in range(len(v)):
            for j in range(len(v)):
                (a, b), (c, d) = v[i], v[j]
                if a < c: out.append((a, b, c, d))
    return out
Q = quads(300, 1)
for c in (mpf(1)/10, mpf(-1)/10, mpf(1)/100, mpf(-1)/100):
    G = [sqrt(mpf(t)**4+2*c*mpf(t)**2) for t in range(301)]
    mx = max(G[a]+G[b]-G[x]-G[y] for a, b, x, y in Q)
    ra = []
    for a, b, x, y in Q:
        kz = mpf(1)/a**2+mpf(1)/b**2-mpf(1)/x**2-mpf(1)/y**2
        ra.append((G[a]+G[b]-G[x]-G[y])/(-c*c*kz/2))
    print("(vi)  c=%s: %d quadruples with 1<=a, b<=300: max kappa.omega = %s <0 ; ratio to -c^2 kappa.z/2 in [%s,%s]" % (mp.nstr(c, 3), len(Q), mp.nstr(mx, 5), mp.nstr(min(ra), 6), mp.nstr(max(ra), 6)))
Q0 = [q for q in quads(300, 0) if q[0] == 0]
for c in (mpf(1)/100, mpf(-1)/100):
    G = [sqrt(mpf(t)**4+2*c*mpf(t)**2) for t in range(301)]
    r = [(G[b]-G[x]-G[y])/(-c) for a, b, x, y in Q0]
    print("(vii) c=%s: %d quadruples with a=0: kappa.omega/(-c) in [%s,%s]" % (mp.nstr(c, 3), len(Q0), mp.nstr(min(r), 6), mp.nstr(max(r), 6)))
