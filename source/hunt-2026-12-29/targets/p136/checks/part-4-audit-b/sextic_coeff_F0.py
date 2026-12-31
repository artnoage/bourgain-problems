# coefficient (up to the factor lam^2) of a non-trivial resonant sextic monomial in h_1 for F=0:
#   c = sum_{i,j} 1/Omega(n_k,n_l; m_j, p),  p=n_k+n_l-m_j,  {k,l}= complement of i ;  Omega=2<G(n_k-m_j),n_l-m_j>
# (i) S=0, generic G (condition (DC));  (ii) G=[[1,sqrt2],[sqrt2,3]], sextuples with Omega=0, S!=0.
import itertools, random
from collections import defaultdict
from mpmath import mp, mpf, sqrt
mp.dps = 40
random.seed(1)


def coeff(G, A, B):
    s = mpf(0)
    for i in range(3):
        k, l = [t for t in range(3) if t != i]
        for j in range(3):
            p = (A[k][0] - B[j][0], A[k][1] - B[j][1]); q = (A[l][0] - B[j][0], A[l][1] - B[j][1])
            s += 1 / (2 * (G[0] * p[0] * q[0] + G[1] * (p[0] * q[1] + p[1] * q[0]) + G[2] * p[1] * q[1]))
    return s


R = 3
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
cls = defaultdict(list); cls2 = defaultdict(list)
for t in itertools.combinations_with_replacement(pts, 3):
    s0 = sum(p[0] for p in t); s1 = sum(p[1] for p in t)
    a = sum(p[0] ** 2 for p in t); b = sum(p[0] * p[1] for p in t); c = sum(p[1] ** 2 for p in t)
    cls[(s0, s1, a, b, c)].append(t)
    cls2[(s0, s1, a + 3 * c, b)].append((t, (a, b, c)))
G = (mpf(1), mpf("0.3371234987123"), mpf("1.6180339887498948"))
mx = 0; cnt = 0; twoD = 0
for L in cls.values():
    for A, B in itertools.combinations(L, 2):
        if set(A) & set(B): continue
        v = abs(coeff(G, A, B)); cnt += 1; mx = max(mx, v)
print("(i) S=0, generic G: sextuples", cnt, " max |coefficient| =", mp.nstr(mx, 5))
G2 = (mpf(1), sqrt(2), mpf(3))
vals = []
z = 0
for L in cls2.values():
    for (A, sa), (B, sb) in itertools.combinations(L, 2):
        if set(A) & set(B) or sa == sb: continue
        v = coeff(G2, A, B)
        vals.append((abs(v), A, B))
        if abs(v) < mpf(10) ** (-30): z += 1
vals.sort(key=lambda t: t[0])
print("(ii) Omega=0, S!=0: sextuples", len(vals), " with coefficient 0:", z, " smallest non-zero:", mp.nstr(next(v[0] for v in vals if v[0] > mpf(10) ** (-30)), 6), " largest:", mp.nstr(vals[-1][0], 6), vals[-1][1:])
