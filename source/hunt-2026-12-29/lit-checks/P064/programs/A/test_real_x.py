"""Exact check of the remark in finding F4 (reader-A.md) and in Part 2 of SECOND-DERIVATION-A.md:
for REAL (non-integer) x the conclusion of Lemma 3.2 and of the claim in Part 2 fails.
A(t) = t^2 + theta t, P(n) = n^2, theta = -2x:  A(x+n^2) = n^4 + const, so every binomial
coefficient with j >= 1 is an integer, but ||D theta|| = ||2 D x|| is not small for general x.
(With A(t) = t^2/2 + theta t one needs theta = 1/2 - x, because n^4/2 = n^2/2 mod 1.)
"""
from fractions import Fraction as F

def newton(v):
    out = []
    while v:
        out.append(v[0])
        v = [b - a for a, b in zip(v, v[1:])]
    return out

def dist(q):
    q = q - (q.numerator // q.denominator)
    return min(q, 1 - q)

for name, a2, th in (("t^2+theta t, theta=-2x", F(1), lambda x: -2 * x),
                     ("t^2/2+theta t, theta=1/2-x", F(1, 2), lambda x: F(1, 2) - x),
                     ("t^2/2+theta t, theta=-x", F(1, 2), lambda x: -x)):
    for x in (F(1, 3), F(355, 113), F(12345, 10007), F(5)):
        theta = th(x)
        c = newton([a2 * (x + n * n) ** 2 + theta * (x + n * n) for n in range(6)])
        print(f"A={name}, x={x}: ||binomial coefficients j=1..5|| =",
              [str(dist(u)) for u in c[1:]], f" ||theta||={float(dist(theta)):.4f}  ||24 theta||={float(dist(24*theta)):.4f}")
