"""Version 2: (i) printed digits of 8.5 = correct roundings of fcoins_v2.txt; (ii) m_EN at the six coins of (A),(B) and F_4^* != 0 (exact);
(iii) the regimes of Part 7 lie in the smaller domain Im L>-1/2, |tL|<eps/2 (Case I), |t^2L|<eps/2 (Case II); size of the remainder of (6.20)/Prop. 6.3
against the decisive term; on which side of |t|=1/(2|L|) the regime lies."""
import re
from decimal import Decimal as Dc
from fractions import Fraction as Fr
import mpmath as mp
bad = n = 0
for l in open('fcoins_v2.txt'):
    m = re.match(r'\s+(\S+(?: \S+)?)\s+(\S+)\s+printed (\S+)', l)
    if not m or m.group(3) == '0': continue
    x, s = Dc(m.group(2)), m.group(3); mant, _, e = s.lower().partition('e'); d = len(mant.partition('.')[2]); u = Dc(10)**(int(e or 0) - d)
    n += 1; ok = abs(x - Dc(s)) <= u/2*Dc('1.0000001'); bad += not ok
    if not ok: print("not a rounding:", l.strip())
print("(i) real numbers compared: %d, not correct roundings: %d" % (n, bad))
class Q2:                                             # Gaussian rationals
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __sub__(s, o): return Q2(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return Q2(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    def __repr__(s): return "(%s)+(%s)i" % (s.a, s.b)
h = Q2(Fr(1, 2)); A = (Q2(1, -3), Q2(Fr(-14, 9), 2)); B = (Q2(1, 3), Q2(Fr(9, 5), Fr(-12, 5)))
for nm, (uE, uN), g in (("SS+", A, Fr(13, 8)), ("SS-", A, Fr(29, 8)), ("EE+", A, Fr(-24, 25)), ("EE-", A, Fr(8, 5)), ("B>", B, Fr(718, 245)), ("B<", B, Fr(-18, 5))):
    m = h*Q2(g)*uN - h*Q2(g)*uE; print("(ii) %-4s m_EN = %s   (= gamma/2 * (%s))" % (nm, m, uN - uE)); assert m.a != 0 or m.b != 0
mp.mp.dps = 40; I = mp.mpc(0, 1)
def solve(p, q, c, k):                                 # t^p L^q = c, t=e^L
    rhs = mp.log(c) + 2*mp.pi*I*k; L = rhs/p
    for _ in range(400): L = (rhs - q*mp.log(L))/p
    return L
def power(th, x): return mp.mpc(x, mp.sqrt(mp.e**(-2*th*x) - x*x))
print("(iii) regime: Re L, Im L, |tL|, |t^2L|, |tL|<1/2 ?, (|t|^4 log^4|t|)/(decisive term)")
f = lambda v: mp.nstr(v, 3)
for nm, Ls, dec in (("|L|=|t|^(-1/40), k=3: |t|^3/|L|", [power(mp.mpf(1)/40, x) for x in (-400, -600, -800)], lambda t, L: t**3/L),
                    ("|L|=|t|^(-1/40), k=5: |t|^3|L|", [power(mp.mpf(1)/40, x) for x in (-400, -600, -800)], lambda t, L: t**3*L),
                    ("1/(tL^2)=1: |t|^3", [solve(1, 2, 1, k) for k in (10**6, 10**9, 10**12)], lambda t, L: t**3),
                    ("tL^3=1: |t|^2", [solve(1, 3, 1, k) for k in (10**6, 10**9, 10**12)], lambda t, L: t**2),
                    ("t^2L=.02: .02|t|^3", [solve(2, 1, mp.mpf('.02'), k) for k in (10**9, 10**12, 10**15)], lambda t, L: t**3*mp.mpf('.02'))):
    print("   " + nm)
    for L in Ls:
        t, a = mp.e**L.real, abs(L); print("      %s %s  %s %s  %s  %s" % (f(L.real), f(L.imag), f(t*a), f(t*t*a), t*a < .5, f(t**4*abs(L.real)**4/dec(t, a))))
