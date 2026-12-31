"""
Exact check of the short proof of (G1) for s = 1 (Section 6.5 of the report) and of the reason why it stops in R^4.
R^3: c1 x1 - c2 x2 + c3 x3 - c4 x4 = 0, c1 = D(2,3,4), c2 = D(1,3,4), c3 = D(1,2,4), c4 = D(1,2,3), all > 0.  If c_i is the largest, then
     -x_i + (the two vectors with the other sign) = sum of the four vectors with coefficients >= 0.
R^4, w_j = (1,t_j,t_j^2,t_j^3), t_j = 5^j: in the relation of any five of them the largest coefficient is the second one; it has the sign that occurs
     only twice, so three vectors stand on the other side.
"""
import random
from fractions import Fraction as Fr
from itertools import combinations
from second_derivation_tests import det
rng = random.Random(1); cnt = {}
for _ in range(20000):
    t = sorted(rng.sample(range(-50, 50), 4)); X = []
    for a in t:
        s = rng.randint(1, 10**rng.randint(1, 6)); X.append((s, s*a, s*a*a))
    c = [det(X[1], X[2], X[3]), det(X[0], X[2], X[3]), det(X[0], X[1], X[3]), det(X[0], X[1], X[2])]
    assert min(c) > 0 and all(sum((-1)**i*c[i]*X[i][k] for i in range(4)) == 0 for k in range(3))
    i = c.index(max(c)); others = [j for j in range(4) if (j-i) % 2]
    co = {j: 1-Fr(c[j], c[i]) for j in others}; co[(i+2) % 4] = Fr(c[(i+2) % 4], c[i])
    assert all(v >= 0 for v in co.values())
    assert all(sum(v*X[j][k] for j, v in co.items()) == sum(X[j][k] for j in others)-X[i][k] for k in range(3))
    J = sorted(others+[i]); pat = tuple(-1 if j == i else 1 for j in J); cnt[i+1, pat] = cnt.get((i+1, pat), 0)+1
print("R^3: largest coefficient -> pattern of the triple:", dict(sorted(cnt.items())))
tau = [5**j for j in range(1, 11)]
for Q in combinations(tau, 5):
    p = [1]*5
    for i in range(5):
        for k in range(5):
            if k != i: p[i] *= abs(Q[i]-Q[k])
    assert min(p) == p[1] and p.count(p[1]) == 1       # c_i = V/p_i
print("R^4: for all 5-subsets of w_1,...,w_10 the largest coefficient is the second one")
