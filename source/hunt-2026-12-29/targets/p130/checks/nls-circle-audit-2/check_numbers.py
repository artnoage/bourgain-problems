#!/usr/bin/env python3
"""Exact check (rational arithmetic only) of the numbers of Section 5 of an earlier version (v0)
and of the places in Sections 6-8, 13 where these numbers are used.

Every quantity is 2^E.  E is an affine function of  m = m_n  (or of m^- = m_{n-1}).
'lead' compares the coefficients of m.  A margin is the difference of the coefficients.
The text allows a bounded number of factors Upsilon_n = 2^{1e-5 m_n}; margins are therefore
compared with 1e-5 (coefficients) resp. with s*1e-5 where the s-th powers have been taken.
M enters through theta = 1/M in (0, 1e-15]; all expressions are monotone (affine or Moebius) in theta,
so that the two endpoints are checked.
"""
from fractions import Fraction as F

s = F(1, 10); q = F(10**8); M0 = F(10**15); mu = F(1, 1000); g = F(1, 10000); kap = F(1, 25)
UPS = F(1, 10**5)
rows = []
def chk(name, lhs, rhs, strict=False, need=None):
    """checks lhs <= rhs (or <), prints margin"""
    ok = (lhs < rhs) if strict else (lhs <= rhs)
    margin = rhs - lhs
    okneed = True if need is None else margin >= need
    rows.append((ok and okneed, name, margin, need))
    return ok and okneed

def forM(fn):
    """worst case of fn(M) over M in [M0, infinity): endpoints M0 and 'infinite' (10^60)"""
    return max(fn(M0), fn(F(10**60)), fn(M0*7))

# ---------------------------------------------------------------- 5.1
chk("(5.1) m0 largest integer: 0.99+2 <= 3", F(99,100)+2, 3)
for n in range(0, 60):
    sig = lambda n: F(1,2)+F(1, 2**(n+1)); de = lambda n: F(1, 2**(n+7))
    assert sig(n)-sig(n+1) == 32*de(n)
chk("sigma_n - sigma_{n+1} = 32 delta_n (n<60, exact)", 0, 0)
chk("(5.2) Y_n^100 : 300/q <  1e-5", 300/q, UPS, True)
chk("Upsilon_n <= 2^{0.01 Delta_n} with Delta_n>=mu m_n", UPS, F(1,100)*mu)
# growth of 2^n in terms of m_n:  2^n <= (m_n/m_0)^{log2/log1.001}: polynomial, nothing to check exactly

# ---------------------------------------------------------------- 5.2
chk("(5.3) <j>^{M-q} <= 2^{1.21 m}", F(12,10)+g, F(121,100))
chk("(5.3) 1.21/(M-q) <= 1.3/M", forM(lambda M: F(121,100)/(M-q)*M), F(13,10))
chk("(5.3) 1.3/M <= 3/(8q)", forM(lambda M: F(13,10)/M), 3/(8*q))
chk("(5.3) 1.3 q/M <= 2e-7", forM(lambda M: F(13,10)*q/M), F(2,10**7))
chk("A_n subset Lambda_n^c", F(99,100), F(12,10)+g)
chk("close unit >= u^-", F(12,10)+2*g+F(2,10**7), F(24,10))
chk("crossing point of u_n: 1.2/q = 0.4*3/q", F(12,10)/q, F(4,10)*3/q)
chk("... equality", F(4,10)*3/q, F(12,10)/q)
chk("Y^{-q/2} = 2^{-1.5m}", abs(-3/q*q/2+F(3,2)), 0)
chk("(5.4) -0.9-1.5 = -2.4", abs(-F(9,10)-F(3,2)+F(24,10)), 0)
# (5.5)
chk("(5.5) a_i/p <= <i>^{-M/2}: 0.9 <= (M/2-q/2)*3/q", F(9,10), min((M0/2-q/2)*3/q, 10**9))
chk("(5.5) -1.2 m_n + 0.9 m_{n'} <= -0.3 m_n", -F(12,10)+F(9,10), -F(3,10))
chk("(5.5) m_n - m_{n-1} >= (mu/2) m_n  (coeff. mu/(1+mu) > mu/2)", mu/2, mu/(1+mu), True)
chk("(5.5) 0.9*mu/2 >= 0.4 mu", F(4,10)*mu, F(9,10)*mu/2)
chk("(5.5) number of i times s-th power: 4e-8 - 0.04 mu < 0", F(4,10**8)-s*F(4,10)*mu, 0, True)
chk("(5.5) 3Y_n <= 2^{4e-8 m}", 3/q, F(4,10**8), True)
# ---------------------------------------------------------------- 5.3
t = F(1,3)
chk("a^- > a/4 for A^{1/2}<=1/3", F(1,4), F(1,2)*(1-t))
chk("a^+ < 2a", 1+t, 2)
chk("(a^+-a^-)/2 >= a/4", F(1,4), F(1,2)*(F(1,2)))
chk("(a^+-a^-)/2 <= a/2 for A^{1/2}<=1/3", F(1,2)*(F(1,2)+F(3,2)*t), F(1,2))
chk("(5.6) active: 0.99 < 1", F(99,100), 1, True)
chk("(5.7)=> J >= 0.2 a", F(2,10), F(19,20)*F(1,4))
chk("(5.7)=> J <= 2.1 a", F(21,20)*2, F(21,10))
chk("(5.8) far: a/u <= 2^{-g m}: exponents -(1.2+g)+1.2", -(F(12,10)+g)+F(12,10), -g)
# Lemma 5.1
chk("L5.1 2 g m_{n+1} <= 0.21 Delta_n (coeff.)", 2*g*(1+mu), F(21,100)*mu, True)
m = F(21)
chk("   ... with rounding, m_n = 21", 2*g*((1+mu)*m+1), F(21,100)*mu*m)
chk("L5.1 Y_{n+1}^{1/8} <= Y_n^{0.4}", (1+mu)/8, F(4,10), True)
chk("L5.1 case 1: 1.2+2g <= 2.4", F(12,10)+2*g, F(24,10))
chk("L5.1 case 3: 1.2+0.21 <= 2.4", F(12,10)+F(21,100), F(24,10))
chk("L5.1 total: 0.24+0.021+0.01 <= 0.28", s*F(24,10)+s*F(21,100)+F(1,100), F(28,100))
chk("L5.1 number of new modes: 3(1+mu)/q < 1e-5", 3*(1+mu)/q, UPS, True)
# ---------------------------------------------------------------- 5.4
chk("5.4 Y_{n-1} >= Y_n^{0.4}", F(4,10), 1/(1+mu), True)
chk("L5.2(a)(ii): 3/q - s*0.9*mu/2 <= -3e-5", 3/q - s*F(9,10)*mu/2, -F(3,10**5))
chk("L5.2(a) derivative: 2.4*8/3+1 <= 8", F(24,10)*F(8,3)+1, 8)
chk("L5.2(a) slope psi: 8q/(3 m)  = 1/((1/4-1/8)*3m/q)", abs(1/((F(1,4)-F(1,8))*3/q)-8*q/3), 0)
chk("L5.2(a) close j': 8q(3/(8q)-1.3/M) >= 2.4", F(24,10), 8*q*(3/(8*q)-F(13,10)/M0))
chk("L5.3 u^a <= a/50 for close modes: needs 2^{g m}>=50", 0, g)
chk("L5.3 8 u^a <= J: 8/50 <= 0.2", F(8,50), F(2,10))
chk("L5.3 J <= 200 u^a: 2.1 <= 4", F(21,10), F(200,50))
chk("L5.3 far j, close j': g + 2e-7 < 2g", g+F(2,10**7), 2*g, True)
# ---------------------------------------------------------------- 5.5, amplitudes
chk("(5.11) spectators 0.45 >= 0.99/4", F(99,400), F(45,100), True)
chk("(5.11) far 0.6 >= 0.99/4", F(99,400), F(6,10), True)
chk("(5.11) 2^{-2.4m} <= 2^{-1.4m}<j>^{-q/3}: 3/q*q/3 <= 1", 3/q*q/3, 1)
chk("(5.12) spectators 0.9 >= 0.495", F(495,1000), F(9,10), True)
chk("(5.12) far/close 1.2 - mu/2 >= 0.495", F(495,1000), F(12,10)-mu, True)
# Lemma 5.5 (a)
a1 = -F(297,100)+F(120021,100000)
chk("L5.5 close unit: 1.2+2g+2e-7 <= 1.20021", F(12,10)+2*g+F(2,10**7), F(120021,100000))
chk("L5.5 -2.97 = -6*0.495", abs(-6*F(495,1000)+F(297,100)), 0)
chk("L5.5(a): -2.97+1.20021 = -1.76979", abs(a1+F(176979,100000)), 0)
chk("L5.5(a) s-th power <= -0.1769, margin > Ups*s*3", s*a1, -F(1769,10000), True, 3*s*UPS)
chk("L5.5(a) other cases -1.98", -F(198,100), a1, True)
xm = 1/(1+mu)
chk("x^- >= 0.999 x - 1: 1/1.001 >= 0.999", F(999,1000), xm)
b1 = -F(297,100)*F(999,1000)+F(120021,100000)
chk("L5.5(b) -2.97*0.999+1.20021 <= -1.7668", b1, -F(17668,10000))
chk("L5.5(b) s-th power <= -0.1765", s*b1, -F(1765,10000), True, 3*s*UPS)
chk("L5.5(b) other cases -1.98*0.999", -F(198,100)*F(999,1000), b1, True)
# Lemma 5.5 (c), exponents in units of x = m_l; m_{l-1} >= 0.999 x - 1
xl = F(999,1000)
chk("L5.5(c) r >= Y_{l-1} Y_l^{-0.4} >= Y_l^{1/2}", F(1,2), xl-F(4,10))
chk("L5.5(c) r^q >= 2^{1.5x} >= 2^{1.2x}", F(12,10), q*F(1,2)*3/q)
chk("L5.5(c) e!=0: s*2.4 vs 0.239", -s*F(24,10), -F(239,1000), True, 3*s*UPS)
# e = empty: three regimes of w_4 = Y_l^{t}
def coeff_exp(t):
    """upper exponent (in x) of the coefficient for w_4 = Y_l^t, unused factors = Upsilon, using the weight W"""
    lw4 = 3*t/q                       # log2 w4 / x
    W = min(F(0), 4*q*lw4 - 2*q*3*xl/q)   # log2 of min(1, w4^{4q} w^{-2q}), w>=Y_{l-1}
    if t >= F(4,10):   two = -F(24,10)     # two letters with unit 2^{-2.4x}
    elif t >= F(1,4):  two = -F(12,10) - q*lw4
    else:              two = F(0)
    return -F(24,10) + two + W
worst = max((coeff_exp(F(i,1000)), F(i,1000)) for i in range(0, 1001))
chk("L5.5(c) e=0: coefficient <= 2^{-4.8x} (grid w4=Y^t)", worst[0], -F(48,10))
chk("   regime t<1/4: 0.6-5.994 <= -5.3", F(6,10)-6*xl, -F(53,10))
chk("   regime 1/4<=t<0.4: sup = -5.994", -F(36,10)+F(36,10)-6*xl, -F(48,10))
chk("L5.5(c) sup at quasi-norm level -0.24 -> -0.239", -s*(F(48,10)-F(24,10)), -F(239,1000), True, 3*s*UPS)
# ---------------------------------------------------------------- uses in Section 6
chk("(6.11) s(1-mu/8)(1+mu) <= 0.10009", s*(1-mu/8)*(1+mu), F(10009,100000))
chk("(6.11) 0.10009-0.1725 <= -0.0724", F(10009,100000)-F(1725,10000), -F(724,10000))
chk("(6.12) -0.0724-0.1725 <= -0.2448", -F(724,10000)-F(1725,10000), -F(2448,10000), True, UPS)
chk("L6.2 eps/u^-: -2.448+2.4 = -0.048", -F(2448,1000)+F(24,10), -F(48,1000))
chk("L6.2 -0.048 + 3/q <= -0.047", -F(48,1000)+3/q, -F(47,1000), True)
chk("L6.2 A^kappa: 0.99*kappa <= 0.047", F(99,100)*kap, F(47,1000), True)
chk("L6.3 K_{n+1}: C Y 2^{-0.12m} K^s <= 2^{-0.119m}", 3/q - F(12,100)+s*(1+mu)/(2*M0), -F(119,1000), True)
chk("L6.3 -0.119 <= -(1-mu/8)(1+mu)s", -F(119,1000), -s*(1-mu/8)*(1+mu), True)
chk("L6.3 #Lambda (e^2/Q)^s: 3/q - s*mu/4 < 0", 3/q - s*mu/4, 0, True, UPS)
chk("L6.3(a) 1-2/M > 1-mu/8", 1-mu/8, 1-2/M0, True)
chk("(6.5): -0.0724+Ups <= -0.0723; -0.0723+.. <= -0.07", -F(724,10000)+UPS, -F(723,10000))
chk("(6.13) 0.239 -> 0.2385", -F(239,1000), -F(2385,10000), True)
chk("6.5  2sg + (-0.0724) + Ups <= -0.0723", 2*s*g-F(724,10000)+UPS, -F(723,10000))
# ---------------------------------------------------------------- uses in Section 8
def G(xp):  # x^- = 1, x' = xp
    return max(F(0), F(495,1000)-F(6,10)*xp)
w1 = max(-F(2385,1000)*F(i,2000)-4*G(F(i,2000)) for i in range(0, 2001))
w2 = max(-F(3585,1000)*F(i,2000)-6*G(F(i,2000)) for i in range(0, 2001))
chk("L8.1 -2.385x'-4G <= -1.9676 x^-", w1, -F(19676,10000))
chk("L8.1 -3.585x'-6G <= -2.9576 x^-", w2, -F(29576,10000))
chk("L8.1 first number <= -1.965", -F(19676,10000)*F(999,1000)+F(6,10000), -F(1965,1000), True)
chk("L8.1 second number <= -1.75383", F(120081,100000)-F(29576,10000)*F(999,1000), -F(175383,100000))
chk("L8.1 -0.175383+3/q+3 s Ups <= -0.1753", -F(175383,10**6)+3/q+3*s*UPS, -F(1753,10000), True)
chk("8.2  0.1753 > 0.1752 etc.", -F(1753,10000), -F(1752,10000), True, 3*s*UPS)
chk("8.2  0.28 mu' - 0.2448 -> -0.2(1+mu)", F(28,100)*mu-F(2448,10000), -F(2,10)*(1+mu), True)
chk("8.3  -Delta+ (1+mu)/8 Delta: -0.87", -1+F(1,8)*(1+mu), -F(87,100))
chk("8.3  0.28-0.87 = -0.59", F(28,100)-F(87,100), -F(59,100))
chk("8.3  -0.59 <= -0.1752 (strict)", -F(59,100), -F(1752,10000), True)
chk("8.3  threshold: 0.1752-0.1725 = 0.0027", F(1725,10000)-F(1752,10000), -F(27,10000))
chk("8.3  0.0027/0.99 >= 0.002", F(2,1000)*F(99,100), F(27,10000), True)
# ---------------------------------------------------------------- Gaussian case, Section 13.3
eps = F(1,10**5)
chk("13.3 -0.99+0.99eps+... <= -0.98999", -F(99,100)+eps*F(99,100), -F(98999,100000))
c1 = -6*F(494995,10**6)
chk("13.3 (b): -2.96997*0.999+1.20021 <= -1.7667", c1*F(999,1000)+F(120021,100000), -F(17667,10000))
chk("13.3 (b): s-power <= -0.1765", s*(c1*F(999,1000)+F(120021,100000)), -F(1765,10000), True, 3*s*UPS)
chk("13.3 (a): -2.96997+1.20021 = -1.76976", c1+F(120021,100000), -F(176976,100000))
chk("13.3 (a): s-power <= -0.1769", s*(c1+F(120021,100000)), -F(1769,10000), True, 3*s*UPS)

bad = [r for r in rows if not r[0]]
for r in rows:
    print(("ok  " if r[0] else "BAD ")+f"{r[1]:75s} margin {float(r[2]):.6g}")
print(len(rows), "checks,", len(bad), "failed")
print("worst regime in L5.5(c):", float(worst[0]), "at w_4 = Y^", float(worst[1]))
