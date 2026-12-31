#!/usr/bin/env python3
"""All comparisons of powers used in Prop. 5.5, 5.7-5.11 and in Section 6, with exact rational
arithmetic.  Unit: exponents with respect to w (w=w_1 at the scale K, w=w_S at the scale K_S).
An exponent is a pair (a,b) = a + b*omega_1 with 0 < omega_1 <= 10^-6/p (beta = 10^6 p omega_1).
A claim  "C w^{e_1}+...+C w^{e_m} <= w^{e}"  is correct for large T iff e_i > e for all i.
"""
from fractions import Fraction as F
import sys

A = F(5, 4) ** 25
b1 = F(1, 10 ** 5)
b0 = b1 / A


class E:
    """a + b*omega_1"""
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = o if isinstance(o, E) else E(o); return E(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return E(-s.a, -s.b)
    def __sub__(s, o): o = o if isinstance(o, E) else E(o); return s + (-o)
    def __mul__(s, c): return E(s.a * F(c), s.b * F(c))
    __rmul__ = __mul__
    def pos(s, p):
        """>0 for all 0<omega_1<=10^-6/p ?"""
        m = s.a + s.b * F(1, 10 ** 6 * p)
        if s.a > 0: return m > 0
        if s.a == 0: return s.b > 0
        return False
    def fl(s, p): return float(s.a + s.b * F(1, 10 ** 6 * p))


def table(p, scale, y=None):
    """scale K: rho = w^{1/b1}; scale K_S: w = rho^y, b1 <= y < 5 b1/4"""
    y = b1 if scale == 'K' else y
    rho = F(1) / y                          # rho_* = w^rho
    rK8 = rho / 1000                        # r^{K_8}
    h = E(0, F(1, 10 ** 4) * b0 / y)        # h = rho^{10(p+1)omega} = rho^{10^-4 b0 omega_1}
    r = h * F(1, 1000 * (2 * p + 2))        # r^{-1} <= h^{-1/(1000d)}
    beta = E(0, 10 ** 6 * p)
    om1 = E(0, 1)
    t = []
    def le(name, lhs, rhs):
        rhs = rhs if isinstance(rhs, E) else E(rhs)
        m = [(x if isinstance(x, E) else E(x)) - rhs for x in lhs]
        ok = all(x.pos(p) for x in m)
        t.append((name, ok, min(x.fl(p) for x in m), [(x.a, x.b) for x in m]))
    q = F
    hfr = h * F(-2 * p) * F(1) if False else None
    # h^{-c p/beta}: exponent of h is 10^-4 b0/y * omega_1, beta = 10^6 p omega_1  -> pure number
    hb = lambda c: -F(c) * p * (F(1, 10 ** 4) * b0 / y) / (10 ** 6 * p)      # exponent of h^{-c p/beta}
    le('5.5(b)  w^1/4 + C w^2/5 + rho^1/10 <= w^1/5', [q(1, 4), q(2, 5), rho / 10], q(1, 5))
    le('5.5(c)  C r^K8 <= w^60 ; C rho^1/10 <= w^60', [rK8, rho / 10], 60)
    le('5.5(c)  h^100 <= c h^18', [h * 100], h * 18)
    le('5.5(c)  C(w^30 + r^K8 + rho^1/10) <= w^25', [30, rK8, rho / 10], 25)
    le('5.5     h^21 <= h^18 h_1 h/2', [h * 21], h * 20)
    le('5.7(a)  C r^-2 w^7/2 <= w^10/3', [E(q(7, 2)) - r * 2], q(10, 3))
    le('5.7(a)  C w^10/3 <= w^3', [q(10, 3)], 3)
    le('5.7(a)  C h^-4000 r^-d w^3beta <= w^beta', [beta * 3 - h * 4000 - r * (2 * p + 2)], beta)
    le('5.7(b)  hypothesis r^-3 w^7/2 <= w', [E(q(7, 2)) - r * 3], 1)
    le('5.7(b)  C w^2, C w^2/5 <= w^1/4', [2, q(2, 5)], q(1, 4))
    le('5.8     w^3/2, w^1/3 << w^1/4 (type constant)', [q(3, 2), q(1, 3)], q(1, 4))
    le('5.8     C(h^50 + w^om1 + w^beta/6) <= h^45', [h * 50, om1, beta * q(1, 6)], h * 45)
    le('5.9     w^{beta/(100p)} <= c w^om1', [beta * q(1, 100 * p)], om1)
    le('5.9     C h^-2500 w^om1 <= w^{om1/2}', [om1 - h * 2500], om1 * q(1, 2))
    le('5.9     C w^{3-6/5-1/100}, C rho^1/10 w^{-6/5-1/100} <= w^3/2', [3 - q(6, 5) - q(1, 100), rho / 10 - q(6, 5) - q(1, 100)], q(3, 2))
    le('5.9     C(w^3/2 + w^3) <= w', [q(3, 2), 3], 1)
    le('5.10    C rho^1/2 h^{-2p/beta} <= w^7/2', [rho / 2 + hb(2)], q(7, 2))
    le('5.10    C w^1/4, C w^7/2 <= w^1/10', [q(1, 4), q(7, 2)], q(1, 10))
    le('5.10    C w^7/2 <= w^6/5 (Lemma 5.1(a))', [q(7, 2)], q(6, 5))
    le('5.10    C h^-2000 w^om1 <= w^{om1/2}', [om1 - h * 2000], om1 * q(1, 2))
    le('5.11    C rho^1/10, C rho <= rho^1/11 ; rho^1/11 <= w^8', [rho / 10, rho], rho / 11)
    le('5.11    rho^1/11 <= w^8', [rho / 11], 8)
    le('5.11    C rho^1/22, C rho^1/10 <= rho^1/23', [rho / 22, rho / 10], rho / 23)
    le('5.11    r^{-12K8} rho^1/23 <= rho^1/40', [rho / 23 - 12 * rK8], rho / 40)
    le('5.11    rho^1/40 <= w', [rho / 40], 1)
    le('5.11    rho^1/23 , w^2/5 <= w^1/4', [rho / 23, q(2, 5)], q(1, 4))
    le('6.1     w^4 + C rho <= 2w^4 ; 2w^4+C rho <= w^7/2', [4, rho], q(7, 2))
    if scale == 'K':
        w0 = F(1) / A                       # w_0 = w^{1/A}
        h0 = E(0, w0 / 10 ** 4)             # h = w_0^{10^-4 om1}
        assert h0.b == h.b
        W = lambda c: om1 * (w0 * F(c))     # w_0^{c om1}
        le('6.2     C w0^{3om1/4} <= w0^{om1/9}', [W(q(3, 4))], W(q(1, 9)))
        le('6.2     w0^{om1/8} + w0^{beta/21} + w^{om1/2} <= w0^{om1/9}', [W(q(1, 8)), beta * (w0 / 21), om1 * q(1, 2)], W(q(1, 9)))
        le('6.2     negligible: w0^{om1/8}, w^{om1/4}, w^{beta/60}, w0^{om1/100} <= h^22', [W(q(1, 8)), om1 * q(1, 4), beta * q(1, 60), W(q(1, 100))], h * 22)
        le('(A)     w^1/4, w^3/2, w^2/5, w^2 <= w^1/9', [q(1, 4), q(3, 2), q(2, 5), 2], q(1, 9))
        le('(A)     w^1/9, w^1/3 <= w^1/10', [q(1, 9), q(1, 3)], q(1, 10))
        le('(B1)    w^1/5, w^1/3, w^2/5 <= w^1/7', [q(1, 5), q(1, 3), q(2, 5)], q(1, 7))
        le('(B2)    C rho^1/4 h^{-2p/beta} <= rho^1/6', [rho / 4 + hb(2)], rho / 6)
        le('(B2)    w^1/4, w^2/5 << w^1/7', [q(1, 4), q(2, 5)], q(1, 7))
        le('(B2)    rho^1/10, rho^1/6 << w^25', [rho / 10, rho / 6], 25)
        le('(B2)    w^25, w^2/5 << w^1/16 ; 3w^1/7 <= w^1/16/4', [25, q(2, 5), q(1, 7)], q(1, 16))
        le('(B2)    C w^{1/7-1/16} <= w^1/22', [q(1, 7) - q(1, 16)], q(1, 22))
        le('(B2)    w^1/22 <= w0^12', [q(1, 22)], 12 * w0)
        le('(B2)    h^-2500 w0^{2om1/5} <= w0^{om1/7}', [W(q(2, 5)) - h * 2500], W(q(1, 7)))
        le('(B2)    C h^-1 w0^{om1/7}, w^{beta/60} <= w0^{om1/8}', [W(q(1, 7)) - h, beta * q(1, 60)], W(q(1, 8)))
        le('(B3)    w^1/16, w^1/4, w^3/2, w^1/5 <= w^1/18', [q(1, 16), q(1, 4), q(3, 2), q(1, 5)], q(1, 18))
        le('3.1     C w^1/7, C w^1/4, C w^2/5, rho^1/23 <= w0^6', [q(1, 7), q(1, 4), q(2, 5), rho / 23], 6 * w0)
        le('(6.4)   w^1/18, w^1/4 <= w^1/19', [q(1, 18), q(1, 4)], q(1, 19))
        le('3.2     C w^1/19 <= w0^6', [q(1, 19), q(1, 4), q(2, 5)], 6 * w0)
        le('3.2.2   2h^-2000 w0^{2om1/5} <= w0^{om1/7}', [W(q(2, 5)) - h * 2000], W(q(1, 7)))
        le('all     2 w0^{om1/7} <= h^22', [W(q(1, 7))], h * 22)
    else:
        le('Case 2  C w^3/2, C w^2 <= w (statement d)', [q(3, 2), 2], 1)
        # exceptional set for "1-free => w_S-free" at the scale K: w1^{3om1/4} <= w0^{om1/9}
    return t


allok = True
for p in list(range(1, 41)) + [10 ** 3, 10 ** 6]:
    for sc, y in (('K', None), ('KS', b1), ('KS', b1 * F(5, 4))):
        tb = table(p, sc, y)
        allok &= all(x[1] for x in tb)
        if p == 2 and (sc == 'K' or y == b1 * F(5, 4)):
            print(f'--- p={p}, scale {sc}' + ('' if y is None else f', w_S=rho^y, y={float(y):.3g}'))
            for n, ok, m, _ in tb: print(f'{"ok " if ok else "BAD"} margin {m:12.4g}   {n}')
print('w0^{omega_1} = h^{10^4} exactly (h = rho^{10^-4 b0 omega_1}); A =', float(A), ' A/22 =', float(A / 22), ' A/19 =', float(A / 19), ' A/7 =', float(A / 7))
print('all comparisons correct for all tested p, both scales:', allok)

# p = 1 is the worst case.  In lhs-rhs = a + b*omega_1 the number p occurs only through beta = 10^6 p omega_1
# (coefficient >= 0), through r = h/(1000(2p+2)) (coefficient -2, -3 or -(2p+2)) and through omega_1 <= 10^-6/p.
# So a does not depend on p and b = c0 + c1*p - c2/(p+1) with c1, c2 >= 0 is non-decreasing in p.  If a > 0 and
# a + b(1)*10^-6 > 0, then a + b(p)*omega_1 > 0 for 0 < omega_1 <= 10^-6/p; if a = 0, b(p) >= b(1) > 0.
# The form of b is verified here exactly: three values determine (c0,c1,c2), the others must agree.
mono = True
for sc, y in (('K', None), ('KS', b1), ('KS', b1 * F(5, 4))):
    T = {p: table(p, sc, y) for p in (1, 2, 3, 4, 5, 9, 40, 1000)}
    for row in range(len(T[1])):
        for i in range(len(T[1][row][3])):
            a = {p: T[p][row][3][i][0] for p in T}
            b = {p: T[p][row][3][i][1] for p in T}
            if len(set(a.values())) != 1: mono = False; print('a depends on p:', T[1][row][0])
            # solve c0 + c1 p - c2/(p+1) at p = 1,2,3
            d1, d2 = b[2] - b[1], b[3] - b[2]           # d1 = c1 + c2/6, d2 = c1 + c2/12
            c2 = 12 * (d1 - d2); c1 = d1 - c2 / 6; c0 = b[1] - c1 + c2 / 2
            if c1 < 0 or c2 < 0 or any(b[p] != c0 + c1 * p - c2 / (p + 1) for p in T):
                mono = False; print('not monotone:', T[1][row][0])
print('p = 1 is the worst case, so all comparisons hold for every p >= 1:', mono and allok)
print('(at the scale K_S all exponents are affine in 1/y, so the two end points of the range of w_S suffice)')
