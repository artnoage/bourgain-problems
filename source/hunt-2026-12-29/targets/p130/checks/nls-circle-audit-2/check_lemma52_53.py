#!/usr/bin/env python3
"""Hypotheses of Lemma 4.6 for the numbers of Section 5 (Lemmas 5.2, 5.3), exact rational arithmetic with the real q, M, g, mu.
y = log2 <j>.  All functions of y are piecewise linear; every inequality is checked at all break points and at the end points of the
pieces (that is sufficient for piecewise linear functions; products psi*phi are quadratic on the pieces, there the derivative, which is
affine, is checked at the end points of each piece)."""
from fractions import Fraction as Fr
from math import ceil
q = 10**8; M0 = 10**15; mu = Fr(1, 1000); g = Fr(1, 10**4)
def gens(m0, n):
    m = [m0]
    for _ in range(n): m.append(-((-(1000+1)*m[-1])//1000))
    return m
def lu(m, y): return max(-Fr(12, 10)*m-q*y, -Fr(24, 10)*m)          # log2 u_n(2^y)
def check52(m, np, l):
    mn, ml = Fr(m[np]), Fr(m[l]); Yn = 3*mn/q; Yl = 3*ml/q
    a, b = Yl/8, Yl/4
    phi = lambda y: lu(mn, y)-lu(ml, y)
    psi = lambda y: Fr(0) if y <= a else (Fr(1) if y >= b else (y-a)/(b-a))
    br = sorted(set(x for x in (Fr(0), Fr(2, 5)*Yn, Fr(2, 5)*Yl, a, b, Yn) if 0 <= x <= Yn))
    worst = Fr(0)
    for y0, y1 in zip(br, br[1:]):
        sphi = (phi(y1)-phi(y0))/(y1-y0); spsi = (psi(y1)-psi(y0))/(y1-y0)
        assert 0 <= sphi <= q and phi(y0) >= 0 and phi(y1) <= Fr(24, 10)*ml
        for y in (y0, y1):
            d = spsi*phi(y)+psi(y)*sphi                              # derivative of psi*phi on this piece (affine in y)
            assert 0 <= d <= 8*q; worst = max(worst, d/q)
    # j' close: <j'> <= 2^{1.3 m_n'/M};  j far with y > Yl/8:  r >= 2^{y - 1.3 m/M};  need 8 q log2 r >= psi*phi
    for M in (M0, 10*M0, 10**20):
        for y in br:
            if y > a: assert 8*q*(y-Fr(13, 10)*mn/M) >= psi(y)*phi(y)
        assert 8*q*(a-Fr(13, 10)*mn/M) >= Fr(24, 10)*ml              # the text's argument
    # units of the new modes: (5.5)-type condition (ii) of Lemma 4.5
    tot = Fr(0)
    for nu in range(np+1, l+1):                                      # log2 of (number of i)*(ratio)^s ; ratio <= 2^{-0.9(m_nu-m_n')}
        ex = Fr(3)*m[nu]/q-Fr(9, 100)*(m[nu]-m[np])
        assert ex+Fr(10) <= -Fr(3, 10**5)*m[nu]                      # constants 3*2*(2e^2)^s <= 2^10
    return worst
def check53(m, n, M):
    mn = Fr(m[n]); Yn = 3*mn/q; m0 = Fr(m[0])
    # A between 2^{-0.99 m0 - 3} and 2^{-0.99 m0 - 2};  50 <= 2^6
    for lA in (-Fr(99, 100)*m0-3, -Fr(99, 100)*m0-2):
        lR = lambda y: lA-M*y-lu(mn, y)                              # log2 (50 R_j)
        br = [Fr(0), Fr(2, 5)*Yn, Yn]
        for y0, y1 in zip(br, br[1:]): assert -M <= (lR(y1)-lR(y0))/(y1-y0) <= 0
        # close j': a_j' >= 2^{-(1.2+g) m} <j'>^{-q}; the largest close y' solves lA - M y' = -(1.2+g) m - q y'
        yc = (lA+(Fr(12, 10)+g)*mn)/(M-q)
        if yc < 0: continue
        assert q*yc <= Fr(2, 10**7)*mn and yc <= Fr(13, 10)*mn/M and yc <= Yn/8
        # claim 1 <= 2^{2 g m} r^M R_j for r >= w/w', w' <= 2^{yc}:  2 g m + M (y-y') + lR(y) - 6 >= 0, worst case y' = yc
        for y in (max(yc, Fr(0)), Fr(2, 5)*Yn, Yn): assert 2*g*mn+M*(y-yc)+lR(y)-6 >= 0
    return True
cnt = 0; w = Fr(0)
for m0 in (10**12, 10**15, 10**18, 10**22):
    m = gens(m0, 4000)
    for np in (0, 1, 2, 5, 50, 700):
        for l in (np+1, np+2, np+10, np+100, np+693, np+916, np+1000, np+1200, np+1380, np+1384, np+1386, np+1387, np+1390, np+1500, np+2080, np+3000):
            if l < len(m) and l-np <= 3000: w = max(w, check52(m, np, l)); cnt += 1
    for n in (0, 1, 10, 100, 700, 3000):
        for M in (M0, 10**16, 10**20): check53(m, n, M); cnt += 1
print("Lemmas 5.2, 5.3: hypotheses (4.9) and (ii) verified in %d cases; largest slope of psi*phi: %.4f q (text: <= 8q)" % (cnt, float(w)))
# by hand: with rho = m_n'/m_l and <j> = Y_l^t the slope is q (6.6 - 19.2 rho + 48 t)/3 for 0.4 rho <= t <= min(rho, 1/4) and 3.2 q (1-rho) for t <= 0.4 rho;
# the supremum is 4.6 q, for rho = t = 1/4
assert w <= Fr(46, 10)
# item 10 of the list of changes: Y_{n+1}^{1/8} <= Y_n^{0.4}
assert all(Fr(3, 8)*m[n+1] <= Fr(12, 10)*m[n] for n in range(3999)); print("Y_{n+1}^{1/8} <= Y_n^{0.4}: ok")
