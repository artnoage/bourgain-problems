"""Integer enumeration: Lemma 28.2 for ALL harmonics with 6 and 8 indices in a box (d=1,2,3), and the
inequality of Step 2 in 30.4:  x^(2s) <= X^(-M) |q1|^s (7|q2|)^s (576|q3|^2)^M  for x>=X;
injectivity of q_1 -> q_2 for given other indices and signs (used in (28.7), (30.8))."""
import itertools
from collections import defaultdict
from fractions import Fraction as Fr
def run(points, k):
    d = len(points[0]); g = defaultdict(list)
    for c in itertools.combinations_with_replacement(range(len(points)), k):
        s = tuple(sum(points[i][a] for i in c) for a in range(d))
        q = tuple(sum(points[i][a]*points[i][b] for i in c) for a in range(d) for b in range(a, d))
        g[(s, q)].append(c)
    n2 = [sum(x*x for x in p) for p in points]
    cnt = 0; m2 = 10**9; m3 = 10**9; inj = defaultdict(dict); badinj = 0
    for L in g.values():
        for a, b in itertools.combinations(L, 2):
            if set(a) & set(b): continue
            cnt += 1
            idx = sorted([(n2[i], points[i], 1) for i in a] + [(n2[i], points[i], -1) for i in b], key=lambda t: -t[0])
            x2, y2, z2 = idx[0][0], idx[1][0], idx[2][0]
            assert x2 >= 1 and 49*y2 >= x2 and 576**2*z2*z2 >= x2, (a, b)      # |q3|>=sqrt(x)/24 <=> 24^4 |q3|^4 >= x^2
            m2 = min(m2, Fr(y2, x2)); m3 = min(m3, Fr(z2*z2, x2))
            key = (tuple((p, s) for _, p, s in idx[2:]), idx[0][2], idx[1][2])
            D = inj[key]
            if idx[0][1] in D and D[idx[0][1]] != idx[1][1]: badinj += 1
            D[idx[0][1]] = idx[1][1]
    assert badinj == 0
    print(f"d={d} k={k} points={len(points)}: {cnt} harmonics (up to sign); min |q2|/x = {float(m2)**.5:.4f} (needed 1/7), "
          f"min |q3|/sqrt(x) = {float(m3)**.25:.4f} (needed 1/24); injective: yes", flush=True)
run([(i,) for i in range(-25, 26)], 3)
run([(i,) for i in range(-13, 14)], 4)
B = lambda r, d: [p for p in itertools.product(range(-r, r+1), repeat=d)]
run([p for p in B(5, 2) if p[0]**2+p[1]**2 <= 26], 3)
run([p for p in B(3, 2) if p[0]**2+p[1]**2 <= 9], 4)
run([p for p in B(2, 3) if sum(x*x for x in p) <= 5], 3)
print("ALL TESTS PASSED")
