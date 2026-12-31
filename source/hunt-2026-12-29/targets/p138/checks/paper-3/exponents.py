#!/usr/bin/env python3
"""Exact rational table of the exponents used in Sections 5-10 and 13 (own table, audit 3).

Every line is an inequality lhs < rhs (or <=) between coefficients of the large quantity (m_n, Delta_n, x, m_0 or
log 1/A).  A strictly positive margin means: the inequality holds for m_0 large, additive constants included.
No floating point is used for the decision; floats are printed only for reading.
"""
from fractions import Fraction as F

def dec(s):
    return F(s)

mu = F(1, 1000); g = F(1, 10**4); q = 10**8; M = 10**15; s = F(1, 10); kap = F(1, 25); eps = F(1, 10**5)
ups = F(1, 10**5)                 # Upsilon_n = 2^{ups m_n}
Y = F(3, q)                       # Y_n = 2^{Y m_n}
one = F(1)

rows = []
def chk(place, text, lhs, rhs, strict=True):
    ok = lhs < rhs if strict else lhs <= rhs
    rows.append((ok, rhs - lhs, place, text, lhs, rhs))

# ---------------------------------------------------------------- 5.1 - 5.3
chk("(5.2)", "Y_n^100 < Upsilon_n", 100 * Y, ups)
chk("5.1", "Upsilon_n <= 2^{0.01 Delta_n} (Delta_n >= mu m_n; equality allowed)", ups, dec("0.01") * mu, strict=False)
chk("(5.3)", "1.21/(M-q) <= 1.3/M", F(121, 100) / (M - q), F(13, 10) / M)
chk("(5.3)", "1.3/M <= (1/8)(3/q)", F(13, 10) / M, Y / 8)
chk("(5.3)", "1.3 q/M <= 2e-7", F(13, 10) * q / M, dec("0.0000002"))
chk("(5.5)", "a_i/p_{n',i}: 0.3q+q/2 < M/2", F(8, 10) * q, F(M, 2))
gap = mu / (1 + mu)               # (m_n - m_{n-1})/m_n in the limit
chk("(5.5)", "number of i against s*0.9*(m_n-m_{n-1})", Y, s * F(9, 10) * gap)
chk("(5.6)", "active modes: 0.99 < 1", F(99, 100), one)
chk("5.3", "J >= 8u for close modes: g>0", F(0), g)
# Lemma 5.1
chk("Lemma 5.1", "2g m_{n+1} <= 0.21 Delta_n", 2 * g * (1 + mu), F(21, 100) * mu)
chk("Lemma 5.1", "s*2.4 + Upsilon(0.01) <= 0.28 (per Delta_n)", s * F(24, 10) + F(1, 100), F(28, 100))
chk("Lemma 5.1", "s*(1.2+0.21)+0.01 <= 0.28", s * (F(12, 10) + F(21, 100)) + F(1, 100), F(28, 100))
# ---------------------------------------------------------------- 5.5
xm = 1 / (1 + mu)                 # x^- = m_{n-1} >= (x-1)/(1+mu)
c2 = F(12, 10) + 2 * g + dec("0.0000002")
chk("Lemma 5.5", "u_h^{-1} <= 2^{1.20021 x}", c2, dec("1.20021"))
chk("Lemma 5.5(a)", "case (2),(3), n=0", -6 * dec("0.495") + dec("1.20021") + ups / s, -dec("1.769"))
chk("Lemma 5.5(b)", "case (2),(3), n>=1", -6 * dec("0.495") * xm + dec("1.20021") + ups / s, -dec("1.765"))
chk("Lemma 5.5(b)", "case (1): four letters", -4 * dec("0.495") * xm + ups / s, -dec("1.765"))
chk("Lemma 5.5(c)", "w4 < Y^{1/4}", -dec("2.4") + 3 - 6 * xm + ups / s, -dec("4.79"))
chk("Lemma 5.5(c)", "Y^{1/4}<=w4<Y^{0.4}", -6 * xm + ups / s, -dec("4.79"))
chk("Lemma 5.5(c)", "w4 >= Y^{0.4}", -dec("4.8") + ups / s, -dec("4.79"))
# ---------------------------------------------------------------- 6.2, 6.3
chk("Lemma 6.2(b)", "eps/u^-: -2.448+2.4 (+Y) <= -0.047", -dec("2.448") + dec("2.4") + Y, -dec("0.047"))
chk("Lemma 6.2(b)", "A^kappa: 0.99 kappa < 0.047", F(99, 100) * kap, dec("0.047"))
chk("Lemma 6.2(b)", "d_m d_j e: -2.448+1.2+2g+Y <= -1.2", -dec("2.448") + dec("1.2") + 2 * g + Y, -dec("1.2"))
chk("Lemma 6.2(b)", "d_m^2 e: -1.2-2.448+2(1.2+2g) <= -1.2", -dec("1.2") - dec("2.448") + 2 * (dec("1.2") + 2 * g), -dec("1.2"))
chk("(6.7)", "2.352/(1+mu) < 2.4", dec("2.352") * xm, dec("2.4"))
chk("(6.7)", "0.852/(1+mu)+1.5 < 2.4", dec("0.852") * xm + F(3, 2), dec("2.4"))
chk("(6.8)", "2/M * ... : 1/M < 0.99 kappa/2", F(1, M), F(99, 200) * kap)
chk("Lemma 6.3(a)", "1-2/M > 1-mu/8", -(1 - F(2, M)), -(1 - mu / 8))
chk("Lemma 6.3(b)", "D 2^{-1.2m} << chi_{n+1}", F(1, M) - dec("1.2"), -(1 - mu / 8) * (1 + mu))
chk("Lemma 6.3(b)", "#Lambda (e^2/Q)^s", Y, s / 2 * gap)
chk("Lemma 6.3(b)", "#Lambda (u^+ D)^s < chi^s", Y - s * dec("1.2") + s / M, -s * (1 - mu / 8) * (1 + mu))
chk("(6.11)", "s(1-mu/8)(1+mu)-0.1725 <= -0.0724", s * (1 - mu / 8) * (1 + mu) - dec("0.1725"), -dec("0.0724"))
chk("(6.12)", "-0.0724-0.1725+Upsilon <= -0.2448", -dec("0.0724") - dec("0.1725") + ups, -dec("0.2448"))
chk("6.4 V", "-0.0724+Upsilon <= -0.0723", -dec("0.0724") + ups, -dec("0.0723"))
chk("6.4 V", "-0.0723+Upsilon <= -0.07", -dec("0.0723") + ups, -dec("0.07"))
chk("(6.13)", "0.2385 < 0.239", dec("0.2385"), dec("0.239"))
chk("6.5", "polar: -0.0724+2sg+Upsilon <= -0.0723", -dec("0.0724") + 2 * s * g + ups, -dec("0.0723"))
chk("6.5", "flow: -0.0723+Upsilon <= -0.0722", -dec("0.0723") + ups, -dec("0.0722"))
chk("6.5", "eps=2^{-0.72m}: 10*0.0722 > 0.72", dec("0.72"), dec("0.0722") / s)
chk("6.5", "C Y^4 2^{2g} eps' <= 2^{-0.7}", 4 * Y + 2 * g + ups - dec("0.72"), -dec("0.7"))
# ---------------------------------------------------------------- 7
chk("Lemma 7.1 (beta)", "0.99/(0.99-0.5005) <= 2.03", F(99, 100) / (F(99, 100) - dec("0.5005")), dec("2.03"))
chk("Lemma 7.1 (beta)", "5/(0.99-0.5005) <= 11", F(5) / (F(99, 100) - dec("0.5005")), F(11))
chk("Lemma 7.1 (beta)", "0.5005*2.03 <= 1.02", dec("0.5005") * dec("2.03"), dec("1.02"))
chk("Lemma 7.1 (beta)", "0.5005*11 <= 7 (minus 1/M)", dec("0.5005") * 11, F(7))
chk("Lemma 7.1 (beta)", "K_{n+1} <= A^{-kappa/2}: 1.02/M < 0.99 kappa/2", dec("1.02") / M, F(99, 200) * kap)
chk("(7.1)", "eta_n <= A^kappa: 0.99 kappa < 0.7", F(99, 100) * kap, dec("0.7"))
# ---------------------------------------------------------------- 8.1  (with parameter nu = 0.99 or 0.98999)
def E(nu, letters, extra_x, extra_xm, gg, tt):
    """max over 0<=x'<=x^- of -2.385x' - (letters/2)(nu x^- - 1.2 x')_+  + extra ; x=1, x^-=1/(1+mu)"""
    tau = dec("0.0000002")
    f = lambda xp: -dec("2.385") * xp - F(letters, 2) * max(F(0), nu * xm - dec("1.2") * xp)
    cand = [F(0), nu * xm / dec("1.2"), xm]
    best = max(f(c) for c in cand)
    return best + extra_x + extra_xm * xm + gg * g + tt * tau, [str(round(float(c), 6)) + ":" + str(round(float(f(c)), 6)) for c in cand]
for nu, nm in ((F(99, 100), "Lemma 8.1"), (dec("0.98999"), "Lemma 8.1 in 13.3")):
    e1, c1 = E(nu, 6, F(0), F(0), 6, 3)
    e2, c2_ = E(nu, 4, dec("1.2"), -nu, 8, 3)
    chk(nm, "E_1 (cases (1),(2), e != 0)  candidates x':value " + " ".join(c1), e1 + ups / s, -dec("1.753"))
    chk(nm, "E_2 (case (3))               candidates x':value " + " ".join(c2_), e2 + ups / s, -dec("1.753"))
    chk(nm, "E_1 <= -1.965x", e1, -dec("1.965"))
    chk(nm, "E_2 <= " + ("-1.75386x" if nu == F(99, 100) else "-1.75383x"), e2, -dec("1.75386") if nu == F(99, 100) else -dec("1.75383"))
chk("(8.1)", "order of the break points: 1.2x' <= 2.4x-0.99x^-", dec("1.2") * xm, dec("2.4") - F(99, 100) * xm)
# ---------------------------------------------------------------- 8.2, 8.3
chk("8.2", "(2n+1) 2^{-0.1753} <= 2^{-0.1752-..}", -dec("0.1753"), -dec("0.1752"))
chk("8.2", "0.28 Delta - 0.2448 m <= -0.2 m_{n+1}", dec("0.28") * mu - dec("0.2448"), -dec("0.2") * (1 + mu))
chk("Prop 8.2", "m_n-(1-mu/8)m_{n+1} <= -(1-(1+mu)/8) Delta; +0.28 <= -0.59", dec("0.28") - (1 - (1 + mu) / 8), -dec("0.59"))
chk("Prop 8.2", "induction: -0.59 < -0.1752", -dec("0.59"), -dec("0.1752"))
chk("Prop 8.2", "Chebyshev exponent 0.1752-0.1725 = 0.0027 (>=)", dec("0.0027"), dec("0.1752") - dec("0.1725"), strict=False)
chk("Prop 8.2", "A^{0.002}: 0.99*0.002 < 0.0027", F(99, 100) * dec("0.002"), dec("0.0027"))
# ---------------------------------------------------------------- 9
chk("Lemma 9.1", "C Y eps' <= 2^{-0.7m}", Y + ups - dec("0.72"), -dec("0.7"))
chk("Lemma 9.1", "alpha_n: -0.72+2g+Y+Upsilon <= -0.7", -dec("0.72") + 2 * g + Y + ups, -dec("0.7"))
chk("Lemma 9.3", "-0.7-1.2 <= -1.8", -dec("1.9"), -dec("1.8"))
chk("Lemma 9.3", "d_j e_n, d_m e_n: -2.448+2g+Y <= -1.8", -dec("2.448") + 2 * g + Y, -dec("1.8"))
chk("Lemma 9.4", "X_R: -1.725+2g <= -1.7", -dec("1.725") + 2 * g, -dec("1.7"))
chk("Prop 9.5(b)", "C 2^{-0.7 m_0} <= A^{0.7}: 0.99*0.7 < 0.7", F(99, 100) * dec("0.7"), dec("0.7"))
chk("Prop 9.5(b)", "A^{1/2} against A^{0.7}, A (exponent of A)", -dec("0.7"), -F(1, 2))
chk("Lemma 9.6", "K_{n+1} 2^{-1.8 m_n} << chi_{n+1}", F(1, M) - dec("1.8"), -(1 - mu / 8) * (1 + mu))
# ---------------------------------------------------------------- 10
chk("10.2", "2^{m_n} chi_{n+1} <= 2^{-0.87 Delta}", -(1 - (1 + mu) / 8), -dec("0.87"))
chk("10.2", "Y_{n+1} <= 2^{0.01 Delta_n}", Y * (1 + mu), dec("0.01") * mu)
chk("Lemma 10.2", "0.0026 < 0.0027", dec("0.0026"), dec("0.0027"))
chk("Lemma 10.2", "A^{0.0015}: 0.99*0.0015 < 0.0026", F(99, 100) * dec("0.0015"), dec("0.0026"))
chk("Lemma 10.1", "A^{1/2} and A against A^{1/3}", -F(1, 2), -F(1, 3))
chk("Thm 1", "A^{0.0015} <= A^{1/1000}", dec("0.001"), dec("0.0015"))
# ---------------------------------------------------------------- 13
chk("(13.4)", "tau_n <= A^{1/3}: 1/3 < 1/2-eps", F(1, 3), F(1, 2) - eps)
chk("Lemma 13.1", "1/2-1/10 > 1/3", F(1, 3), F(1, 2) - F(1, 10))
chk("Lemma 13.1", "A^{1/5} log <= A^{1/6}", F(1, 6), F(1, 5))
chk("Lemma 13.1", "A^{eps/2}: eps/2 < eps", eps / 2, eps)
chk("13.1", "10^{-6} < eps/2", F(1, 10**6), eps / 2)
chk("Lemma 13.2", "1-eps-1/2 > 1/3", F(1, 3), 1 - eps - F(1, 2))
chk("Lemma 13.2", "theta_*: 2(1-eps) > 3/2", F(3, 2), 2 * (1 - eps))
chk("(13.6)", "first: 0.99+0.99eps+1.1/M <= 0.99002", F(99, 100) * (1 + eps) + F(11, 10) / M, dec("0.99002"))
chk("(13.6)", "second: 0.99-0.99eps-0.1*Y(1+mu) >= 0.98999", dec("0.98999"), F(99, 100) * (1 - eps) - F(1, 10) * Y * (1 + mu))
chk("(13.6)", "third: 0.99(1-eps) >= 0.98999", dec("0.98999"), F(99, 100) * (1 - eps))
chk("(5.3) in 13.3", "1.21/(M-q-0.1) <= 1.3/M", F(121, 100) / (M - q - F(1, 10)), F(13, 10) / M)
chk("Lemma 5.3 in 13.3", "C_L: 2eps*0.99+2Y <= 3eps", 2 * eps * F(99, 100) + 2 * Y, 3 * eps)
chk("Lemma 5.5(a) in 13.3", "n=0", -6 * dec("0.494995") + dec("1.20021") + ups / s, -dec("1.769"))
chk("Lemma 5.5(b) in 13.3", "n>=1", -6 * dec("0.494995") * xm + dec("1.20021") + ups / s, -dec("1.765"))
chk("6.5 in 13.3", "polar: -0.0724+s(2g+3eps)+Upsilon <= -0.0723", -dec("0.0724") + s * (2 * g + 3 * eps) + ups, -dec("0.0723"))
chk("6.5 in 13.3", "A^{-2eps}Y^8 2^{2g} eps' <= 2^{-0.7}", 2 * eps + 8 * Y + 2 * g + ups - dec("0.72"), -dec("0.7"))
chk("10 in 13.3", "factor (eY)^{A^{1/4}} : 4 A^{1/3} <= A^{1/4}", F(1, 4), F(1, 3))
chk("9.5(b) in 13.3", "|zeta_j| <= A^{2/3} a^{1/2}: 1/2 < 2/3", F(1, 2), F(2, 3))
chk("9.5(c) in 13.3", "4 A^{(1-eps)/2} <= A^{0.4}", F(4, 10), (1 - eps) / 2)

bad = [r for r in rows if not r[0]]
print(f"{len(rows)} inequalities, {len(bad)} violated")
for ok, mar, place, text, l, r in rows:
    print(("ok  " if ok else "BAD ") + f"margin {float(mar):12.4e}  {place:22s} {text}   [{float(l):.8g} | {float(r):.8g}]")
print("\nsmallest positive margins (coefficients of m_n etc.):")
for ok, mar, place, text, l, r in sorted(rows, key=lambda t: t[1])[:16]:
    print(f"  {float(mar):12.4e}  = {mar}   {place}: {text.split('candidates')[0]}")
