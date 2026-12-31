#!/usr/bin/env python3
"""Exact check of the numerical inequalities of Section 34 (own derivation, not the author's script).
Rational arithmetic (fractions.Fraction); transcendental quantities with Arb balls (python-flint)."""
from fractions import Fraction as F
from flint import arb, ctx
import sys
ctx.prec = 200
fails = []

def ok(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name + ("   " + info if info else ""))
    if not cond:
        fails.append(name)

def A(x):                      # Fraction -> arb
    x = F(x)
    return arb(x.numerator) / arb(x.denominator)

def sq_le(a, b):               # a <= sqrt(b), a,b rational
    return a <= 0 or a * a <= b
def sq_ge(a, b):               # a >= sqrt(b)
    return a >= 0 and a * a >= b

d = lambda s: F(s)

# ---------------------------------------------------------------- 34.1
ok("D2: 4/3+1/4+1/3 = 23/12", F(4, 3) + F(1, 4) + F(1, 3) == F(23, 12))
ok("D2: sqrt(23/12) <= 1.385", sq_ge(d("1.385"), F(23, 12)))
c1 = F(1, 160**4); c2 = c1 / 10**4; cs = c1 * c2**2 / 10**9
print("     c1 =", float(c1), " c2 =", float(c2), " c_* =", float(cs))
ok("delta_* <= 0.029", 13**3 * F(1, 10**8) <= d("0.029")**3, f"13*(1e-8)^(1/3) = {13*1e-8**(1/3):.6f}")
# smallest m for which (A4) is consistent (Lambda = 1): 2^-m <= c_* K^-15 sqrt(w), sqrt(w) <= 1e-8/K
m = 1
while F(1, 2**m) > cs * F(1, (m + 2)**15) * F(1, 10**8 * (m + 2)):
    m += 1
print("     (A4) with Lambda=1 needs m >=", m)

# ---------------------------------------------------------------- 34.2
ok("(34.5) 0.98 <= sqrt(0.98)", sq_le(d("0.98"), d("0.98")))
ok("(34.5) sqrt(1.02) <= 1.02", sq_ge(d("1.02"), d("1.02")))
ok("a_i >= 0.979", sq_le(d("0.979") + d("0.01"), d("0.98")))
ok("a_i <= 1.02", sq_ge(d("1.02") - d("0.01"), d("1.02")), f"sqrt(1.02)+0.01 = {1.02**0.5+0.01:.7f}")
ok("mu_i >= 0.70", d("0.979") / d("1.385") >= d("0.70"), f"{float(d('0.979')/d('1.385')):.5f}")
ok("(34.6) factor: 1.02/0.99 <= 1.04", d("1.02") / d("0.99") <= d("1.04"))
ok("(34.7) 2u+4w <= 6u, 6e-3 = 0.006", 6 * F(1, 1000) == d("0.006"))

# ---------------------------------------------------------------- Lemma 34.3
lip = d("0.005")               # Lipschitz constant of sqrt V : sqrt(1e-4)/2
ok("Lipschitz constant of sqrt(V)", F(1, 100) / 2 == lip)
# lower: V >= G - 2 lip sqrt(G)|b| >= G - lip (G + |b|^2)
ok("(34.8) lower", 1 - lip == d("0.995") and lip == d("0.005"))
# upper: (sqrtG + lip|b|)^2 <= (1+t) G + (1+1/t) lip^2 |b|^2,  t = 0.01
t = d("0.01")
ok("(34.8) upper", (1 + 1 / t) * lip**2 <= d("0.003"), f"{float((1+1/t)*lip**2)}")
Gm = d("0.006")
Ymax = d("0.99") * Gm + d("0.07") * 2
ok("(a) Y <= 0.146", Ymax <= d("0.146"), f"{float(Ymax)}")
taumax = d("0.8") * d("0.146")
ok("(a) tau <= 0.117", taumax <= d("0.117"), f"{float(taumax)}")
ok("(a) quadratic coefficient 0.505+0.005", d("1.01") / 2 + lip == d("0.51"))
ok("(a) -0.0979 + 0.51/50 = -0.0877", -d("0.0979") + d("0.51") / 50 == -d("0.0877"))
ok("(a) 1.02 + 0.51*0.117 <= 1.25", d("1.02") + d("0.51") * d("0.117") <= d("1.25"))
ok("(a) total <= 1/2", -d("0.0877") + d("0.07") <= 0 and d("0.99") - d("0.995") <= 0)
# beta.v = chi/10 + tau(1-chi), tau = .792 G + .056 chi ; chi in [0,2], G in [0,.006]
cG = d("0.792"); cX = F(1, 10) + d("0.056") - (d("0.792") * Gm + d("0.056") * 2)
ok("(a) beta.v >= 0.79 G + 0.039 chi", cG >= d("0.79") and cX >= d("0.039"), f"{float(cG)}, {float(cX)}")
ok("(a) >= (1/50)(chi+G)", d("0.79") >= F(1, 50) and d("0.039") >= F(1, 50))
ok("(b) 0.495-0.003 = 0.492", d("0.99") / 2 - d("0.003") == d("0.492"))
ok("(b) 1.01/0.979 <= 1.04", d("1.01") / d("0.979") <= d("1.04"))
ok("(b) (1/2)/1.02*0.492 >= 0.24", F(1, 2) / d("1.02") * d("0.492") >= d("0.24"))
ok("(b) 1/(4*0.24) <= 1.05", 1 / (4 * d("0.24")) <= d("1.05"))

# ---------------------------------------------------------------- Lemma 34.4
# |xi|^2 <= (m+2) r_e^2 + (m+1)/100 <= K/25 for r_e <= 1/(20K), K >= 3:   K/(400K^2) + K/100 <= K/25
ok("|xi|^2 <= K/25", all(F(1, 400 * K) + F(K - 1, 100) <= F(K, 25) for K in range(3, 2000)))
# 1-cos t >= 0.4 t^2 on [-1,1]: (1-cos t)/t^2 is decreasing on (0,pi]; value at t=1
ok("1-cos t >= 0.4 t^2 for |t|<=1", (1 - arb(1).cos()) > A(d("0.4")), str(1 - arb(1).cos())[:14])
ok("(a) case 1: 0.4/4 = 1/10 >= 1/40", d("0.4") / 4 == F(1, 10))
ok("(a) case 2: 1/(4*5) = 1/20, half of it 1/40", F(1, 4 * 5) / 2 == F(1, 40))
ok("(b) delta^2 = 3 * 2 eta", 3 * 2 == 6)
ok("(b) |a|,|b| <= 0.2 + r_e <= 1/4 (r_e<=1/60); B_m: 0.1+2r_e", d("0.2") + F(1, 60) <= F(1, 4) and d("0.1") + 2 * F(1, 60) <= F(1, 4))
# (34.12), first case: |b+sb'| in [|b|/2, 3|b|/2], 3/8 <= 1 ; 0.4/4 = 0.1
ok("(34.12) case x <= |b|/4", d("0.4") / 4 >= d("0.009") and F(3, 8) <= 1)
# second case: 1-|sin x|/x >= 0.15 min(1,x^2).  x<=1: sin x/x <= 1-x^2/6+x^4/120 -> >= (1/6-1/120)x^2
ok("(34.12) x<=1: 1/6-1/120 >= 0.15", F(1, 6) - F(1, 120) >= d("0.15"))
one = arb(1)
ok("(34.12) x>=1: 1-sin(1)>=0.15 and 1-1/pi>=0.15", (1 - one.sin()) > A(d("0.15")) and (1 - 1 / arb.pi()) > A(d("0.15")))
ok("(34.12) 0.15/16 >= 0.009", d("0.15") / 16 >= d("0.009"), f"{float(d('0.15')/16)}")
ok("(b) sqrt(6000) <= 80", 6000 <= 80**2)
ok("(b) 0.2 a^2 - delta^2/2 >= 0.15 a^2 if a^2 >= 10 delta^2", d("0.2") - F(1, 20) >= d("0.15"))
ok("(b) 0.0045 b^2 - delta^2/2 >= 0.004 b^2 if b^2 >= 1000 delta^2", d("0.0045") - F(1, 2000) >= d("0.004"))
ok("(b) 1/0.0006 <= 1700, 1700 <= 7^4", 1 / (d("0.15") * d("0.004")) <= 1700 and 1700 <= 7**4 and 7 <= 80)
ok("(b) r <= r/2 + 80 K eta^(1/4) -> eta >= r^4/(160K)^4", c1 == F(1, 160**4))
ok("(c) c2 = 1e-4 c1, 1/40 >= c2, 2K r_e <= 1/10", c2 == c1 / 10**4 and F(1, 40) >= c2 and F(2, 20) == F(1, 10))
ok("(c) 1/40 >= c1 r1^2", F(1, 40) >= c1)

# ---------------------------------------------------------------- Lemma 34.5
# |tau| <= sqrt(K) (r_e sqrt u + sqrt w/10), K u <= 1e-3, r_e<=1/60, K^(1/2) sqrt w <= 1e-8
ok("|tau| <= 1/100", sq_le(F(1, 1), 1) and (F(1, 60)**2 * F(1, 1000)) <= F(1, 1000)**2 and F(1, 1000) + F(1, 10**9) <= F(1, 100),
   f"(1/60)*sqrt(1e-3) = {(1/60)*1e-3**.5:.6f}")
# int G <= K Lam [ (1/6) + 8/3 ] sqrt u |e|^2 + (8/3) sqrt w |y|^2
ok("int G <= 3 K Lam (...)", F(1, 6) + F(8, 3) <= 3)
tot = 2 * (2 / d("0.99") + 3 * d("1.01"))
ok("excess of one half <= 25 K Lam (...)", tot <= 25, f"{float(tot)}")
ok("E_+ on G <= 25.3 K Lam sqrt w", 25 * (1 + F(1, 100)) <= d("25.3"))

# ---------------------------------------------------------------- Lemma 34.6
ok("two times 25.3 <= 51", 2 * d("25.3") <= 51)
ok("|dV/dX| <= 9 K Lam u: sqrt5 + 2(sqrt2+sqrt3) <= 9", (arb(5).sqrt() + 2 * (arb(2).sqrt() + arb(3).sqrt())) < 9, str(arb(5).sqrt() + 2 * (arb(2).sqrt() + arb(3).sqrt()))[:12])
ok("|X'| <= 1.02", sq_ge(d("1.02") - d("0.01"), d("1.02")))
ok("2/1.02 >= 1 (sigma-length >= L_1)", 2 / d("1.02") >= 1)
ok("max |P-P_i| <= 2.02", sq_ge(d("1.01"), d("1.02")))
ok("8*51/0.495 <= 825 <= 9.4^3", 8 * 51 / d("0.495") <= 825 and 825 <= d("9.4")**3, f"{float(8*51/d('0.495')):.3f}, 9.4^3 = {float(d('9.4')**3):.2f}")
ok("z' >= 1/2", d("0.70") - d("0.01") - d("0.029") - d("0.01") >= F(1, 2))
ok("(N+1) 4 pi 2^m <= 4 pi 4^m", all(2**(m - 1) + 1 <= 2**m for m in range(1, 200)))

# ---------------------------------------------------------------- Step 1
r1sq = lambda K, L: c2 / (5000 * K**5 * L)
for K, L in [(3, 1), (10, 1), (302, 1), (302, 10**6)]:
    K = F(K); L = F(L)
    ok(f"new sum: 100 K Lam r1^2 = (c2/50) K^-4  (K={K},L={L})", 100 * K * L * r1sq(K, L) == c2 / 50 / K**4)
    lhs = F(1, 25) * c1 / K**4 * r1sq(K, L)**2
    ok("    (1/25) c1 K^-4 r1^4 = c1 c2^2/(6.25e8) K^-14 Lam^-2", lhs == c1 * c2**2 / (625 * 10**6) / K**14 / L**2)
    ok("    it is < (1/50) c2 K^-4", lhs < c2 / 50 / K**4)
    lin = d("0.21") * K * cs / K**15 / L**2        # times sqrt w
    ok("    0.21 K 2^-m < both", lin < lhs and lin < c2 / 50 / K**4, f"ratio lhs/lin = {float(lhs/lin):.3f}")
ok("linear term: 1.05/5 = 0.21", d("1.05") / 5 == d("0.21"))
ok("Step 2: 1.02/0.98*2 <= 3", 2 * d("1.02") / d("0.98") <= 3)
print("\nfailures:", fails)
sys.exit(1 if fails else 0)
