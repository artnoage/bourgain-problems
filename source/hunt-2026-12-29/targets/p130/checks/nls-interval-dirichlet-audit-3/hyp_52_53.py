#!/usr/bin/env python3
"""Hypotheses of Lemma 4.6 for the numbers of Section 5 (Lemmas 5.2, 5.3 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md), exact rational arithmetic, true q, M, g, mu.
y = log2|j|.  log2 of the units is piecewise linear in y.  (4.10) is checked directly as an inequality for pairs (y, y'):
   log2 R(y') <= log2 C_L + C_R log2 r + log2 R(y)   for r = max(2, 2^{y-y'}),
at all pairs of points of a grid that contains all break points; on each piece the derivative is checked exactly (this is the proof;
the pair test is a cross check)."""
from fractions import Fraction as F
import random
random.seed(5)
q = 10**8; M0 = 10**15; g = F(1, 10**4)
def gens(m0, n):
    m = [m0]
    for _ in range(n): m.append(-((-1001*m[-1])//1000))
    return m
def lu(m, y): return max(-F(101, 100)*m-q*y, -F(16, 10)*m)              # log2 u_n(2^y)
def check52(m, np, l, M):
    mn, ml = F(m[np]), F(m[l]); Yn = 3*mn/q; Yl = 3*ml/q
    a, b = Yl/16, Yl/8
    psi = lambda y: F(0) if y <= a else (F(1) if y >= b else (y-a)/(b-a))
    phi = lambda y: lu(mn, y)-lu(ml, y)                                  # for y <= Yn
    kn, kl = F(59, 100)*mn/q, F(59, 100)*ml/q                            # crossing points of u_n', u_l
    assert lu(mn, kn) == -F(16, 10)*mn == -F(101, 100)*mn-q*kn
    br = sorted(set(x for x in (F(0), kn, kl, a, b, Yn) if 0 <= x <= Yn))
    worst = F(0)
    for y0, y1 in zip(br, br[1:]):
        sphi = (phi(y1)-phi(y0))/(y1-y0); spsi = (psi(y1)-psi(y0))/(y1-y0)
        assert 0 <= sphi <= q and phi(y0) >= 0 and phi(y1) <= F(16, 10)*ml
        for y in (y0, y1):
            de = spsi*phi(y)+psi(y)*sphi                                  # derivative of psi*phi (affine on the piece)
            assert 0 <= de <= 10*q; worst = max(worst, de/q)
    # close modes j' of S_n': y' <= yc = 1.0101 m_n'/(M-q) <= 1.1 m_n'/M
    yc = (F(101, 100)+g)*mn/(M-q); assert yc <= F(11, 10)*mn/M <= Yn/16
    pts = sorted(set(br+[Yn*F(i, 60) for i in range(61)]+[a+(b-a)*F(i, 12) for i in range(13) if a+(b-a)*F(i, 12) <= Yn]))
    lR = lambda y: -psi(y)*phi(y)
    for y in pts:
        for yp in pts:                                                   # both far
            assert lR(yp) <= 10*q*max(F(1), y-yp)+lR(y)
        assert 0 <= 10*q*max(F(1), y-yc)+lR(y)                            # j' close, R = 1, |j'| <= 2^yc
        if y > a: assert 10*q*(y-yc) >= F(16, 10)*ml                      # the argument of the text
    # (ii) of Lemma 4.5 for the modes in S_n' \ S_l, unit <= 2^{-1.6 m_nu}
    tot = F(0)
    for nu in range(np+1, l+1):
        ex = F(3)*m[nu]/q-F(1, 100)*(m[nu]-m[np]); assert ex+3 <= -F(4, 10**6)*m[nu]
    # unit of a new mode i with nu(i) = nu: u_n'[i]^{1-psi} u_l(i)^psi <= 2^{-1.6 m_nu}
    for nu in set([np+1, l, (np+1+l)//2]):
        for t in (F(m[nu-1]), F(m[nu])):
            y = 3*t/q
            if t == m[nu-1]: assert y >= F(59, 100)*m[nu]/q               # i > Y_{nu-1} is beyond the crossing point of u_nu
            unit = (1-psi(y))*(-F(16, 10)*m[nu])+psi(y)*lu(ml, y)
            assert unit <= -F(16, 10)*m[nu]
    # (4.12): i in S_l, h <= Y_l, i < 2h:  i u_l^- <= u_n'^-;  h^8 u_l^- <= u_n'^-
    assert Yl+1-F(16, 10)*(ml-mn) <= 0 and 8*Yl-F(16, 10)*(ml-mn) <= 0
    return worst
def check53(m, n, M):
    mn = F(m[n]); Yn = 3*mn/q; m0 = F(m[0]); ok = 0
    for lA in (-F(99, 100)*m0-3, -F(99, 100)*m0-2):
        lR = lambda y: lA-M*y-lu(mn, y)                                  # log2(100 R_j), far modes
        kn = F(59, 100)*mn/q; br = [F(0), kn, Yn]
        for y0, y1 in zip(br, br[1:]): assert -M <= (lR(y1)-lR(y0))/(y1-y0) <= 0
        yc = (lA+(F(101, 100)+g)*mn)/(M-q)                                # largest close mode
        if yc < 0: yc0 = None
        else:
            yc0 = yc; assert q*yc <= F(2, 10**7)*mn and yc <= F(11, 10)*mn/M and yc <= Yn/16
        ylow = max(F(0), yc)                                             # far modes: y > yc
        pts = sorted(set([ylow, max(kn, ylow), Yn]+[ylow+(Yn-ylow)*F(i, 40) for i in range(41)]))
        for y in pts:
            assert lR(y) <= -g*mn                                        # R_j <= 2^{-g m_n}/100
            for yp in pts: assert lR(yp) <= 2*g*mn+M*max(F(1), y-yp)+lR(y)
            if yc0 is not None: assert 7 <= 2*g*mn+M*max(F(1), y-yc)+lR(y)  # 1 <= C_L r^M R_j; 100 <= 2^7
        ok += 1
    return ok
cnt = 0; w = F(0)
for m0 in (10**12, 10**15, 10**18, 10**30, 10**33+12345):
    m = gens(m0, 4000)
    for np in (0, 1, 2, 5, 50, 700):
        for l in (np+1, np+2, np+10, np+100, np+693, np+1000, np+1387, np+1630, np+2080, np+2085, np+2773, np+3000):
            for M in (M0, 10**20): w = max(w, check52(m, np, l, M)); cnt += 1
    for n in (0, 1, 10, 100, 700, 3000):
        for M in (M0, 10**16, 10**20): check53(m, n, M); cnt += 1
print("Lemmas 5.2, 5.3: (4.10), (4.12), (ii) verified in %d cases; largest slope of psi*phi: %.4f q (text: <= 9.5334 q <= 10 q)" % (cnt, float(w)))
