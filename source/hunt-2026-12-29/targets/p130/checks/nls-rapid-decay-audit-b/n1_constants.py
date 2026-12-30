# N1: all numerical constants of Sections 4-6, with interval arithmetic (mpmath.iv)
from mpmath import iv, mpf
iv.dps = 40
F = lambda a,b=1: iv.mpf(a)/iv.mpf(b)
s = F(1,1000); c2 = F(1,2000); ln2 = iv.log(iv.mpf(2))
ell = 4*ln2/(15*s*c2)
print("ell in", ell)
assert ell.b < 4*10**5
r = iv.mpf(10**6); M = iv.mpf(2*10**6)
print("2 ell         ", 2*ell, " <= r:", (2*ell).b <= r.a)
print("M/2-2ell      ", M/2-2*ell, " >= 2e5:", (M/2-2*ell).a >= 2*10**5)
B = M/2-ell
print("B = M/2-ell   ", B, ">= 6e5:", B.a >= 6*10**5, " B>=M/4:", B.a >= (M/4).b)
print("s(M/2-2ell-3) ", s*(M/2-2*ell-3), ">=2:", (s*(M/2-2*ell-3)).a >= 2)
print("s(B-3/2)      ", s*(B-F(3,2)), ">=4:", (s*(B-F(3,2))).a >= 4)
print("3/4 ell c2 - log2/(5s) =", F(3,4)*ell*c2 - ln2/(5*s))
# J_n <= 2^{m_n/1000}: log(1+J_n) <= c2 m_n
print("c2/log2 =", c2/ln2, "<= 1/1000:", (c2/ln2).b <= 0.001, " J_{n+1}: 4c2/log2 =", 4*c2/ln2, "<=0.004:", (4*c2/ln2).b<=0.004)
# (29),(30)
ex = F(1,1000)+F(1,30)+F(1,100)
print("exponent (29) =", ex, " <= 1/22:", ex.b <= (F(1,22)).a, " 1/exponent =", 1/ex)
print("22s/2 =", 22*s/2, ">= 1/100;  8*22s =", 8*22*s, ">= 1/7:", (8*22*s).a >= (F(1,7)).b, "; 22/300 =", F(22,300), ">= 1/15:", F(22,300).a >= F(1,15).b)
# (4.4) of [C]: varsigma_0^s = 2^{-m0/30} <= 1-e^{-s}
print("m0 needed for (4.4):", -30*iv.log(1-iv.exp(-s))/ln2)
# exponents of 6.3 (theorem 8), in units of m_n: Q' two parts, Y_200, bad classes with Markov
print("Q' l=0:", -F(1,10), " Q' a>=3:", F(1,10)-F(18,100), " needed: > 0.04-0.01 margin:", F(1,10)-F(18,100)-F(1,100), "<", -F(4,100))
print("Y_200 :", F(1,10)+F(205,1000)-F(12,10)-F(1,100), "<", -F(4,100))
print("bad   :", F(1,10)+F(205,1000)-2+F(4,100)-F(1,100), "< -1 (Markov)")
print("sum_{a>=3} (3*2^{.004m})^a 2^{-(a-2)m/5}: leading exponent", 3*F(4,1000)-F(1,5))
