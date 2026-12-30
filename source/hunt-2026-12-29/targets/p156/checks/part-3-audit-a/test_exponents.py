# Exact integer / rational check of all exponent inequalities in Section 4 of RESULT-3 (Claims 1-3, (4.15), degrees,
# size of the constants) and of the exponents in the second derivation (Lemma R). All e_1 = 1..d_1 are tested.
from fractions import Fraction as F
from math import comb


def ceil_div(num):
    return -((-num.numerator) // num.denominator)


def G(n, p):
    a, b = divmod(n, p)
    return p * a * (a - 1) // 2 + a * b


assert all(G(n, p) == sum(i // p for i in range(n)) for n in range(1, 60) for p in range(1, 20))
assert all(G(n, p) >= n * (F(n, 2 * p) - 1) for n in range(1, 60) for p in range(1, 20))

for den in (120, 121, 137, 200, 1000):
    eps1 = F(1, den)
    kap = eps1 / 8
    d1 = ceil_div(48 / kap)
    d2 = d3 = ceil_div(100 / kap)
    d = 2 * d2 ** 3
    nbar = comb(d2 + 4, 4)
    assert 1 - 6 * eps1 >= F(19, 20) and 1 - 9 * eps1 >= F(37, 40)
    assert 2 * d1 <= d2 and d1 * d2 * d3 <= d and 2 * d1 * d2 <= d
    n1, p1 = comb(d1 + 4, 4), comb(d1 + 2, 2)
    assert F(n1, 2 * p1) == F((d1 + 3) * (d1 + 4), 24)
    assert kap * G(n1, p1) >= 2 * d1 * n1 and n1 <= nbar
    tightest = None
    for e1 in range(1, d1 + 1):
        n2 = comb(d2 + 4, 4) - comb(d2 - e1 + 4, 4)
        p2 = comb(d2 + 2, 2) - comb(d2 - e1 + 2, 2)
        dd = comb(d2 - e1 + 2, 2)
        assert 24 * n2 >= d2 ** 2 * p2
        assert kap * G(n2, p2) >= 2 * d2 * n2
        assert n2 <= nbar and dd <= nbar
        q = kap * G(n2, p2) / (d2 * n2)
        tightest = q if tightest is None or q < tightest else tightest
    n3 = comb(d3 + 2, 2)
    assert kap * F(n3 - 1, 2) >= 25 * d3 and comb(d3 + 4, 4) <= nbar
    h, C6 = 2 * d1 * d2, d3 * nbar + 1
    C3 = 2 * h + 2 + h * C6
    assert C3 >= C6 >= max(comb(d2 + 1, 2) + 1, d1 * n1 + 1, d2 * nbar + 1, d3 * nbar + 1)
    # second derivation: d3 replaced by ceil(8 d1 d2 / kappa), p <= d1 d2, any n >= binom(d3+2,2)
    d3s = ceil_div(8 * d1 * d2 / kap)
    ns = comb(d3s + 2, 2)
    for n in (ns, ns + 1, 2 * ns, comb(d3s + 4, 4)):
        assert kap * G(n, d1 * d2) >= d3s * n + 1
    assert d1 + d2 <= d3s
    print("eps'=1/%d: d1=%d d2=d3=%d, all e1<=d1 tested; min over e1 of kappa*G/(d2*n2) = %.4f (needed > 1); all OK"
          % (den, d1, d2, float(tightest)))
# thresholds in Lemma L: h-2g+1>=D/4, D-1-h>=D/4 with h=floor(D/2), g=floor(D/8)
for D in range(8, 20001):
    h, g = D // 2, D // 8
    assert 4 * (h - 2 * g + 1) >= D and 4 * (D - 1 - h) >= D
print("(1.2): all D<=20000 OK")
