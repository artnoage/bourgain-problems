#!/usr/bin/env python3
"""Exact rational check of the exponent inequalities used in Sections 5-8 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md.

All exponents are homogeneous piecewise linear functions of (m0, x), x = m_n >= m0.
We put m0 = 1 (homogeneity) and test an inequality  lhs(x) - rhs(x) >= margin  at all break points and
through the slope at infinity.  Additive constants, and factors Upsilon = 2^(1e-6 x), are absorbed by a
strictly positive margin * x  (printed), because m0 may be taken large.
"""
from fractions import Fraction as F
import sys

def D(s):
    return F(s)

mu, g, s, gam = D('1/1000'), D('1/10000'), D('1/10'), D('1/25')
q = F(10**8); M = F(10**15)
Yexp = 3/q                      # Y_n = 2^(Yexp*m_n)
Ups = D('1/1000000')            # Upsilon_n = 2^(Ups*m_n)

Sstar = lambda x: max(D('0.6') + D('1.1')*x, D('1.4')*x)
SV    = lambda x: D('1.59998')*x + D('0.98')
SE    = lambda x: 2*Sstar(x) - D('1.08')*x

BP = [F(1), F(2), D('2.1'), D('2.103'), F(5,2), F(3), F(10), F(100), F(1000), F(10**6), F(10**12)]
def fine(lo, hi, k=400):
    lo, hi = F(lo), F(hi)
    return [lo + (hi-lo)*i/k for i in range(k+1)]

ok = True
def check(name, f, lo=1, hi=None, extra=()):
    """f(x) >= 0 for lo <= x <= hi (hi=None: infinity).  Prints min f(x)/x on a grid containing all break points."""
    global ok
    lo = F(lo)
    top = F(hi) if hi is not None else F(10**12)
    pts = sorted(set([p for p in BP if lo <= p <= top] + fine(lo, min(top, F(12)))
                     + [lo, top] + [F(e) for e in extra if lo <= F(e) <= top]))
    vals = [(f(p)/p, p) for p in pts]
    m, p = min(vals)
    good = m > 0
    ok &= good
    print(f"{'ok ' if good else 'BAD'} {name:86s} min (lhs-rhs)/x = {float(m): .7f} at x/m0 = {float(p):g}")

print("--- Section 5.1, 5.2")
check("Y^30 <= Upsilon with room", lambda x: Ups*x - 30*Yexp*x)
check("(5.4) |j| <= 2^(1.1 m/M) <= Y^(1/16)", lambda x: Yexp/16*x - D('1.1')/M*x)
check("(5.4) |j|^q <= 2^(2e-7 m)", lambda x: D('2e-7')*x - q*D('1.1')/M*x)
check("(5.4) |j|^(M-q) <= 2^(1.0101 m) gives |j| <= 2^(1.1 m/M)", lambda x: D('1.1')/M*x - D('1.0101')/(M-q)*x)
check("p_{n,i} <= 2^(-1.6 m): 0.1 + (q/2)*Yexp - 1.6 = 0 (shifted)", lambda x: D('1e-12')*x + (D('0.1')+q/2*Yexp-D('1.6'))*x)
print("--- (6.6)")
check("S_E - 1.6x - 0.12x >= 0 (shifted by 1e-12)", lambda x: SE(x)-D('1.72')*x + D('1e-12')*x)
check("S_E - 1.6x - 0.24 m0 >= 0 (shifted)", lambda x: SE(x)-D('1.6')*x-D('0.24')+D('1e-12')*x)
check("S_E >= 2.32 m0 (shifted)", lambda x: SE(x)-D('2.32')+D('1e-12')*x)
check("S_* - 1.032x >= 0.368x (shifted)", lambda x: Sstar(x)-D('1.4')*x+D('1e-12')*x)
check("S_V >= S_* + 0.18x", lambda x: SV(x)-Sstar(x)-D('0.18')*x)
print("--- Lemma 5.6")
check("(a) 1.98 m0, 2.97-1.0102002 against 1.95 m0", lambda x: min(D('1.98'), D('2.97')-D('1.0102002'))*x-D('1.95')*x-20*Yexp*x-Ups*x)
xm = lambda x: x/(1+mu)
check("(b) |kappa|>=6, e=0: min(1.98x-, 2.97x- -1.0102002x) >= S_*+0.03x",
      lambda x: min(D('1.98')*xm(x), D('2.97')*xm(x)-D('1.0102002')*x)-Sstar(x)-D('0.03')*x-Ups*x-20*Yexp*x)
check("(b) |kappa|=4, e=0, x<=2.103 m0",
      lambda x: min(D('1.98')*xm(x), D('1.98')*xm(x)+D('0.99')-D('1.0102002')*x, D('0.99')*xm(x)+D('0.99'))-Sstar(x)-D('0.03')*x-Ups*x-20*Yexp*x, 1, D('2.103'))
check("(b) e != 0: 1.98x- >= S_* + 0.03x", lambda x: D('1.98')*xm(x)-Sstar(x)-D('0.03')*x-Ups*x)
check("(c) w4 >= Y^0.2: 3.2x+0.99m0 against 1.6x + S_V", lambda x: D('3.2')*x+D('0.99')-D('1.6')*x-SV(x)-Ups*x)
check("(c) Y^(1/8)<=w4<Y^0.2: 0.8x+6x-", lambda x: D('0.8')*x+6*xm(x)-D('1.6')*x-SV(x)-Ups*x)
check("(c) w4<Y^(1/8): 0.1x+6x-", lambda x: D('0.1')*x+6*xm(x)-D('1.6')*x-SV(x)-Ups*x)
check("(c) e={1}: 1.6x+0.99m0 >= S_V", lambda x: D('1.6')*x+D('0.99')-SV(x)-Ups*x)
check("(c) e={1,2}: 3.2x >= S_V", lambda x: D('3.2')*x-SV(x)-Ups*x)
check("(d) 2^(-m_{l-1}/4) <= zeta^2", lambda x: xm(x)/4-D('0.2')*x)
print("--- Lemma 5.1 / 5.2 / 5.3")
Del = lambda x: mu*x
check("L^s: 2g m_{n+1} <= 0.21 Delta", lambda x: D('0.21')*Del(x)-2*g*(1+mu)*x)
check("L^s <= 2^(0.16 Delta): max(1.0102,1.6,1.01+0.21) s", lambda x: D('0.16')*Del(x)*D('1.0000001')-s*max(D('1.0102'),D('1.6'),D('1.22'))*Del(x))
check("C(1+Y_{n+1}) <= 2^(0.001 Delta) (Ups <= 0.001 mu, shifted)", lambda x: D('0.001')*Del(x)-Ups*x+D('1e-15')*x)
check("5.3: 2 s g + Ups: from 0.0368 to 0.0367", lambda x: D('0.0368')*x-2*s*g*x-Ups*x-D('0.0367')*x)
print("--- Lemma 6.2")
check("T**: 0.036/100 >= s*0.0035", lambda x: D('0.00036')*x-s*D('0.0035')*x)
check("S_V + 0.0035x >= 1.603x + 0.98m0", lambda x: SV(x)+D('0.0035')*x-D('1.603')*x-D('0.98'))
check("zeta = 2^(-0.1x) <= u^-(n0) = 2^(-1.6x/100)", lambda x: D('0.1')*x-D('0.016')*x)
check("zeta^2/u^- <= zeta", lambda x: D('0.2')*x-D('0.016')*x-D('0.1')*x)
check("zeta^3/(u^-)^2 <= zeta * zeta^(1/4)", lambda x: D('0.3')*x-D('0.032')*x-D('0.125')*x)
check("Y_{n0} <= zeta^(-1/4)", lambda x: D('0.025')*x-Yexp*x/100)
check("(2A^(1/27))^10 <= A^0.365: 10/27-0.365", lambda x: (F(10,27)-D('0.365'))*x)
check("zeta^(1/2) <= 2^(-5 m0) <= A^0.36 (x>=100)", lambda x: D('0.05')*x-D('0.36')*D('0.99'), 100)
print("--- Lemma 6.3")
t = 1-1/(1+mu)       # (m_n - m_{n-1})/m_n
check("t >= mu/2", lambda x: t*x-mu/2*x)
check("(b) E: S_E-1.6x-Yexp x >= 0.23 m0", lambda x: SE(x)-D('1.6')*x-Yexp*x-D('0.23'))
check("(b) E: S_E-1.6x-Yexp x >= 0.11 x", lambda x: SE(x)-D('1.6')*x-Yexp*x-D('0.11')*x)
check("(b) T**: 1.603-1.6-Yexp >= 0.002", lambda x: D('0.003')*x-Yexp*x-D('0.002')*x)
check("0.22 m0 > gamma*0.99 m0 ", lambda x: D('0.22')-gam*D('0.99'), 1, 1)
check("eps/u_*: 1.59998-1.0102-Y >= 0.5", lambda x: (D('1.59998')-D('1.0102')-Yexp-D('0.5'))*x)
check("u+ eps/u_*^2: 1.01+1.59998-2.0204 >= 0.5", lambda x: (D('1.01')+D('1.59998')-D('2.0204')-D('0.5'))*x)
check("(6.9) 1.60002x' <= 1.599x", lambda x: D('1.599')*x-D('1.60002')*xm(x))
check("(6.9) 0.10002x'+1.5x <= 1.59993x", lambda x: D('1.59993')*x-D('0.10002')*xm(x)-D('1.5')*x)
check("(6.9) 1.59993x+Ups+16Y <= 1.6x+0.002x", lambda x: D('1.602')*x-D('1.59993')*x-Ups*x-16*Yexp*x)
check("(6.9) d_kappa d_h: 8Y+2e-5 <= 0.002", lambda x: (D('0.002')-8*Yexp-D('2e-5')-Ups)*x)
print("--- (6.10), Lemma 6.4")
check("(6.10) (0.5005 m - 0.99 (m-m0)) <= m0", lambda x: F(1)-(D('0.5005')*x-D('0.99')*(x-1)))
chi = (1-mu/8)*(1+mu)
print("      (1-mu/8)(1+mu) =", float(chi))
check("1-2/M > (1-mu/8): (a)", lambda x: (1-2/M)*x-(1-mu/8)*x)
check("(b) 1.01-0.004 > 1.0009", lambda x: (D('1.006')-D('1.0009'))*x)
check("chi_{n+1} >= 2^(-1.0009 m)", lambda x: (D('1.0009')-chi)*x)
check("(b) Y_n Q_n^(-s): s mu/40 > Yexp", lambda x: (s*mu/40-Yexp)*x)
check("(b) Y_n (u+ D_n)^s <= chi^s", lambda x: (s*D('1.006')-Yexp-s*D('1.0009'))*x)
check("(b) K Y_n^2 <= D^(1/2)", lambda x: (D('0.002')-D('0.5005')/M-2*Yexp)*x)
print("--- Lemma 6.5")
check("a_a a^4 <= 2^(-2.07 m0): 2.079(1-4/M) > 2.07", lambda x: D('2.079')*(1-4/M)-D('2.07'), 1, 1)
check("negligible: 2.07 > 1.98+0.01", lambda x: D('2.07')-D('1.99'), 1, 1)
check("e_n': 2.2 > 1.99", lambda x: D('2.2')-D('1.99'), 1, 1)
check("e_n': min(2.3, 1.59998x) - 4Y >= 2.2 for x>=1 (max of both)", lambda x: max(D('2.3'), D('1.59998')*x)-4*Yexp*x-D('2.2'))
check("first generation: 1.0008x - 4Yx > 1.99 m0 for x>=2.1", lambda x: D('1.0008')*x-4*Yexp*x-D('1.99'), D('2.1'))
check("chi: 1.000874875 > 1.0008", lambda x: (chi-D('1.0008'))*x)
print("      smallest x/m0 for which the comparison with chi works:", float(D('1.98')/chi))
print("      smallest x/m0 for which a_a < A^2:                    ", float(D('1.98')/D('0.99')))
print("      0.45^2/4 =", 0.45**2/4, " 1/22 =", 1/22, " 1/25 =", 1/25)
print("--- (6.13), 6.5, 6.6")
check("(6.13) 1.0009+0.03 <= 1.032", lambda x: (D('1.032')-D('1.0309'))*x)
check("E_n: 2S_*-1.062x >= 2S_*-1.08x + Ups/s", lambda x: (D('0.018')-Ups/s)*x)
check("T_n in E_n: S_V >= S_* - 0.03x", lambda x: SV(x)-Sstar(x)+D('0.03')*x)
check("(6.14) 0.0365-Ups >= 0.036", lambda x: (D('0.0005')-Ups)*x)
check("6.6: 0.365 -> 0.36 -> 0.3 with Y^4 2^(2g)", lambda x: (D('0.36')-4*Yexp-2*g-Ups-D('0.3'))*x)
print("--- Section 7")
check("(7.1) 0.01 m/M >= 3 for m >= M^2 (in units of m0=M^2)", lambda x: D('0.01')*x*M-3-1/M, 1)
check("(3) 0.4895 m <= 0.99 m0 + 5M  => m <= 2.03 m0", lambda x: D('2.03')-D('0.99')/D('0.4895'), 1, 1)
check("(3) A^(gamma/2) K <= 1", lambda x: gam/2*D('0.99')-D('1.02')/M, 1, 1)
print("--- Lemma 8.1")
def G(x, xp): return max(F(0), D('0.495')*xm(x)-D('0.505')*xp)
def S1(nu, Sp, x, xp): return Sp(xp)+(nu-2)*G(x, xp)
def S2(nu, Sp, x, xp): return Sp(xp)+D('1.01')*xp-D('1.0102002')*x+nu*G(x, xp)
for nu, hi in ((6, None), (4, D('2.103'))):
    for nm, Sp in (("S_E", SE), ("S_V", SV)):
        worst = None
        xs = fine(1, D('2.103') if nu == 4 else 8, 300) + ([] if nu == 4 else [F(20), F(100), F(10**4)])
        for x in xs:
            top = xm(x)
            if top < 1: top = F(1)
            # break points in x': where G vanishes, x' = 2 m0, ends
            cand = fine(1, top, 60) + [D('0.495')*xm(x)/D('0.505'), F(2)]
            for xp in cand:
                if xp < 1 or xp > top: continue
                v = (min(S1(nu, Sp, x, xp), S2(nu, Sp, x, xp))-Sstar(x)-D('0.05')*x)/x
                if worst is None or v < worst[0]: worst = (v, x, xp)
        good = worst[0] > 0; ok &= good
        print(f"{'ok ' if good else 'BAD'} (8.2) nu={nu} {nm}: min(S1,S2)-S_*-0.05x >= 0   min/x = {float(worst[0]):.5f} at x={float(worst[1]):.4f}, x'={float(worst[2]):.4f}")
check("(8.3) S_E(x)-1.7D-S_*(x+D)-0.02(x+D) > 0", lambda x: SE(x)-D('1.7')*mu*x-Sstar(x*(1+mu))-D('0.02')*x*(1+mu))
check("Prop 8.2: -1+1/8(1+mu)+0.17 <= -0.7", lambda x: 1-(1+mu)/8-D('0.17')-D('0.7'), 1, 1)
print()
print("ALL OK" if ok else "SOME INEQUALITY FAILS")
sys.exit(0 if ok else 1)
