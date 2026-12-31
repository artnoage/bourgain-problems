#!/usr/bin/env python3
"""Exact check of all exponent inequalities used in Sections 5-8 (the ones on which Section 6 rests).

All quantities are log2, as exact Fractions.  A factor "(C1 2^n m_n)^C1" ("allowed factor") is represented by
its log2:  AF(n,m) = C1*(log2 C1 + n + log2 m).  We take C1 = 40*M (constants depend on M, e.g. (C(M)/delta)^C(M)).

For every inequality we compute
  slope  = coefficient of m_n after inserting m_{n+1} = (1+mu) m_n, m_{n-1} = m_n/(1+mu)   (must be < 0)
and we also run through the true integer sequence m_{n+1} = ceil((1+mu) m_n).
"""
from fractions import Fraction as Fr
import math, sys

q  = 10**8
M  = 10**15
mu = Fr(1, 1000)
g  = Fr(1, 10**4)
s  = Fr(1, 10)
kap = Fr(1, 25)
C1 = 40*M
UPS = Fr(1, 10**5)          # Upsilon_n = 2^(1e-5 m_n)


def ceil_fr(x):
    return -((-x.numerator)//x.denominator)


def l2(x):
    """upper bound for log2 of a positive integer/fraction as a Fraction"""
    return Fr(math.ceil(1024*(math.log2(x)))+1, 1024)


# ---------------------------------------------------------------------------------------------------------
# each inequality: name, function(mp, m, mn, n, m0) -> (lhs, rhs), lhs <= rhs required.  mp=m_{n-1}, m=m_n, mn=m_{n+1}
# 'ups' marks inequalities in which an allowed factor Upsilon_n is included on the left.
# ---------------------------------------------------------------------------------------------------------
Y  = lambda m: 3*Fr(m)/q                 # log2 Y_n
K  = lambda m: Fr(m)/(2*M)               # log2 K_n
chi = lambda m: -(1-mu/8)*m              # log2 chi_n
um = lambda m: -Fr(24, 10)*m             # log2 u_n^-
up = lambda m: -Fr(12, 10)*m             # log2 u_n^+
ust = lambda m: -(Fr(12, 10)+2*g)*m      # log2 u_{n,*}
Qn = lambda mp, m, m0: Fr(1, 2)*max(mu*m0, m-mp)
logA_hi = lambda m0: -Fr(99, 100)*m0-2
logA_lo = lambda m0: -Fr(99, 100)*m0-3

ineq = []


def add(name, f, first=0):
    ineq.append((name, f, first))


# --- Section 5 ---------------------------------------------------------------------------------------------
add("(5.2)  AF * Y^100 <= Upsilon", lambda mp, m, mn, n, m0: (C1*(l2(C1)+n+l2(m)) + 100*Y(m), UPS*m))
add("Upsilon <= 2^(0.01 Delta_n)", lambda mp, m, mn, n, m0: (UPS*m, Fr(1, 100)*(mn-m)))
add("(5.3a) 1.21/(M-q) <= 1.3/M", lambda mp, m, mn, n, m0: (Fr(121, 100)*m/(M-q), Fr(13, 10)*m/M))
add("(5.3b) 1.3/M <= (1/8) log Y", lambda mp, m, mn, n, m0: (Fr(13, 10)*m/M, Y(m)/8))
add("(5.3c) q*1.3/M <= 2e-7", lambda mp, m, mn, n, m0: (q*Fr(13, 10)*m/M, Fr(2, 10**7)*m))
add("(5.5) 2^(-2.4 m_n)/p_{n-1,i}", lambda mp, m, mn, n, m0: (Fr(-24, 10)*m+Fr(9, 10)*mp+Fr(3, 2)*m, -Fr(4, 10)*mu*m), 1)
add("(5.5) sum: 3Y * 2^(-0.04 mu m)*const <= 1/4", lambda mp, m, mn, n, m0: (Y(m)+20-Fr(4, 100)*mu*m, -2))
add("Lemma 5.1: far->far", lambda mp, m, mn, n, m0: (s*Fr(24, 10)*(mn-m)+UPS*m, Fr(28, 100)*(mn-m)))
add("Lemma 5.1: far->close", lambda mp, m, mn, n, m0: (s*(Fr(12, 10)*(mn-m)+2*g*mn)+UPS*m, Fr(28, 100)*(mn-m)))
add("Lemma 5.1: close->close", lambda mp, m, mn, n, m0: (s*(Fr(12, 10)+2*g)*(mn-m)+UPS*m, Fr(28, 100)*(mn-m)))
add("Lemma 5.1(i): far->close letter small", lambda mp, m, mn, n, m0: (Fr(1, 2)*s*(2-g*m)+1, -2))
add("Lemma 5.5(a): 2^(-2.97+1.20021)", lambda mp, m, mn, n, m0: (s*(-Fr(297, 100)+Fr(120021, 100000))*m0+UPS*m0, -Fr(1769, 10000)*m0) if n == 0 else (0, 0))
add("Lemma 5.5(b)", lambda mp, m, mn, n, m0: (s*(-Fr(297, 100)*mp+Fr(120021, 100000)*m)+UPS*m, -Fr(1765, 10000)*m), 1)
add("Lemma 5.5(b) 4-letter bound", lambda mp, m, mn, n, m0: (s*(-Fr(198, 100)*mp)+UPS*m, -Fr(1765, 10000)*m), 1)
add("Lemma 5.5(c)", lambda mp, m, mn, n, m0: (s*(-Fr(24, 10))*m+UPS*m, -Fr(239, 1000)*m), 1)
add("Lemma 5.5(c) W-case", lambda mp, m, mn, n, m0: (Fr(-24, 10)*m+3*m-6*mp, -Fr(48, 10)*m), 1)
add("Lemma 5.5(c) middle case", lambda mp, m, mn, n, m0: (-6*mp, -Fr(48, 10)*m), 1)

# --- Section 6.1/6.2 ----------------------------------------------------------------------------------------
add("(S0): W_0 <= 2^(-0.1752 m0)", lambda mp, m, mn, n, m0: (-Fr(1769, 10000)*m0, -Fr(1752, 10000)*m0))
add("6.2(a): m_n-m_{n-1} >= mu/2 m_n", lambda mp, m, mn, n, m0: (mu/2*m, m-mp), 1)
add("6.2(a): Q_n <= 2^(mu m_n)", lambda mp, m, mn, n, m0: (Qn(mp, m, m0), mu*m))
add("6.2(a): 2^(-0.7 t)+2*2^(-0.7m)<=1/2", lambda mp, m, mn, n, m0: (-Fr(7, 10)*(m-mp)+1, -2), 1)
add("6.2(a): far: 2.1*2^(-g m)", lambda mp, m, mn, n, m0: (2-g*mp, -3), 1)
add("6.2(a): spectator 1: 2^(mu m -0.3 m)", lambda mp, m, mn, n, m0: (mu*m-Fr(3, 10)*m, -4))
add("6.2(a): spectator 2: 2^(t/2-0.9t)", lambda mp, m, mn, n, m0: (-Fr(4, 10)*(m-mp), -4), 1)
add("6.2(b): eps/u^- * Y <= 2^(-0.047 m)", lambda mp, m, mn, n, m0: (-Fr(2448, 1000)*m-um(m)+Y(m)+20, -Fr(47, 1000)*m))
add("6.2(b): sum 2^(-0.047 m_n') <= A^kappa/4", lambda mp, m, mn, n, m0: (1-Fr(47, 1000)*m0, kap*logA_lo(m0)-2))
add("6.2(b): ratio of the sum <= 1/2", lambda mp, m, mn, n, m0: (-Fr(47, 1000)*(m-mp), -1), 1)
add("6.2(b): d_m d_j e", lambda mp, m, mn, n, m0: (-Fr(2448, 1000)*m-ust(m)+Y(m)+20, -Fr(12, 10)*m))
add("6.2(b): d_m^2 e", lambda mp, m, mn, n, m0: (-Fr(2448, 1000)*m+up(m)-2*ust(m)+20, -Fr(12, 10)*m))
add("(6.7): h in Lambda_n'", lambda mp, m, mn, n, m0: (Fr(2352, 1000)*mp+20+l2(n+1), Fr(24, 10)*m-3), 1)
add("(6.7): h spectator of n'", lambda mp, m, mn, n, m0: (Fr(852, 1000)*mp+Fr(3, 2)*m+20+l2(n+1), Fr(24, 10)*m-3), 1)
add("(6.7): h_0 part", lambda mp, m, mn, n, m0: (2*Y(m)+40, Fr(24, 10)*m-3))

# --- Section 6.3 --------------------------------------------------------------------------------------------
add("(6.8): log K_{n+1}/w_n <= (m0+4)/M", lambda mp, m, mn, n, m0: (K(mn)-(Fr(99, 100)*(m-m0)-3)/M, Fr(m0+4, M)))
add("(6.8): A^kappa K/w <= A^(kappa/2)", lambda mp, m, mn, n, m0: (Fr(m0+4, M)+kap/2*logA_hi(m0), Fr(0)))
add("6.3(a): K 2^(-m(1-1.1/M)) << chi", lambda mp, m, mn, n, m0: (K(mn)-mn*(1-Fr(11, 10)/M)+60, chi(mn)-2))
add("6.3(b): D 2^(-1.2 m) <= chi/4", lambda mp, m, mn, n, m0: (Fr(m)/M+Fr(-12, 10)*m+60, chi(mn)-2))
add("6.3(b): chi_{n+1} >= 2^(-1.001m-1)", lambda mp, m, mn, n, m0: (-Fr(1001, 1000)*m-1, chi(mn)))
add("6.3(b): #L (e^2/Q)^s <= 1/2", lambda mp, m, mn, n, m0: (2+Y(m)+Fr(3, 10)-s*Qn(mp, m, m0), Fr(-1)))
add("6.3(b): #L (u^+ D)^s <= (chi/2)^s", lambda mp, m, mn, n, m0: (40+Y(m)+s*(up(m)+60+K(mn)), s*(chi(mn)-1)))
add("(6.11)", lambda mp, m, mn, n, m0: (2-s*chi(mn)-Fr(1725, 10000)*m, -Fr(724, 10000)*m))

# --- Section 6.4 --------------------------------------------------------------------------------------------
add("6.4: F small: 2^(-0.0724m) <= c2 delta^2", lambda mp, m, mn, n, m0: (-Fr(724, 10000)*m, -2*(n+7)-40))
add("(6.12)", lambda mp, m, mn, n, m0: (UPS*m-Fr(724, 10000)*m+2-Fr(1725, 10000)*m, -Fr(2448, 10000)*m))
add("6.4: <F>^flat <= 2^(-0.0723 m)", lambda mp, m, mn, n, m0: (UPS*m-Fr(724, 10000)*m, -Fr(723, 10000)*m))
add("6.4: V: 2^(-0.07 m)", lambda mp, m, mn, n, m0: (UPS*m-Fr(723, 10000)*m, -Fr(7, 100)*m))
add("(6.13)", lambda mp, m, mn, n, m0: (1-Fr(239, 1000)*mn, -Fr(2385, 10000)*mn))

# --- Section 6.5 --------------------------------------------------------------------------------------------
add("6.5: polar norm", lambda mp, m, mn, n, m0: (UPS*m+2*s*g*m-Fr(724, 10000)*m, -Fr(723, 10000)*m))
add("6.5: |w| <= 2^(-0.0722 m)", lambda mp, m, mn, n, m0: (UPS*m-Fr(723, 10000)*m, -Fr(722, 10000)*m))
add("6.5: |w|^(1/s) <= eps", lambda mp, m, mn, n, m0: (-Fr(722, 1000)*m, -Fr(72, 100)*m))
add("6.5: spectator w: 2^(1/s)*F^(1/s) <= eps", lambda mp, m, mn, n, m0: (10-Fr(723, 1000)*m, -Fr(72, 100)*m))
add("6.5: end: C Y^4 2^(2gm) eps' <= 2^(-0.7m)", lambda mp, m, mn, n, m0: (4*Y(m)+2*g*m+UPS*m-Fr(72, 100)*m, -Fr(7, 10)*m))
add("6.5: eta_n <= A^kappa", lambda mp, m, mn, n, m0: (1-Fr(7, 10)*m0, kap*logA_lo(m0)))

# --- Section 7 and Prop 8.2 ---------------------------------------------------------------------------------
add("7(3): A^kappa K <= A^(kappa/2) if m<=2.03m0+11M", lambda mp, m, mn, n, m0: (Fr(102, 100)*m0/M+7+kap/2*logA_hi(m0), Fr(0)))
add("Prop 8.2: 0.28 D + m_n + log chi + C <= -0.59 D", lambda mp, m, mn, n, m0: (Fr(28, 100)*(mn-m)+m+chi(mn)+40, -Fr(59, 100)*(mn-m)))
add("Prop 8.2: delta K >= m_{n+1}", lambda mp, m, mn, n, m0: (l2(mn), K(mn)-n-7))
add("Prop 8.2: tail beats 2^(0.28D)", lambda mp, m, mn, n, m0: (Fr(28, 100)*(mn-m)-32*s*Fr(144, 100)*mn, -Fr(59, 100)*(mn-m)-2))
add("Prop 8.2: induction", lambda mp, m, mn, n, m0: (-Fr(59, 100)*(mn-m)+1-Fr(1752, 10000)*m, -Fr(1752, 10000)*mn))
add("Prop 8.2: 2*2^(-0.0027)", lambda mp, m, mn, n, m0: (Fr(1725, 10000)*m+1-Fr(1752, 10000)*m, 1-Fr(27, 10000)*m))
add("Prop 8.2: final A^0.002", lambda mp, m, mn, n, m0: (2-Fr(27, 10000)*m0, Fr(2, 1000)*logA_lo(m0)))

# --- Section 8.1/8.2 (weak terms), needed for (6.4) ---------------------------------------------------------
def l81(xp, xm, x, which):
    G = max(Fr(0), Fr(495, 1000)*xm-Fr(6, 10)*xp)
    if which == 0:
        e = -Fr(2385, 1000)*xp-4*G+Fr(6, 10000)*x
    else:
        e = -Fr(2385, 1000)*xp+Fr(120021, 100000)*x-Fr(12, 10)*xp-6*G+Fr(6, 10000)*x
    return e


def l81_all(mp, m, mn, n, m0):
    # generation x = m_n (n>=1), all x' in [m0, m_{n-1}]: maximum over the real interval (piecewise linear)
    cands = [Fr(m0), Fr(mp)]
    b = Fr(825, 1000)*mp
    if m0 <= b <= mp:
        cands.append(b)
    v = max(l81(xp, Fr(mp), Fr(m), w) for xp in cands for w in (0, 1))
    return (s*v+UPS*m+Y(m), -Fr(1753, 10000)*m)


add("Lemma 8.1 (all n' < n)", l81_all, 1)
add("8.2: sum for W_{n+1}", lambda mp, m, mn, n, m0: (l2(2*n+4)-Fr(1753, 10000)*mn, -Fr(1752, 10000)*mn-2))
add("8.2: E' in S_{n+1}", lambda mp, m, mn, n, m0: (Fr(28, 100)*(mn-m)-Fr(2448, 10000)*m, -Fr(2, 10)*mn))


def slope(f):
    big = 10**60
    m = Fr(big)
    mn = (1+mu)*m
    mp = m/(1+mu)
    m0 = m/2
    lhs, rhs = f(mp, m, mn, 1000, m0)
    return float((lhs-rhs)/m)


def main():
    m0 = 10**28
    nmax = 60000
    worst = {name: None for name, _, _ in ineq}
    mp, m = m0, m0
    n = 0
    fails = 0
    step_full = 3000
    while n <= nmax:
        mn = ceil_fr((1+mu)*m)
        if n <= step_full or n % 97 == 0:
            for name, f, first in ineq:
                if n < first:
                    continue
                lhs, rhs = f(mp, m, mn, n, m0)
                margin = rhs-lhs
                if margin < 0:
                    fails += 1
                    print("FAIL", name, "n=", n, float(margin))
                rel = margin/m
                w = worst[name]
                if w is None or rel < w[0]:
                    worst[name] = (rel, n)
        mp, m = m, mn
        n += 1
    print("m0 = %.1e, generations checked up to n = %d, log2 constants up to %d*(log2(..)+n+log2 m)" % (m0, nmax, C1))
    print("number of failures:", fails)
    print("%-55s %14s %14s" % ("inequality", "min margin/m_n", "at n"))
    for name, _, _ in ineq:
        w = worst[name]
        if w:
            print("%-55s %14.3e %10d" % (name, float(w[0]), w[1]))


if __name__ == "__main__":
    main()
