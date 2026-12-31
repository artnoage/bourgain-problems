"""
Exact check of the point where the counterexample of Section 11.1 leaves the proof of Lemma 8 (N = 1, q = 5, v_j = (5^j, 25^j, 125^j)):
for all n in {-1,0,1}^7: sum n_j v_j in Omega_0 only for n = e_j; so no sign pattern of length 3, 5, 7 satisfies (G1) for any choice of indices.
Compare the planar region {y > x^2-1} and the points (5^j, 25^j): there every alternating sum is inside.
Also: L_a, R_a of Section 11.1 vanish at v_a, and the 4-point determinants of the v_j are not 0 (any four points independent).
"""
from itertools import product, combinations
t = [5**j for j in range(1, 8)]; v = [(a, a*a, a**3) for a in t]
def inside(x): return x[0] > 0 and x[1] > x[0]**2-1 and x[0]*(x[2]+1) > x[1]**2
good = [n for n in product((-1, 0, 1), repeat=7) if inside([sum(c*p[k] for c, p in zip(n, v)) for k in range(3)])]
assert sorted(good) == sorted(tuple(int(i == j) for i in range(7)) for j in range(7))
print("Omega_0: of", 3**7, "signed sums only the 7 points v_j are inside")
par = lambda n: sum(c*a for c, a in zip(n, t))**2-1 < sum(c*a*a for c, a in zip(n, t))
cnt = 0
for s in (1, 2, 3):
    for J in combinations(range(7), 2*s+1):
        n = [0]*7
        for h, j in enumerate(J): n[j] = (-1)**h
        assert par(n); cnt += 1
print("planar region y > x^2-1: all", cnt, "alternating sums of length 3, 5, 7 are inside")
for a in range(7):
    L = lambda x: t[a]**2-2*t[a]*x[0]+x[1]; R = lambda x: t[a]**2*x[0]-2*t[a]*x[1]+x[2]
    assert L(v[a]) == 0 == R(v[a]) and all(L(v[b]) > 0 and R(v[b]) > 0 for b in range(7) if b != a)
def d3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
sub = lambda p, q: tuple(x-y for x, y in zip(p, q))
assert all(d3(sub(b, a), sub(c, a), sub(d, a)) != 0 for a, b, c, d in combinations(v, 4))
print("L_a, R_a and independence: ok")
