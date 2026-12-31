#!/usr/bin/env python3
"""Second derivation of the exponents in Lemma 5.6(a)-(c), independent of the case distinctions of the text, exact rational arithmetic.

All sizes are 2^{E x},  x = m_n (in (a), (b)),  x = m_l (in (c));  constants, r^{C(q)} and powers of Y are dropped (allowed factors).
A mode is described by t with |j| = Y^t, so |j|^q = 2^{3 t x}; close modes have |j|^q <= 2^{2e-7 x}.  xi = m_0/x, xm = m_{n-1}/x >= 1/1.001.
For fixed combinatorial data the exponent is a sum of piecewise linear functions of the t's and of the b's (a_j = 2^{-b x}), so the sup is
attained at the break points.  As a function of xi the exponent of a configuration is affine and S_* is convex: only the end points
of the xi-interval have to be checked.  Momentum: the largest t in supp k is attained by at least two different modes."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as cwr
g = F(1, 10**4); eq = F(2, 10**7); XM = F(1000, 1001)
C1 = F(101, 100); C2 = F(16, 10); KN = F(59, 300)                         # crossing: 1.01 + 3t = 1.6
def lu(t): return max(-C1-3*t, -C2)
T = [F(0), KN, F(1)]
def partitions(n, mx=None):
    mx = mx or n
    if n == 0: yield (); return
    for a in range(min(n, mx), 0, -1):
        for rest in partitions(n-a, a): yield (a,)+rest

def letters(kind_bmin):
    """types of a dynamic mode: close with a_j = 2^{-b x}, b in [bmin, 1.01+g+eq], or far"""
    top = C1+g+eq
    bs = [min(kind_bmin, top), top]
    return [('c', b) for b in bs]+[('f', t) for t in T]
def al(ty): return -ty[1]/2 if ty[0] == 'c' else (lu(ty[1])/2 if ty[0] == 'f' else -C2/2)   # 's': spectator, p_i <= 2^{-1.6 x}
def inv(ty): return C1+2*g+eq if ty[0] == 'c' else -lu(ty[1])
def tv(ty): return F(0) if ty[0] == 'c' else ty[1]

def sup_exponent(Kk, bk, b0, extra_pairs):
    """Kk: number of kappa-letters (sum of |kappa_j|), all in supp k, with a_j <= 2^{-bk x};  b0: a_j <= 2^{-b0 x} for all close modes;
    extra_pairs: number of additional pairs, each of them a true pair (k_h = 0) or a mirrored pair (h, -h both in supp k) or a spectator pair.
    returns the maxima of the exponent of (coefficient)/(weight) for e = {} and for e != {} (all kappa-letters remain, the pairs may be removed)"""
    best0 = best1 = None; arg = None
    for P in partitions(Kk):
        for tys in product(letters(bk), repeat=len(P)):
            s0 = sum(m*al(ty) for m, ty in zip(P, tys))
            if best1 is None or s0 > best1: best1 = s0
            opts = [('true', ty) for ty in letters(b0)]+[('mirr', ty) for ty in letters(b0)]+[('spec', ('s', F(1)))]
            for prs in cwr(opts, extra_pairs):
                suppk = [tv(ty) for ty in tys]+[tv(ty) for k_, ty in prs if k_ == 'mirr' for _ in (0, 1)]
                if len(suppk) < 2 or suppk.count(max(suppk)) < 2: continue
                e_pairs = [2*al(ty) for _, ty in prs]
                tot = s0+sum(e_pairs)
                # h in supp k (kappa-letter or mirrored letter)
                for ty in list(tys)+[ty for k_, ty in prs if k_ == 'mirr']:
                    v = tot+inv(ty)
                    if best0 is None or v > best0: best0, arg = v, ('h in supp k', P, tys, prs, ty)
                # h = mode of a true pair, a letter of the mode h occurs in m: the pair contributes exactly u_h
                for q_, (k_, ty) in enumerate(prs):
                    if k_ == 'true':
                        v = tot-e_pairs[q_]
                        if v > best0: best0, arg = v, ('h true pair', P, tys, prs, ty)
            # an additional true pair whose mode is h (always possible, costs nothing after division by u_h); parity: r even
            need = extra_pairs
            if len(P) >= 2 and need <= 1:
                sk = [tv(ty) for ty in tys]
                if sk.count(max(sk)) >= 2 and s0 > best0: best0, arg = s0, ('h additional true pair', P, tys, (), None)
    return best0, best1, arg

# ------------------------------------------------------------------ (a): x = m_0; k != 0, kappa != 0, |k| >= 4, r >= 6
a0 = F(99, 100)
res = []
for K in (2, 4, 6):                                                       # number of kappa-letters (|kappa| >= 2), pairs fill up to r = 6
    ex = (6-K)//2
    v0, v1, arg = sup_exponent(K, a0, a0, ex)
    if K == 2:                                                            # |k| >= 4 by (2.5): at least one mirrored pair; e != {} : four letters of supp k remain
        v1 = -2*a0/2-2*a0/2
    res.append((K, v0, v1, arg))
    print("(a) %d kappa-letters, %d pairs: e={}: %.7f, e!={}: %.7f   (needed <= -1.95)" % (K, ex, v0, v1), arg[0])
assert max(max(r[1], r[2]) for r in res) == -F(297, 100)+C1+2*g+eq < -F(195, 100)

# ------------------------------------------------------------------ (b)
def Sst(xi): return max(F(6, 10)*xi+F(11, 10), F(14, 10))
print("(b) |kappa| >= 6:")
for xi in (F(0), F(1000, 1001)):
    v0, v1, arg = sup_exponent(6, a0*XM, a0*xi, 0)
    # an additional pair with small a_j: only negative exponents; check once
    v0b, _, _ = sup_exponent(6, a0*XM, a0*xi, 1); assert v0b <= v0
    print("   xi=%.4f  e={}: %.7f <= -S_*-0.03 = %.7f;  e!={}: %.7f <= -S_*-0.2 = %.4f" % (xi, v0, -Sst(xi)-F(3, 100), v1, -Sst(xi)-F(2, 10)), arg[0])
    assert v0 <= -F(195, 100) and v0 < -Sst(xi)-F(3, 100) and v1 < -Sst(xi)-F(2, 10)
print("(b) |kappa| = 4, m_{n-1} < 2.1 m_0:")
xis = (F(1000, 2103), F(1, 2), F(1000, 1001))
for xi in xis:
    v0, v1, arg = sup_exponent(4, a0*XM, a0*xi, 1)
    print("   xi=%.4f  e={}: %.7f <= -S_*-0.03 = %.7f (text: exponent <= -(0.99 xi + 0.967) = %.7f);  e!={}: %.7f" % (xi, v0, -Sst(xi)-F(3, 100), -(a0*xi+F(967, 1000)), v1), arg)
    assert v0 < -Sst(xi)-F(3, 100) and v0 <= -(a0*xi+F(967, 1000)) and v1 < -Sst(xi)-F(2, 10)

# ------------------------------------------------------------------ (c): systems S_{0,l}
def part_c():
    worst0 = None; worst1 = None
    for xi in (F(1, 10**9), F(1, 1000), F(1, 100), F(1, 20), F(1, 16), F(1, 8), F(1, 5), F(1, 4), F(1, 3), F(1, 2), F(3, 4), F(1000, 1001)):
        psi = lambda t: F(0) if t <= F(1, 16) else (F(1) if t >= F(1, 8) else (t-F(1, 16))*16)
        def unit(t):
            if t > 1: return -F(1, 10)-F(3, 2)*t                          # spectator p_{l,i}
            u0 = max(-C1*xi-3*t, -C2*xi) if t <= xi else -C2*t            # u_0[i]: nu(i) with m_nu >= t x
            return (1-psi(t))*u0+psi(t)*lu(t)
        grid = sorted(set([F(i, 480) for i in range(0, 577)]+[KN, KN*xi, xi, XM, F(1), F(1, 16), F(1, 8)]))
        us = [unit(t) for t in grid if t > 0]; assert all(p >= r for p, r in zip(us, us[1:])), "units not monotone"
        low = -a0*xi/2                                                    # any letter: alpha <= 2^{-0.495 m_0}
        A_ = lambda t: min(low, unit(t)/2) if t > 0 else low
        for t1 in (XM, F(1)):
            n12 = 2*A_(t1)                                                # n_1, n_2 in supp k, <n_2> >= <n_1>/r
            assert n12 == -C2
            for t4 in grid:
                v = n12+2*A_(t4)+2*low+min(F(0), 12*t4-6*t1)
                sl = v+(C2+F(159998, 100000)+F(98, 100)*xi)                # needed: <= 0
                if worst0 is None or sl > worst0[0]: worst0 = (sl, xi, t1, t4, v)
            v = n12+2*low; sl = v+F(159998, 100000)+F(98, 100)*xi         # e = {1}: n_1, n_2 and two further letters remain
            if worst1 is None or sl > worst1[0]: worst1 = (sl, xi, t1, v)
            assert 2*n12 is not None
    return worst0, worst1
w0, w1 = part_c()
print("(c) e={}: largest (exponent + 1.6 + S_V/x) = %.3e at m_0/x=%.3g, t1=%.4f, t4=%.4f;  e={1}: %.3e at m_0/x=%.3g" % (w0[0], w0[1], w0[2], w0[3], w1[0], w1[1]))
print("    s times this must be <= -1e-6 per factor Upsilon_l = 2^{1e-6 x} up to 0.001 m_0:  s*(-2e-5) =", float(-F(2, 10**5)/10))
assert w0[0] < 0 and w1[0] < 0
