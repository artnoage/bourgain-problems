"""Exact re-computation of the integer data and of the limits in 35.2, 36.7, 37 (independent of the author's script)."""
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt, pi
import itertools
mp.dps = 40

A = [0, 4, 7, 11]
B = [1, 2, 9, 10]
for r in range(6):
    print("r", r, sum(a**r for a in A), sum(b**r for b in B), sum(a**r for a in A) - sum(b**r for b in B))


def q(t):
    d = {}
    for a in A:
        d[t + a] = d.get(t + a, 0) + 1
    for b in B:
        d[t + b] = d.get(t + b, 0) - 1
    return d


def mom(d, r):
    return sum(c * n**r for n, c in d.items())


for t in range(-50, 200):
    d = q(t)
    assert [mom(d, r) for r in range(4)] == [0] * 4
    assert mom(d, 4) == 720
    assert mom(d, 5) == 3600 * t + 19800

D = lambda j: {n: 2 * c for n, c in q(24 * j + 1).items()}
Y = lambda j: {n: 2 * c for n, c in q(24 * j + 13).items()}
print("S(D_0)", sorted(D(0)), "S(Y_0)", sorted(Y(0)), "s_0", 6)
supp = []
for j in range(6):
    supp += list(D(j)) + list(Y(j)) + [24 * j + 6]
assert len(supp) == len(set(supp))
for j in range(8):
    assert mom(D(j), 5) == 172800 * j + 46800
    assert mom(Y(j), 5) == 172800 * j + 133200
    assert mom(D(j), 4) == 1440 == mom(Y(j), 4)
    assert sum(c * c for c in D(j).values()) == 32

# limits
s_n5_0 = 172800 * 2 + 46800 * 2
s_n5_y = Fr(133200, 2) + Fr(172800 + 133200, 2)
print("n^5 sums", s_n5_0, s_n5_y)
val5 = (s_n5_0 + s_n5_y.numerator / mpf(s_n5_y.denominator)) / sqrt(mpf(11) / 6) - s_n5_0 / sqrt(mpf(4) / 3)
print("limit n^5:", val5)
val4 = 1440 * (3 / sqrt(mpf(11) / 6) - 2 / sqrt(mpf(4) / 3))
print("limit n^4:", val4)
print("(2pi)^4*val4 =", (2 * pi)**4 * val4, " (2pi)^5*val5 =", (2 * pi)**5 * val5)
print("(2pi)^2 n^2-moment and n^3-moment changes are zero: ", [mom(D(0), r) for r in range(4)])

# finite m: exact v_0, v_N and |v| for the tent map, value of n^4-, n^5- sums with P = v/|v|
def theta(x, m):
    th = [x]
    for j in range(m + 1):
        th.append(min(th[-1], Fr(1, 2**j) - th[-1]))
    return th


for m in (1, 2, 3, 6, 10, 20):
    N = 2**(m - 1)
    def vec(i):
        x = Fr(i, 2**m)
        th = theta(x, m)
        assert th[m + 1] == 0
        return [Fr(1, 2**j) for j in range(m + 1)], th
    d0, y0 = vec(0)
    dN, yN = vec(N)
    nrm = lambda d, y: sqrt(mpf(sum(a * a for a in d + y).numerator) / mpf(sum(a * a for a in d + y).denominator))
    def S(d, y, r):
        return sum(a * mom(D(j), r) for j, a in enumerate(d)) + sum(a * mom(Y(j), r) for j, a in enumerate(y))
    f = lambda z: mpf(z.numerator) / z.denominator
    c4 = f(S(dN, yN, 4)) / nrm(dN, yN) - f(S(d0, y0, 4)) / nrm(d0, y0)
    c5 = f(S(dN, yN, 5)) / nrm(dN, yN) - f(S(d0, y0, 5)) / nrm(d0, y0)
    print("m", m, "n^4 change", mp.nstr(c4, 12), "n^5 change", mp.nstr(c5, 12), "|v0|,|vN|", mp.nstr(nrm(d0, y0), 8), mp.nstr(nrm(dN, yN), 8))

# exponents of (36.1), time
import sympy as sp
p = sp.symbols('p', positive=True)
rho = -(2 * p + 3)
kap = 2 * rho - 5
assert sp.expand(kap + 4 * p + 11) == 0
Lam = -40 * (kap + rho)
w = 38 * kap + 40 * rho
u = 22 * kap + 24 * rho
print("log_l r_e =", sp.expand((w - u) / 4), " = 4(kappa+rho):", sp.expand(4 * (kap + rho)))
print("time exponent:", sp.expand(30 + 4 * Lam - w - kap))
print("rho K^(2p+2):", sp.expand(rho + 2 * p + 2), " kappa K^3.5/rho^2:", sp.expand(kap + sp.Rational(7, 2) - 2 * rho),
      " kappa K^7/rho:", sp.expand(kap - rho + 7), " vs rho l^2:", sp.expand(rho + 2))
print("kappa^(1/2) exponent of norm:", sp.expand(kap / 2))
# Lambda large enough?
print("U_j/u <= 12^24 rho^-24: ", sp.expand(-24 * rho), " U_m/u: kappa^-15 rho^-23:", sp.expand(-15 * kap - 23 * rho), " W/w:", sp.expand(-40 * rho), " Lambda:", sp.expand(Lam))
