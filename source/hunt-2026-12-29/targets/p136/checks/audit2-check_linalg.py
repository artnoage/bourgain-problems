"""Exact checks of 4.1 and Lemma 4.1 of the note (integers and fractions only, except where said)."""
from fractions import Fraction as Fr
from math import log
import itertools, sys


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


CUBE = [-1, 3, -3, 1]  # (x-1)^3


def vec(poly, shift, n):
    v = [0] * n
    for i, c in enumerate(poly):
        v[shift + i] = c
    return v


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][c]
        for i in range(rk + 1, len(rows)):
            if rows[i][c] != 0:
                f = rows[i][c] / p
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def det(M):
    M = [list(map(Fr, r)) for r in M]
    n = len(M)
    d = Fr(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f:
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d


def in_R(v, freqs):
    return all(sum(c * f ** r for c, f in zip(v, freqs)) == 0 for r in range(3))


def run(B, m):
    N = 5 * m + 5
    freqs = [2 * n + 2 for n in range(N)]
    lock = polymul(CUBE, [-1, 0, 0, 0, 0, B])
    ks = [vec(lock, i, N) for i in range(5 * m - 3)]  # 0 <= i <= 5m-4
    Ys = [vec(CUBE, 5 * m + a - 1, N) for a in (1, 2)]
    assert all(in_R(v, freqs) for v in ks + Ys)
    assert in_R(CUBE, [1, 3, 5, 7])
    assert all(sum(map(abs, k)) == 8 * (B + 1) for k in ks)
    assert all(sum(map(abs, y)) == 8 for y in Ys) and dot(CUBE, CUBE) == 20
    # E_y
    def E(y):
        return [Fr(y[n % 5], B ** (n // 5)) for n in range(N)]
    y1, y2 = [-1, 3, -3, 1, 0], [0, -1, 3, -3, 1]
    U = [E(y1), E(y2)]
    T = [[1] * 5, [0, 1, 2, 3, 4], [0, 1, 4, 9, 16]]
    ET = [E(y) for y in T]
    Qp = [[n ** r for n in range(N)] for r in range(3)]
    # (a)
    assert all(dot(k, e) == 0 for k in ks for e in U + ET + Qp)
    assert all(dot(u, z) == 0 for u in U for z in ET + Qp)
    assert all(dot(y, z) == 0 for y in Ys for z in ET + Qp)
    assert rank(ks) == 5 * m - 3
    assert rank(ks + U + ET + Qp) == N
    # (c)
    for a, ya in enumerate((y1, y2)):
        for y in (y1, y2):
            assert dot(Ys[a], E(y)) == Fr(dot(ya, y), B ** m)
    sig2 = sum(Fr(1, B ** (2 * j)) for j in range(m + 1))
    assert 1 <= sig2 <= Fr(4, 3)
    assert dot(E(y1), E(y1)) == sig2 * 20 and dot(E(y1), E(y2)) == sig2 * (-15)
    # (b) determinant of the Gram matrix is an integer >= 1
    G = [[dot(a, b) for b in ks] for a in ks]
    d = det(G)
    assert d.denominator == 1 and d >= 1
    import numpy as np
    ev = np.linalg.eigvalsh(np.array(G, dtype=float))
    kap = float(B) ** (-m)
    print(f"B={B} m={m}: dim V={5*m-3}, det Gram={float(d):.3e} >= 1, eigenvalues in [{ev[0]:.3e},{ev[-1]:.3e}], "
          f"bounds kappa^46={kap**46:.2e}, 64(B+1)^2={64*(B+1)**2}")
    assert ev[-1] <= 64 * (B + 1) ** 2 and ev[0] >= kap ** 46


for B, m in [(2, 4), (3, 4), (2, 8), (5, 4), (4, 8)]:
    run(B, m)

# exponent 4.6 in Lemma 4.1(b)
print("max_B log(8(B+1))/log B =", max(log(8 * (B + 1)) / log(B) for B in range(2, 2000)))

# switch frequencies s(B,m) = m+2B+1, m = 2^i, i >= B >= 2: odd, >= 9, distinct
seen = {}
for i in range(2, 60):
    for B in range(2, i + 1):
        s = 2 ** i + 2 * B + 1
        assert s % 2 == 1 and s >= 9
        assert s not in seen, (i, B, seen[s])
        seen[s] = (i, B)
print("switch frequencies distinct for i < 60:", len(seen))

# projection of e_1 to T^perp : |y*|^2 = 22/35
y1, y2 = [-1, 3, -3, 1, 0], [0, -1, 3, -3, 1]
# solve for coefficients
G = [[Fr(20), Fr(-15)], [Fr(-15), Fr(20)]]
rhs = [Fr(y1[1]), Fr(y2[1])]
D = G[0][0] * G[1][1] - G[0][1] * G[1][0]
c1 = (rhs[0] * G[1][1] - rhs[1] * G[0][1]) / D
c2 = (G[0][0] * rhs[1] - G[1][0] * rhs[0]) / D
ystar = [c1 * a + c2 * b for a, b in zip(y1, y2)]
print("y* =", ystar, "|y*|^2 =", dot(ystar, ystar), " y*_1 =", ystar[1])
assert dot(ystar, ystar) == Fr(22, 35) == ystar[1]
