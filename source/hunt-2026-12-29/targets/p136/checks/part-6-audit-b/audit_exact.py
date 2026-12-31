#!/usr/bin/env python3
"""Exact checks for Sections 35, 36 (auditor B).  Only integers, Fractions, sympy (symbolic); decimal output only at the end."""
from fractions import Fraction as Fr
from itertools import product
import sympy as sp

ok = True
def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("OK   " if cond else "FAIL ") + name)

# ---------- 35.2 ----------
A = [0, 4, 7, 11]; B = [1, 2, 9, 10]
t = sp.symbols('t')
for r in range(0, 6):
    s = sp.expand(sum((t+a)**r for a in A) - sum((t+b)**r for b in B))
    print("  sum n^%d q(t)_n =" % r, s, "   (t=0: %d, %d)" % (sum(a**r for a in A), sum(b**r for b in B)))
    want = {0: 0, 1: 0, 2: 0, 3: 0, 4: 720, 5: 3600*t + 19800}[r]
    check("(35.2) r=%d for all t" % r, sp.expand(s - want) == 0)

def q(tt):
    d = {}
    for a in A: d[tt+a] = d.get(tt+a, 0) + 1
    for b in B: d[tt+b] = d.get(tt+b, 0) - 1
    return {n: c for n, c in d.items() if c}
def lin(*terms):
    d = {}
    for c, v in terms:
        for n, x in v.items():
            d[n] = d.get(n, 0) + c*x
    return {n: x for n, x in d.items() if x}
def D(j): return lin((2, q(24*j+1)))
def Y(j): return lin((2, q(24*j+13)))
def s_(j): return 24*j+6

JM = 60
sup = []
for j in range(JM):
    check_D = sorted(D(j)) == [24*j+n for n in (1, 2, 3, 5, 8, 10, 11, 12)]
    check_Y = sorted(Y(j)) == [24*j+n for n in (13, 14, 15, 17, 20, 22, 23, 24)]
    sup += list(D(j)) + list(Y(j)) + [s_(j)]
    if not (check_D and check_Y): check("supports j=%d" % j, False)
check("supports as stated, j<%d" % JM, True)
check("all supports and the s_j are pairwise disjoint", len(sup) == len(set(sup)))
check("|D_j|^2=|Y_j|^2=32, entries +-2", all(sum(x*x for x in v.values()) == 32 and set(map(abs, v.values())) == {2}
      for j in range(JM) for v in (D(j), Y(j))))
def mom(k, r): return sum(x*n**r for n, x in k.items())

# ---------- (35.3), (35.4): monomials ----------
# a monomial = coefficient, list of modes with factor I_n (with multiplicity), exponent vector k (Re zeta^k)
def monomials(j):
    SD, SY, SY1 = sorted(D(j)), sorted(Y(j)), sorted(Y(j+1))
    return {
     'switch-d': (Fr(1), [], lin((1, D(j)), (-2, D(j+1)))),
     'switch-y': (Fr(1), [s_(j)], Y(j+1)),
     'R1': (Fr(1), SD+SY+SY1, lin((1, Y(j+1)), (-1, Y(j)))),
     'R2': (Fr(1), SY+SY1, lin((1, Y(j+1)), (1, Y(j)), (-1, D(j)))),
     'R3': (Fr(-1, 2), SY+SY, lin((2, Y(j+1)), (-1, D(j)))),
     'R4': (Fr(-1, 2), SY1+SY1, lin((1, D(j)), (-2, Y(j)))),
    }
def modulus(mon):
    """exponents of I_n in the modulus (Fractions)"""
    c, Is, k = mon
    d = {}
    for n in Is: d[n] = d.get(n, 0) + Fr(1)
    for n, x in k.items(): d[n] = d.get(n, 0) + Fr(abs(x), 2)
    return d
good = True; amp = True; degs = set(); locs = True
for j in range(JM):
    M = monomials(j)
    for name, (c, Is, k) in M.items():
        good &= all(mom(k, r) == 0 for r in (0, 1, 2, 3))
        deg = 2*len(Is) + sum(abs(x) for x in k.values())
        degs.add((name, deg))
        modes = set(Is) | set(k)
        locs &= min(modes) >= 24*j+1 and max(modes) <= 24*j+48
    m0 = modulus(M['R1'])
    want = {}
    for n in D(j): want[n] = Fr(1)
    for n in Y(j): want[n] = Fr(2)
    for n in Y(j+1): want[n] = Fr(2)
    amp &= all(modulus(M[x]) == want for x in ('R1', 'R2', 'R3', 'R4'))
    wantd = {n: Fr(1) for n in D(j)}; wantd.update({n: Fr(2) for n in D(j+1)})
    amp &= modulus(M['switch-d']) == wantd
    wanty = {n: Fr(1) for n in Y(j+1)}; wanty[s_(j)] = Fr(1)
    amp &= modulus(M['switch-y']) == wanty
check("sum k=sum nk=sum n^2k=sum n^3k=0 for all six kinds of exponents, j<%d" % JM, good)
check("equal moduli I_SD I_SY^2 I_SY'^2 of the four monomials of R_j; moduli in (35.6)", amp)
check("j-th term lives on modes 24j+1..24j+48", locs)
print("  degrees:", sorted(degs))

# phases of R1..R4: A, B, A+B, A-B
yj, yj1, dj = sp.symbols('y_j y_j1 d_j')
Aj, Bj = yj1-yj, yj1+yj-dj
check("phases of R3,R4 = A+B, A-B", sp.expand(2*yj1-dj-(Aj+Bj)) == 0 and sp.expand(dj-2*yj-(Aj-Bj)) == 0)
a, b = sp.symbols('a b', real=True)
check("(35.5)", sp.simplify(sp.expand_trig(sp.cos(a)+sp.cos(b)-sp.cos(a+b)/2-sp.cos(a-b)/2-(1-(1-sp.cos(a))*(1-sp.cos(b))))) == 0)

# ratio n/n' in Lemma 35.1
mx = max(Fr(24*i+24, 24*max(i-1, 0)+1) for i in range(0, 200))
check("n <= 48 n' in Lemma 35.1 (max ratio %s)" % mx, mx <= 48)

# ---------- 36.2: invariance of h_E, all m<=6, all j<=m+4 ----------
inv = True
for m in range(1, 7):
    E = set()
    for j in range(m+1): E |= set(D(j))
    for j in range(m+2): E |= set(Y(j))
    E.add(s_(m))
    if max(E) != 24*(m+2): inv = False
    inside = []
    for j in range(m+5):
        for name, (c, Is, k) in monomials(j).items():
            outside = 2*sum(1 for n in Is if n not in E) + sum(abs(x) for n, x in k.items() if n not in E)
            if outside == 0: inside.append((name, j))
            elif outside < 2: inv = False
    want = [('switch-d', j) for j in range(m)] + [('switch-y', m)] + [(r, j) for j in range(m+1) for r in ('R1', 'R2', 'R3', 'R4')]
    if sorted(inside) != sorted(want): inv = False; print("  mismatch m=", m, inside)
    # number of modes of E: 8(2m+3)+1
    if len(E) != 8*(2*m+3)+1: inv = False
check("36.2: every monomial is supported in E or has degree >=2 in the outside modes; list of the inside monomials = (36.3); max E=24K", inv)

# ---------- (36.1), (36.2), time: exponents of 1/ell as linear forms in p ----------
p = sp.symbols('p', positive=True)
rho = 2*p+3                     # rho = ell^{-rho}
kap = 2*rho+5                   # kappa = ell^{-kap}
check("kappa=ell^-(4p+11)", sp.expand(kap-(4*p+11)) == 0)
check("rho K^(2p+2) <= ell^-1", sp.expand(rho-(2*p+2)-1) == 0)
print("  kappa K^(7/2)/rho^2 = ell^", sp.expand(-kap+sp.Rational(7, 2)+2*rho))
print("  kappa rho^-1 K^7 /(rho ell^2) = ell^", sp.expand(-kap+rho+7+rho-2), ";  rho ell^2*ell = ell^", sp.expand(-rho+3), "(<=0 for p>=0)")
# U_m, W_j, U_j bounds in units of u, w: exponents of kappa, rho
check("U_m upper: kappa^7 rho /(kappa^22 rho^24) = kappa^-15 rho^-23", (7-22, 1-24) == (-15, -23))
check("U_m lower: kappa^7 rho^9 >= kappa^22 rho^24", 7 <= 22 and 9 <= 24)
check("all upper bounds <= Lambda=12^40 (kappa rho)^-40", all(x <= 40 for x in (24, 15, 23, 40)) and all(x <= 40 for x in (24, 8, 40)))
check("degrees in I: 24, 9, 40 ; minus 2", (24-2, 9-2, 40-2) == (22, 7, 38))
check("r_e=(w/u)^(1/4)=(kappa rho)^4", (Fr(38-22, 4), Fr(40-24, 4)) == (4, 4))
# T <= C eps^-1 ell^30 Lambda^4 w^-1 kappa^-1
ek = 1 + 160 + 38; er = 160 + 40
check("T: kappa^-199 rho^-200", (ek, er) == (199, 200))
texp = sp.expand(30 + ek*kap + er*rho)
print("  time exponent:", texp)
check("time exponent 1196p+2819", sp.expand(texp-(1196*p+2819)) == 0)
# 1/(2 log 2) < 0.73  <=> 2 log 2 > 1/0.73 ; log 2 > 0.6931 exactly by series
log2_low = sum(Fr(2, (2*k+1)*3**(2*k+1)) for k in range(12))
check("1/(2 log 2) < 0.73", Fr(1, 1)/(2*log2_low) < Fr(73, 100))

# ---------- 36.4 ----------
check("factor 192: |Delta(P)|^2/64 = 32|P|^2/64 = |P|^2/2; 6/192=1/32=2/64", Fr(32, 64) == Fr(1, 2) and Fr(6, 192) == Fr(2, 64))
# ---------- 36.6: components ----------
check("1.02+0.02 <= 1.04 ; 2*1.04=2.08 ; 2.08/6 <= 0.35", Fr(102, 100)+Fr(2, 100) <= Fr(104, 100) and Fr(208, 100)/6 <= Fr(35, 100))

# ---------- 36.7 ----------
cD = lambda j: mom(D(j), 5); cY = lambda j: mom(Y(j), 5)
check("sum n^5 D_j = 172800j+46800", all(cD(j) == 172800*j+46800 for j in range(JM)))
check("sum n^5 Y_j = 172800j+133200", all(cY(j) == 172800*j+133200 for j in range(JM)))
# directions at both ends by the tent map
def theta(x, jmax):
    th = [x]
    for j in range(jmax): th.append(min(th[-1], Fr(1, 2**j)-th[-1]))
    return th
check("theta_j(0)=0 all j", all(z == 0 for z in theta(Fr(0), 40)))
th = theta(Fr(1, 2), 40)
check("theta(1/2)=(1/2,1/2,0,0,...)", th[0] == th[1] == Fr(1, 2) and all(z == 0 for z in th[2:]))
S0 = 2*46800 + 2*172800              # sum_j (172800 j+46800)2^-j
SN = S0 + (cY(0)+cY(1))*Fr(1, 2)
check("439200 and 219600", S0 == 439200 and SN-S0 == 219600)
lim = SN/sp.sqrt(sp.Rational(11, 6)) - S0/sp.sqrt(sp.Rational(4, 3))
print("  limit of sum n^5 (J_n(sigma_1)-J_n(0)) =", sp.nsimplify(lim), "=", sp.N(lim, 20))
check("limit = 106197.6...", sp.floor(lim*10) == 1061976)
print("  (2pi)^5*limit =", sp.N((2*sp.pi)**5*lim, 12))
# change of J_n on S(Y_0): 2*mu_N/2 with mu_N -> 1/|v_N|
print("  limit of |J_n(sigma_1)-J_n(0)| on S(Y_0), S(Y_1) =", sp.N(1/sp.sqrt(sp.Rational(11, 6)), 10), "(text: >= 0.6)")
# finite-m version: mu_i |v_i| = 1 exactly in the limit h=|P|^2/2, all m
def value(m):
    dN = [Fr(1, 2**j) for j in range(m+1)]
    y0 = [Fr(0)]*(m+2); yN = theta(Fr(1, 2), m+1)
    f = lambda y: sum(cD(j)*dN[j] for j in range(m+1)) + sum(cY(j)*y[j] for j in range(m+2))
    n2 = lambda y: sum(z*z for z in dN)+sum(z*z for z in y)
    return sp.N(sp.Rational(f(yN).numerator, f(yN).denominator)/sp.sqrt(sp.Rational(n2(yN).numerator, n2(yN).denominator))
                - sp.Rational(f(y0).numerator, f(y0).denominator)/sp.sqrt(sp.Rational(n2(y0).numerator, n2(y0).denominator)), 15)
print("  finite m (1,2,3,5,10,20,40):", [value(m) for m in (1, 2, 3, 5, 10, 20, 40)])
# NLS number (Section 37), for completeness
lim4 = 1440*(3/sp.sqrt(sp.Rational(11, 6))-2/sp.sqrt(sp.Rational(4, 3)))
print("  NLS number:", sp.N(lim4, 12), "; sum n^4 D_j =", mom(D(3), 4), " sum n^4 Y_j =", mom(Y(5), 4))
# |v_i|^2 <= 23/12, and 1.385^2
check("23/12 <= 1.385^2", Fr(23, 12) <= Fr(1385, 1000)**2)
print("ALL OK" if ok else "SOME CHECK FAILED")
