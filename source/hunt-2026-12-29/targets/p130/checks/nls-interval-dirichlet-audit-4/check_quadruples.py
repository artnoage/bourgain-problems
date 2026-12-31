#!/usr/bin/env python3
"""Lemma 3.11(a) and (3.20) by brute force, exact integers: all a^2+b^2=c^2+d^2, 1<=a<c<=d<b<=N."""
import sys, numpy as np
from fractions import Fraction as F
N = int(sys.argv[1])
i, j = np.triu_indices(N+1)
m = i >= 1; i, j = i[m].astype(np.int64), j[m].astype(np.int64)
s = i*i+j*j
o = np.lexsort((i, s)); s, i, j = s[o], i[o], j[o]
st = np.flatnonzero(np.r_[True, s[1:] != s[:-1]]); en = np.r_[st[1:], len(s)]
cnt = 0; best = {}; minhalf = 1e9; mina3 = 1e9; max4 = 0.0; mn320 = 1e9; bad = 0
w1 = w2 = w3 = w4 = None
big = np.flatnonzero(en-st >= 2)
A, B, C, D = [], [], [], []
for g in big:
    x, y = st[g], en[g]
    ii, jj = i[x:y], j[x:y]
    for p in range(y-x-1):
        A.append(np.full(y-x-p-1, ii[p])); B.append(np.full(y-x-p-1, jj[p])); C.append(ii[p+1:]); D.append(jj[p+1:])
A, B, C, D = map(np.concatenate, (A, B, C, D))
assert (A < C).all() and (C <= D).all() and (D < B).all() and (A*A+B*B == C*C+D*D).all()
a, b, c, d = (v.astype(np.longdouble) for v in (A, B, C, D))
kz = (a*a+b*b)*(c*c-a*a)*(d*d-a*a)/(a*a*b*b*c*c*d*d)
print(f"N={N}: {len(A)} quadruples, a <= {A.max()}")
r = kz*a**4; k = r.argmin(); print("min a^4 kappa.z     =", float(r[k]), (A[k], B[k], C[k], D[k]), "(text: >= 1/2)")
r = kz*a**3; k = r.argmin(); print("min a^3 kappa.z     =", float(r[k]), (A[k], B[k], C[k], D[k]))
sel = A >= 50; r2 = np.where(sel, r, 1e9); k = r2.argmin(); print("min a^3 kappa.z (a>=50) =", float(r2[k]), (A[k], B[k], C[k], D[k]))
z4 = (C*C-A*A).astype(np.longdouble)
S4 = 1/a**4+1/b**4-1/c**4-1/d**4
r = S4*a*a/kz; k = r.argmax(); print("max a^2 sum kappa_j j^-4/kappa.z =", float(r[k]), (A[k], B[k], C[k], D[k]), "(text: <= 3), min", float(r.min()))
S1 = 1/a+1/b-1/c-1/d
r = S1/(a*kz); k = r.argmin(); print("min sum kappa_j/j /(a kappa.z)  =", float(r[k]), "(text: >= 3/8)")
# (3.20): sum kappa_j G_l(j^2) >= 2 kappa.z for l < a : worst l = 1 (increasing in l)
G = lambda j, l: 2*(j*j+l*l)/(j*j-l*l)**2
ok = A >= 2
for l in (1, 2, 5):
    ok = A > l
    r = (G(a[ok], l)+G(b[ok], l)-G(c[ok], l)-G(d[ok], l))/kz[ok]; print(f"min sum kappa_j G_{l}(j^2)/kappa.z =", float(r.min()), "(text: >= 2)")
# exact control of the closed formula and of the bound for a random sample
rng = np.random.default_rng(1)
for q in rng.integers(0, len(A), 3000):
    x, y, u, v = (int(t[q]) for t in (A, B, C, D))
    k0 = F(1, x*x)+F(1, y*y)-F(1, u*u)-F(1, v*v)
    assert k0 == F((x*x+y*y)*(u*u-x*x)*(v*v-x*x), x*x*y*y*u*u*v*v) and 2*k0*x**4 >= 1
print("exact control of the closed formula for 3000 random quadruples: ok")
# (3.20) with l close to a, exact: quadruples with small a
mn = min((sum(sg*F(2*(t*t+l*l), (t*t-l*l)**2) for sg, t in ((1, x), (1, y), (-1, u), (-1, v)))/(F(1, x*x)+F(1, y*y)-F(1, u*u)-F(1, v*v)), (x, y, u, v, l))
         for x, y, u, v in ((int(A[q]), int(B[q]), int(C[q]), int(D[q])) for q in np.flatnonzero((A >= 2) & (A <= 12))[:4000]) for l in range(1, x))
print("exact min over a<=12, all l<a of sum kappa_j G_l/kappa.z =", float(mn[0]), mn[1])
