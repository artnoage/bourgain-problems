#!/usr/bin/env python3
"""Input of (6.6): second derivatives of the action part of the normal form.

Order 6 for the cubic part f = b x (b = 1):  h6 = 1/2 {Q,F}_{k=0},  Q = nonresonant part of (b/2) sum u u ub ub.
   h6 = -1/2 sum_k c_k^2 |m_k|^2 sum_j (beta_j^2 - alpha_j^2)/(I_j D(k)),   D(k) = sum (beta_j - alpha_j) j^2.
Exact rational coefficients.  We compute  max_{i != j} d_ij |d_i d_j h6|  for I_l = <l>^(-p) and several N (must stay bounded in N).
We also check order 8 for f = b x + c x^2 after the reduction by the mass: pairs which are disjoint from the other letters are
absorbed by m, so the only 6-letter monomials with |k| = 4 are those with a pair at one of the four modes of k (or twice the same letter).
"""
from fractions import Fraction as Fr
from collections import defaultdict
import itertools


def br(j):
    return max(1, abs(j))


def order6(N):
    coeff = defaultdict(Fr)            # exponent dict (sorted tuple of (mode,power)) -> coefficient
    modes = range(-N, N+1)
    seen = set()
    for n1 in modes:
        for n2 in range(n1, N+1):
            for n3 in modes:
                n4 = n1+n2-n3
                if n4 < n3 or abs(n4) > N:
                    continue
                if {n1, n2} == {n3, n4}:
                    continue
                D = n3*n3+n4*n4-n1*n1-n2*n2
                assert D != 0
                c = Fr(2) if (n1 != n2 and n3 != n4) else Fr(1)
                al = defaultdict(int)
                be = defaultdict(int)
                al[n1] += 1; al[n2] += 1; be[n3] += 1; be[n4] += 1
                tot = defaultdict(int)
                for j in (n1, n2, n3, n4):
                    tot[j] += 1
                for j in set((n1, n2, n3, n4)):
                    w = be[j]**2-al[j]**2
                    if w == 0:
                        continue
                    t = dict(tot)
                    t[j] -= 1
                    key = tuple(sorted((m, e) for m, e in t.items() if e))
                    coeff[key] += -Fr(1, 2)*c*c*Fr(w, D)
    return {k: v for k, v in coeff.items() if v != 0}


def hess_max(coeff, N, p):
    I = {l: br(l)**(-p) for l in range(-N, N+1)}
    H = defaultdict(float)
    for key, v in coeff.items():
        ms = dict(key)
        for i in ms:
            for j in ms:
                e = dict(ms)
                f = 1
                f *= e[i]; e[i] -= 1
                f *= e.get(j, 0)
                if f == 0:
                    continue
                e[j] -= 1
                x = float(v)*f
                for m, ee in e.items():
                    x *= I[m]**ee
                H[(i, j)] += x
    mx = max((max(br(i), br(j)) if i != j else 1)*abs(x) for (i, j), x in H.items())
    arg = max(H, key=lambda ij: (max(br(ij[0]), br(ij[1])) if ij[0] != ij[1] else 1)*abs(H[ij]))
    mx2 = max((max(br(i), br(j))**2 if i != j else 1)*abs(x) for (i, j), x in H.items())
    # restricted to high modes
    hi = max([(max(br(i), br(j)))*abs(x) for (i, j), x in H.items() if i != j and max(br(i), br(j)) > N//2] or [0])
    return mx, arg, hi, mx2


for N in (4, 8, 16, 32):
    c = order6(N)
    print("N=%3d  #terms=%6d" % (N, len(c)), end="  ")
    for p in (2, 4):
        mx, arg, hi, mx2 = hess_max(c, N, p)
        print("p=%d: max d_ij|H_ij| = %.3f at %s, for max(i,j)>N/2: %.4f, max d^2|H| = %.3f ;" % (p, mx, arg, hi, mx2), end="  ")
    print()
c = order6(8)
three = {k: v for k, v in c.items() if len(k) == 3}
print("coefficients of I_i I_j I_l with three different modes (N=8): number %d, largest %s" % (len(three), max((abs(v) for v in three.values()), default=0)))
two = sorted(((k, v) for k, v in c.items() if len(k) == 2), key=lambda kv: -abs(kv[1]))[:6]
print("some two-mode coefficients:", [(k, str(v)) for k, v in two])
