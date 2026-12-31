"""Item (a): what happens for b=0 (f(y)=c y^2), exactly, at step 0 for N=2, k=2e_-1+e_2-2e_1-e_-2.
k=0 part of (c/3)(1/2pi)int|u|^6 at frozen mass: (c/3)(6 kappa^3 - 9 kappa sum I^2 + 4 sum I^3)  (checked below by brute force).
"""
import itertools
from fractions import Fraction as F
from collections import Counter

N = 2
modes = range(-N, N + 1)


def k0part(I):
    s = F(0)
    for t in itertools.product(modes, repeat=3):
        for w in itertools.permutations(t):
            pass
    # number of (n1,n2,n3;m1,m2,m3) with equal multisets = sum over multisets (3!/prod mult!)^2
    for t in itertools.combinations_with_replacement(modes, 3):
        c = Counter(t)
        mult = 6
        for v in c.values():
            for j in range(2, v + 1):
                mult //= j
        p = F(1)
        for n, v in c.items():
            p *= I[n] ** v
        s += mult * mult * p
    return s


I = {n: F(3 * n * n + 2 * n + 7, 11) for n in modes}
M = sum(I.values())
assert k0part(I) == 6 * M ** 3 - 9 * M * sum(x * x for x in I.values()) + 4 * sum(x ** 3 for x in I.values())
print("k=0 part of |u|^6: 6M^3-9M sum I^2+4 sum I^3: OK, so b_kappa=b+6c kappa for f=by+cy^2")
# size of k.omega^(0) for typical actions xi_n ~ a_n when b=0, c=1 (leading order: only this k=0 part)
import math
for lam0 in (5, 20, 50):
    a = {n: math.exp(-2 * lam0 - 2 * abs(n) ** 0.01 if n else -2 * lam0) for n in modes}
    xi = {-2: .3 * a[2], -1: 1.7 * a[1], 0: a[0], 1: .4 * a[1], 2: 1.2 * a[2]}
    kap = sum(xi.values())
    w = {n: -6 * kap * xi[n] + 4 * xi[n] ** 2 for n in modes}
    k = {-1: 2, 2: 1, 1: -2, -2: -1}
    kw = abs(sum(v * w[n] for n, v in k.items()))
    print(f"lam0={lam0}: |k.omega^(0)|={kw:.2e}, required e^(-2.06 lam0)={math.exp(-2.06 * lam0):.2e}, satisfied: {kw >= math.exp(-2.06 * lam0)}")
