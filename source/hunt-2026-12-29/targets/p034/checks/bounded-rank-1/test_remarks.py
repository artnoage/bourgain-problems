"""Small exact checks for remarks in the report."""
import cmath, math
# (1) Gauss sums: S((Z/N)\{0}) >= (N-1)/sqrt N for primes N (remark F2)
for N in (3, 5, 7, 11, 13, 101, 211):
    leg = lambda a: 0 if a % N == 0 else (1 if pow(a, (N - 1) // 2, N) == 1 else -1)
    m = max(abs(sum(leg(l) * cmath.exp(2j * math.pi * l * j / N) for l in range(1, N))) for j in range(N))
    assert abs(m - math.sqrt(N)) < 1e-9
print("Gauss sums: maximum = sqrt(N), sum of the moduli of the coefficients = N-1")
# (2) explicit x_m = p^(-n_m) + Z in Z(p^inf) (second derivation of Lemma 1)
from itertools import product
from fractions import Fraction as Fr
for p in (2, 3, 5):
    for L in ((1, 2, 3), (3, 1, 2), (4, 4, 1)):
        n = [0]
        for l in L:
            k = 1
            while p ** k <= 2 * l: k += 1
            n.append(n[-1] + k)
        x = [Fr(1, p ** n[m + 1]) for m in range(len(L))]
        bad = [c for c in product(*[range(-2 * l, 2 * l + 1) for l in L]) if any(c) and sum(a * b for a, b in zip(c, x)).denominator == 1]
        assert not bad
print("x_m = p^(-n_m) + Z with p^(n_m - n_(m-1)) > 2 L_m: only the trivial relation, p = 2, 3, 5")
# (3) for odd N multiplication by 2 maps {|l| > 3N/8} into {|l| < N/4}
d = lambda l, N: min(l % N, -l % N)
for N in range(3, 400, 2):
    for l in range(1, N):
        if 8 * d(l, N) > 3 * N: assert 4 * d(2 * l, N) < N
print("odd N: doubling maps the big part into |l| < N/4")
# (4) finite abelian groups: number of generators = max_p log_p |E[p]| (remark O3), all sums of <= 3 cyclic groups of order <= 12
from sympy import factorint
def inv(orders):                      # number of invariant factors
    r = {}
    for o in orders:
        for q in factorint(o): r[q] = r.get(q, 0) + 1
    return max(r.values(), default=0)
for a in range(1, 13):
    for b in range(1, 13):
        for c in range(1, 13):
            ps = set(factorint(a * b * c))
            for s in range(0, 4):
                lhs = inv((a, b, c)) <= s
                rhs = all(math.prod(math.gcd(q, o) for o in (a, b, c)) <= q ** s for q in ps)
                assert lhs == rhs
print("O3: number of invariant factors <= s  iff  |E[p]| <= p^s for all p")
