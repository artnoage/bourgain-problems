#!/usr/bin/env python3
"""Second derivation of the exponents in Lemma 5.5 (independent of the case distinction in the text), exact rational arithmetic.

Everything is written as 2^(exponent * x), x = m_n in (a), (b) and x = m_l in (c); constants, r^{C(q)} and Y^{const} are dropped
(they are the allowed factors).  A mode is described by t with <j> = Y^t, so <j>^q = 2^{3 t x}; close modes have t = 0 up to 10^-7.
The sup of a sum of piecewise linear functions over a polytope is attained at a vertex of the subdivision by the kinks, so it is
enough to enumerate the vertices.  Constraints from (2.2): the largest t in supp k is attained by (at least) two different modes.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, product
g = Fr(1, 10**4); mu = Fr(1, 1000); eps_q = Fr(2, 10**7)          # <j>^q <= 2^{eps_q x} on close modes
xm = Fr(999, 1000)                                               # x^- / x >= 0.999 (minus 1/x)

def U(t):                                                        # log2 of u_n(Y_n^t), divided by m_n
    return max(-Fr(12, 10)-3*t, -Fr(24, 10))
T = [Fr(0), Fr(2, 5), Fr(1)]                                     # kinks of U and end points

# ------------------------------------------------------------------ (a), (b)
def part_ab(which):
    """maximum of (sum of the exponents of the letters) - (exponent of u_h) over h in the support of the new monomial."""
    beta_min = Fr(99, 100)*(1 if which == 'a' else xm)           # a_j <= 2^{-beta_min x} on supp k ((a): on all close modes)
    # mode types for modes in supp k: ('c', beta) or ('f', t)
    ktypes = [('c', beta_min), ('c', Fr(12, 10)+g)]+[('f', t) for t in T]
    alpha = lambda ty: -ty[1]/2 if ty[0] == 'c' else U(ty[1])/2
    invu = lambda ty: Fr(12, 10)+2*g+eps_q if ty[0] == 'c' else -U(ty[1])
    tval = lambda ty: Fr(0) if ty[0] == 'c' else ty[1]
    best = {}
    def upd(name, val, info):
        if name not in best or val > best[name][0]: best[name] = (val, info)
    kmin = 4 if which == 'a' else 6
    for K in (4, 6):                                             # |k|; larger |k| only adds negative exponents
        if K < kmin: continue
        # choose modes of supp k with multiplicities |k_j| (partition of K), types from ktypes
        def parts(n, m):
            if n == 0: yield []; return
            for a in range(min(n, m), 0, -1):
                for rest in parts(n-a, a): yield [a]+rest
        for P in parts(K, K):
            if len(P) < 2: continue
            for tys in product(ktypes, repeat=len(P)):
                ts = [tval(t) for t in tys]; top = max(ts)
                if sum(1 for t in ts if t == top) < 2: continue  # (2.2)
                s0 = sum(a*alpha(t) for a, t in zip(P, tys))
                # in case (a) with |k| = 4 there are two further letters: a pair (h,+-) with k_h = 0 (all letters <= 2^{-0.495 x})
                pairs = [None] if K >= 6 else [('c', beta_min), ('c', Fr(12, 10)+g)]+[('f', t) for t in T]+[('s', Fr(1))]
                for pr in pairs:
                    if pr is None: extra = Fr(0)
                    elif pr[0] == 's': extra = -Fr(24, 10)       # alpha^2 = p_i <= 2^{-2.4x}
                    else: extra = 2*alpha(pr)
                    for t in tys: upd('h in supp k', s0+extra+invu(t), (P, tys, pr, 'h=', t))   # division by u_h
                    if pr is not None and pr[0] != 's':          # h = the pair mode, h in the support of the new monomial: factor u_h
                        upd('h not in supp k', s0, (P, tys, pr))
                if K >= 6: upd('h not in supp k', s0, (P, tys, 'additional pair h'))
                upd('derivatives (e nonempty)', s0, (P, tys))    # the letters of supp k remain
    return best

for which, claim in (('a', -Fr(1769, 1000)), ('b', -Fr(1765, 1000))):
    print("Lemma 5.5(%s): claim: exponent <= %s (times s: %s)" % (which, float(claim), float(claim/10)))
    for k, (v, info) in part_ab(which).items():
        print("   %-26s maximum %.7f = %s   margin %.2e   attained at %s" % (k, float(v), v, float(claim-v), str(info)[:150]))
        assert v < claim
    hand = {'a': 6*(-Fr(99, 200))+Fr(12, 10)+2*g+eps_q, 'b': 6*(-Fr(99, 200))*xm+Fr(12, 10)+2*g+eps_q}[which]
    got = part_ab(which)['h in supp k'][0]
    print("   by hand (six inactive close letters, h close): %.7f; equal to the maximum found: %s" % (float(hand), hand == got))
    assert hand == got

# ------------------------------------------------------------------ (c)
def psi(t): return Fr(0) if t <= Fr(1, 8) else (Fr(1) if t >= Fr(1, 4) else (t-Fr(1, 8))*8)
def part_c():
    """letters n1, n2 in supp k with <n1> = Y_l^{t1}, <n2> >= <n1>/r;  w_4 = Y_l^{t4}; exponent of the coefficient."""
    xi1 = Fr(999, 1000)                                          # m_{l-1}/m_l >= 0.999
    best = None; table = []
    xis = [Fr(1, 10**6), Fr(1, 100), Fr(1, 8), Fr(1, 4), Fr(2, 5), Fr(1, 2), Fr(3, 4), Fr(999, 1000)]  # m_0/m_l
    for xi in xis:
        def unit(t):                                             # exponent of the unit of S_{0,l} at <j> = Y_l^t (upper bound)
            if t > 1: return -Fr(9, 10)-Fr(3, 2)*t               # spectator: p_{l,i}
            u0 = max(-Fr(12, 10)*xi-3*t, -Fr(24, 10)*xi) if t <= xi else -Fr(24, 10)*t   # u_0[i]; nu(i): m_nu >= t m_l
            return (1-psi(t))*u0+psi(t)*U(t)
        grid = sorted(set([Fr(i, 400) for i in range(0, 481)]+[Fr(1, 8), Fr(1, 4), Fr(2, 5), Fr(1, 2), xi, Fr(2, 5)*xi, xi1, Fr(1)]))
        for t1 in (xi1, Fr(1)):
            for t4 in grid:
                for t3 in (t4, max(t4, Fr(1)), max(t4, Fr(6, 5))):
                    # two further letters with t >= t4; each other letter has exponent <= 0 (close modes of S_0 included)
                    # upper bound of a letter with t >= t4: sup of alpha over t >= t4, or 0 for t4 = 0 (close mode)
                    al = lambda t: Fr(0) if t == 0 else unit(t)/2
                    v = 2*(-Fr(12, 10))+al(t4)+al(t3)+min(Fr(0), 12*t4-6*t1)
                    if best is None or v > best[0]: best = (v, xi, t1, t4, t3)
                    if t3 == t4 and t1 == xi1: table.append((xi, t4, v))
        # monotonicity used above: alpha is nonincreasing in t
        us = [unit(t) for t in grid if t > 0]
        assert all(a >= b for a, b in zip(us, us[1:])), "unit not monotone"
    return best, table
best, table = part_c()
print("Lemma 5.5(c), e empty: maximal exponent of the coefficients = %s (needed: <= -4.8), attained e.g. at m_0/m_l=%s, t1=%s, t4=%s, t3=%s"
      % (float(best[0]), *map(float, best[1:])))
assert best[0] == -Fr(48, 10)
print("   s*( -4.8 + 2.4 ) = %s, claim -0.239;  e nonempty: s*(-2.4) = -0.24, claim -0.239" % float((best[0]+Fr(24, 10))/10))
for lo, hi, name in ((Fr(0), Fr(1, 4), 't4 < 1/4'), (Fr(1, 4), Fr(2, 5), '1/4 <= t4 < 0.4'), (Fr(2, 5), Fr(1, 2), '0.4 <= t4 < 0.5'), (Fr(1, 2), Fr(5, 4), 't4 >= 0.5')):
    print("   regime %-18s max = %.4f" % (name, float(max(v for xi, t4, v in table if lo <= t4 < hi))))
