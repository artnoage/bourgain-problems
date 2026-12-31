# Degree-6, k=0 part of (1/2){Q_K,F_{-1}} for f(y)=y (b=1): Z6 = -(1/2) sum_k q_k^2 (sum_n k_n d/dI_n) I^{|k|} /(k.n^2).
# (i) exact check of this formula against a direct Poisson bracket for N=2,3 (rational arithmetic);
# (ii) off-diagonal Hessian coefficients h(l,n,m) (coefficient of I_l I_n I_m) times max(<l>,<n>) for K=K_{-1} (<=3 legs with |n|>=Q) and for all |k|=4.
import itertools, numpy as np
from fractions import Fraction as F
from collections import defaultdict
def ks(N):
    out = {}
    for a in range(-N, N+1):
        for b in range(a, N+1):
            for c in range(-N, N+1):
                d = a+b-c
                if d < c or abs(d) > N or c in (a, b) or d in (a, b): continue
                k = defaultdict(int)
                for x in (a, b): k[x] += 1
                for x in (c, d): k[x] -= 1
                q = F(1, 2)*4/((2 if a == b else 1)*(2 if c == d else 1))
                out[tuple(sorted(k.items()))] = q
    return out
def Z6(N, keep=lambda k: True):
    Z = defaultdict(F)
    for k, q in ks(N).items():
        if not keep(k): continue
        dn = sum(v*n*n for n, v in k); assert dn != 0 and abs(dn) >= 2
        for n, v in k:
            m = {x: abs(w) for x, w in k}; c = m[n]; m[n] -= 1
            key = tuple(sorted((x, w) for x, w in m.items() if w))
            Z[key] += -F(1, 2)*q*q*v*c/dn
    return {k: v for k, v in Z.items() if v}
# (i) direct bracket with monomials u^alpha ubar^beta
def direct(N):
    modes = list(range(-N, N+1)); K = ks(N); Q = {}; Fm = {}
    for k, q in K.items():
        al = tuple(max(dict(k).get(n, 0), 0) for n in modes); be = tuple(max(-dict(k).get(n, 0), 0) for n in modes)
        Q[(al, be)] = q; Fm[(al, be)] = q/F(sum(v*n*n for n, v in k))      # F = i * Fm
    Z = defaultdict(F)
    for (a, b), q in Q.items():
        for (c, d), g in Fm.items():
            if any(x+z-y-w for x, y, z, w in zip(a, b, c, d)): continue
            for j in range(len(modes)):
                co = a[j]*d[j]-b[j]*c[j]
                if co:                                   # {.,.} = -i co u^.., times i -> +co
                    m = [x+z for x, z in zip(a, c)]; m[j] -= 1
                    Z[tuple((n, w) for n, w in zip(modes, m) if w)] += F(1, 2)*q*g*co
    return {k: v for k, v in Z.items() if v}
for N in (1, 2, 3): print("N =", N, "formula == direct bracket:", Z6(N) == direct(N), " number of monomials:", len(Z6(N)))
def hess(N, Q, all4):
    keep = (lambda k: True) if all4 else (lambda k: sum(abs(v) for n, v in k if abs(n) >= Q) <= 3)
    Z = Z6(N, keep); worst = 0; arg = None; prof = defaultdict(float)
    for key, c in Z.items():
        e = dict(key); L = list(e)
        for l in L:
            for n in L:
                if l == n: continue
                h = abs(float(c))*e[l]*e[n]; v = h*(1+max(abs(l), abs(n)))
                R = max(abs(l), abs(n)); prof[R] = max(prof[R], v)
                if v > worst: worst, arg = v, (key, str(c), l, n)
    return worst, arg, prof
for N, Q in ((24, 6), (36, 6)):
    for all4 in (False, True):
        w, arg, prof = hess(N, Q, all4)
        print(f"N={N} Q={Q} {'all |k|=4' if all4 else 'K_-1     '}: max |h|*max(<l>,<n>) = {w:.3f} at {arg};  profile R=6,12,24,{N}:", [round(prof[r], 2) for r in (6, 12, 24, N)])
