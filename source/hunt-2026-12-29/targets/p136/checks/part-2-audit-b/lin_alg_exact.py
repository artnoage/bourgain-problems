"""Exact check of Section 10.1-10.2 (Lemma 10.1), written from the text only.
usage: python3 lin_alg_exact.py r B m
All tests use exact rational arithmetic (python-flint); only the size of the smallest
eigenvalue of the Gram matrix is reported in floating point (mpmath, high precision)."""
import sys
from fractions import Fraction as Fr
from math import gcd
from functools import reduce
from flint import fmpq_mat, fmpz_mat, fmpq, fmpz
import mpmath as mp

r, B, m = map(int, sys.argv[1:4])
d = r + 9
LCM = lambda a, b: a * b // gcd(a, b)

def add(x, y, c=1):
    z = dict(x)
    for n, v in y.items():
        z[n] = z.get(n, 0) + c * v
        if z[n] == 0:
            del z[n]
    return z

def scal(x, c):
    return {n: c * v for n, v in x.items()} if c != 0 else {}

def dot(x, y):
    if len(x) > len(y):
        x, y = y, x
    return sum((v * y[n] for n, v in x.items() if n in y), Fr(0))

def moments(x):
    return [sum((v * Fr(n) ** j for n, v in x.items()), Fr(0)) for j in range(3)]

def inR(x):
    return all(Fr(v).denominator == 1 for v in x.values()) and moments(x) == [0, 0, 0]

cell = lambda t: [t * d + i for i in range(r + 3)]
stat = lambda t: [t * d + r + 3 + i for i in range(4)]
node = lambda t: t * d + r + 7
resv = lambda t: t * d + r + 8
h4 = [1, 1, 1, 2]
k4 = [-1, 3, -3, 1]

# --- cells: orthogonal integer basis of the complement of the quadratics on r+3 points
base = []
for i in range(r):
    v = [Fr(0)] * (r + 3)
    v[i], v[i + 1], v[i + 2], v[i + 3] = Fr(-1), Fr(3), Fr(-3), Fr(1)
    for w in base:
        c = sum(a * b for a, b in zip(v, w)) / sum(b * b for b in w)
        v = [a - c * b for a, b in zip(v, w)]
    den = reduce(LCM, [a.denominator for a in v], 1)
    v = [a * den for a in v]
    g = reduce(gcd, [int(a) for a in v], 0)
    base.append([Fr(int(a) // g) for a in v])
t_of_u = lambda u: (u - 1) // 2 if u % 2 else -(u // 2)

def eta(j):                       # j = (u-1) r + i
    u, i = (j - 1) // r + 1, (j - 1) % r
    return {n: c for n, c in zip(cell(t_of_u(u)), base[i]) if c}

# --- stations
def T(t, z):
    n0 = stat(t)[0]
    M = [sum((v * Fr(n - n0) ** j for n, v in z.items()), Fr(0)) for j in range(3)]
    z2 = (M[2] - M[1]) / 2
    z1 = M[1] - 2 * z2
    w = [M[0] - z1 - z2, z1, z2, Fr(0)]
    l = -sum(a * b for a, b in zip(w, h4))
    w = [a + l * b for a, b in zip(w, k4)]
    out = {n: c for n, c in zip(stat(t), w) if c}
    assert sum(a * b for a, b in zip(w, h4)) == 0
    assert moments(add(z, out, -1)) == [0, 0, 0]
    return out

y = lambda t: add({node(t): Fr(1)}, T(t, {node(t): Fr(1)}), -1)
assert [y(1).get(n, 0) for n in stat(1)] == [-4, 11, -9, 1] and y(1)[node(1)] == 1
a = [T(0, {node(i - 2): Fr(1)}) for i in range(3)]
G3 = fmpq_mat(3, 3, [fmpq(int(dot(a[i], a[j]))) for i in range(3) for j in range(3)])
assert G3.det() != 0
Gi = G3.inv()
astar = []
for i in range(3):
    v = {}
    for j in range(3):
        c = Fr(int(Gi[i, j].p), int(Gi[i, j].q))
        v = add(v, a[j], c)
    astar.append(v)
for i in range(3):
    for j in range(3):
        assert dot(astar[i], a[j]) == (1 if i == j else 0)
d0 = reduce(LCM, [c.denominator for v in astar for c in v.values()], 1)
f = [scal(add(astar[i], T(1, astar[i]), -1), Fr(d0)) for i in range(3)]
f += [scal(y(i - 2), Fr(d0)) for i in range(3, m + 3)]
zb = [[-1, 1, 0, 0], [-1, 0, 1, 0], [-2, 0, 0, 1]]           # lattice basis of Z^4 with x.h=0
def zeta(t, j):
    z = {n: Fr(c) for n, c in zip(stat(t), zb[j]) if c}
    return add(z, T(t + 1, z), -1)

def req(i, X, A, S):              # the equations (10.3) for objects X[0..m+2]
    c = {}
    if i == 0: c = {1: B, 0: 3 * B - 1}
    elif i == 1: c = {2: B, 1: -1, 0: -3 * B}
    elif i == 2: c = {3: B, 2: -1, 0: B}
    elif 3 <= i <= m - 2: c = {i + 1: B, i: -1}
    elif i == m - 1: c = {m: B, m - 1: -1, m + 2: -1}
    elif i == m: c = {m + 1: B, m: -1, m + 2: 3}
    elif i == m + 1: c = {m + 2: B - 3, m + 1: -1}
    out = None
    for j, co in c.items():
        out = S(X[j], co) if out is None else A(out, S(X[j], co))
    return out

w = lambda i: Fr(1, B ** i) if 0 <= i <= m - 1 else Fr(0)
xi = [-w(i) + 3 * w(i - 1) - 3 * w(i - 2) + w(i - 3) for i in range(m + 3)]
assert all(req(i, xi, lambda p, q: p + q, lambda p, c: c * p) == 0 for i in range(m + 2))
assert all(Fr(1, 4) * Fr(B) ** (3 - i) <= xi[i] <= Fr(B) ** (3 - i) for i in range(3, m + 3))
M = fmpq_mat(m + 2, m + 3)
for i in range(m + 2):
    for j in range(m + 3):
        e = [Fr(0)] * (m + 3); e[j] = Fr(1)
        q = req(i, e, lambda p, s: p + s, lambda p, c: c * p)
        M[i, j] = fmpq(int(q))
assert M.rank() == m + 2                                       # uniqueness up to a factor

K = [('eta', j, add(scal(eta(j + 1), Fr(B)), eta(j), -1)) for j in range(1, 2 * m * r)]
K += [('rf', i, req(i, f, lambda p, q: add(p, q), lambda p, c: scal(p, Fr(c)))) for i in range(m + 2)]
K += [('zeta', (t, j), zeta(t, j)) for t in range(1, m) for j in range(3)]
Y1, Y2 = eta(2 * m * r), y(m)
E1, E2 = {}, {}
for j in range(1, 2 * m * r + 1):
    e = eta(j)
    E1 = add(E1, e, Fr(1, B ** (j - 1)) / dot(e, e))
for i in range(3):
    E2 = add(E2, a[i], xi[i])
for t in range(1, m + 1):
    E2 = add(E2, {node(t): Fr(1)}, xi[t + 2])
C = []
for t in range(-m, m): C += cell(t)
for t in range(0, m + 1): C += stat(t)
C += [node(t) for t in range(1, m + 1)]
idx = {n: i for i, n in enumerate(C)}
assert len(idx) == len(C)
J0 = {}
for u in range(1, 2 * m + 1):
    for n in cell(t_of_u(u)): J0[n] = Fr(1, B ** ((u - 1) * r))
for t in range(m + 1):
    for n, c in zip(stat(t), h4): J0[n] = Fr(c, B ** (2 * r * t))
for t in range(1, m + 1): J0[node(t)] = Fr(0)

# ---------------- tests ----------------
ks = [k for _, _, k in K]
assert all(set(k) <= set(C) for k in ks + [Y1, Y2, E1, E2])
assert all(inR(k) for k in ks + [Y1, Y2])
assert len(ks) == (2 * m * r - 1) + (m + 2) + 3 * (m - 1)
def rank(vs):
    A = fmpq_mat(len(vs), len(C))
    for i, v in enumerate(vs):
        for n, c in v.items():
            c = Fr(c); A[i, idx[n]] = fmpq(c.numerator, c.denominator)
    return A.rank()
R0 = rank(ks)
assert R0 == len(ks)
assert all(dot(k, E1) == 0 and dot(k, E2) == 0 for k in ks) and dot(E1, E2) == 0
assert rank(ks + [E1, E2]) == rank(ks + [Y1, Y2]) == rank(ks + [E1, E2, Y1, Y2]) == R0 + 2
assert all(dot(k, J0) == 0 for k in ks + [E1, E2, Y1, Y2])
assert dot(Y1, E1) == Fr(1, B ** (2 * m * r - 1)) and dot(Y2, E2) == Fr(1, B ** (m - 1))
assert dot(Y1, E2) == 0 and dot(Y2, E1) == 0
for u in range(1, 2 * m + 1):
    for n in cell(t_of_u(u)):
        assert abs(E1.get(n, 0)) <= Fr(4, 3) * Fr(1, B ** ((u - 1) * r)) and E2.get(n, 0) == 0
for t in range(1, m + 1):
    assert E2[node(t)] == xi[t + 2] and all(E2.get(n, 0) == 0 for n in stat(t))
# spaces H_1 (cells) and H_2 (stations+nodes): V+U is exactly the subspace described in the proof
nE1, nE2 = mp.sqrt(mp.mpf(dot(E1, E1).numerator) / dot(E1, E1).denominator), mp.sqrt(mp.mpf(dot(E2, E2).numerator) / dot(E2, E2).denominator)
l1 = max(sum(abs(v) for v in k.values()) for k in ks)
cnt = {}
for k in ks:
    for n in k: cnt[n] = cnt.get(n, 0) + 1
Gm = fmpz_mat(len(ks), len(ks))
for i in range(len(ks)):
    for j in range(i, len(ks)):
        v = int(dot(ks[i], ks[j])); Gm[i, j] = v; Gm[j, i] = v
det = Gm.det()
assert det >= 1
# smallest eigenvalue = 1/|Gamma^{-1}|: bounds by the max entry of the exact inverse
Gin = fmpq_mat(Gm).inv()
mx = max(abs(Fr(int(Gin[i, i].p), int(Gin[i, i].q))) for i in range(len(ks)))
lo = 1 / (mx * len(ks))           # lambda_min >= 1/trace(Gamma^-1) >= 1/(N max diag)
expo = lambda q: float(-(mp.log(q.numerator) - mp.log(q.denominator)) / (m * mp.log(B)))
print(f"r={r} B={B} m={m}: ALL EXACT TESTS PASSED; #K={len(ks)}, max|k|_1={int(l1)} (={float(l1)/B:.1f} B), "
      f"max multiplicity of a frequency={max(cnt.values())}, d0={d0},")
print(f"   |E1|={mp.nstr(nE1,6)}, |E2|={mp.nstr(nE2,6)}, |Y1|_1={int(sum(abs(v) for v in Y1.values()))}, |Y2|_1={int(sum(abs(v) for v in Y2.values()))}, "
      f"lambda_min(Gram) in [kappa^{expo(lo):.3f}, kappa^{expo(1/mx):.3f}], log det/|log kappa| = {float(mp.log(int(det))/(m*mp.log(B))):.2f}")
print(f"   max |E2| on S_0 = {float(max(abs(v) for n,v in E2.items() if n in stat(0))):.3f}")
