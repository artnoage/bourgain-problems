"""Checks of the formulas in the two second derivations of AUDIT-PAPER-ALL-TIMES-1.md (evidence only, the derivations are by hand).

(A) exact rational arithmetic: moment recursions and the relation at the site y for exact solutions of the difference equation:
    S^{k+1}(x) = V_x S^k(x) + C^k(x) + C^k(x-1),
    C^{k+1}(x-1) - C^{k+1}(x) = V_x (C^k(x-1) - C^k(x)) + S^k(x-1) - S^k(x+1),
    sum_k p_k S^k(y) = 0,
    and the linear bookkeeping: sum_k p_k S^k(y) = 2[c1 V_y^2 + (c2 + p3 c1) V_y + (c3 + p3 c2 + p2 c1)] + (terms with S^0, C^0, differences).
(B) floating point: the factorization g = -G_A(y,y) G_{A-y}(x,x) (1 - F), the formula for the removal of one neighbour,
    and an estimate of E|g(E)|^{-t} for neighbours x, y in boxes of Z^2.
"""
import random
from fractions import Fraction as Fr
import numpy as np

random.seed(7)
for trial in range(200):
    m = random.choice([3, 4])
    l = random.choice([(1, 1, -1, -1), (1, -1, 1, -1), (-1, 1, 1, -1)]) if m == 4 else random.choice([(2, -1, -1), (-1, 2, -1), (1, 1, -2)])
    E = [Fr(random.randint(-40, 80), 13) for _ in range(m)]
    V = {x: Fr(random.randint(0, 60), 17) for x in range(0, 9)}
    psi = [{0: Fr(random.randint(-9, 9), 7), 1: Fr(random.randint(-9, 9), 5)} for _ in range(m)]
    for i in range(m):
        for x in range(1, 8):
            psi[i][x + 1] = (E[i] - V[x]) * psi[i][x] - psi[i][x - 1]
    S = lambda k, x: sum(l[i] * E[i] ** k * psi[i][x] ** 2 for i in range(m))
    C = lambda k, x: sum(l[i] * E[i] ** k * psi[i][x] * psi[i][x + 1] for i in range(m))
    for x in range(1, 8):
        for k in range(4):
            assert S(k + 1, x) == V[x] * S(k, x) + C(k, x) + C(k, x - 1)
            assert C(k + 1, x - 1) - C(k + 1, x) == V[x] * (C(k, x - 1) - C(k, x)) + S(k, x - 1) - S(k, x + 1)
    p = [Fr(1)]
    for e in E:
        p = [(p[i - 1] if i else 0) - e * (p[i] if i < len(p) else 0) for i in range(len(p) + 1)]
    y = 5
    assert sum(p[k] * S(k, y) for k in range(m + 1)) == 0
    if m == 4:
        # exact form of S^4(y) + p3 S^3 + p2 S^2 with all "error terms" kept
        v = V[y]
        s1 = v * S(0, y) + C(0, y) + C(0, y - 1)
        s2 = v * s1 + C(1, y) + C(1, y - 1)
        s3 = v * s2 + C(2, y) + C(2, y - 1)
        s4 = v * s3 + C(3, y) + C(3, y - 1)
        assert s4 + p[3] * s3 + p[2] * s2 + p[1] * s1 + p[0] * S(0, y) == 0
print("(A) all identities exact in 200 random cases")

rng = np.random.default_rng(3)

def box(L):
    pts = [(i, j) for i in range(L) for j in range(L)]
    n = len(pts)
    T = np.array([[1.0 if abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 else 0.0 for b in pts] for a in pts])
    return pts, T

pts, T = box(5)
n = len(pts)
W = 3.0
W1 = max(1, W) + 4
err = 0
for trial in range(200):
    V = rng.uniform(0, W, n)
    x = rng.integers(n)
    y = rng.choice(np.flatnonzero(T[x]))
    E = rng.uniform(-W1, W1)
    A = np.diag(V) + T
    A[y, y] = 3 * W1
    G = np.linalg.inv(A - E * np.eye(n))
    r1 = [i for i in range(n) if i != y]
    G1 = np.linalg.inv(A[np.ix_(r1, r1)] - E * np.eye(n - 1))
    r2 = [i for i in range(n) if i not in (x, y)]
    G2 = np.linalg.inv(A[np.ix_(r2, r2)] - E * np.eye(n - 2))
    F = T[x][r2] @ G2 @ T[y][r2]
    err = max(err, abs(G[x, y] + G[y, y] * G1[r1.index(x), r1.index(x)] * (1 - F)) / max(1, abs(G[x, y])))
    nb = [i for i in r2 if T[x, i]]
    if nb:
        z = nb[0]
        r3 = [i for i in r2 if i != z]
        G3 = np.linalg.inv(A[np.ix_(r3, r3)] - E * np.eye(n - 3))
        F3 = T[x][r3] @ G3 @ T[y][r3]
        c = E + T[z][r3] @ G3 @ T[z][r3]
        u = np.zeros(n); u[z] = 1; u[r3] -= G3 @ T[z][r3]
        cx = T[x].copy(); cx[y] = 0
        cy = T[y].copy(); cy[x] = 0
        err = max(err, abs(F - F3 - (cx @ u) * (u @ cy) / (V[z] - c)) / max(1, abs(F)))
print("(B) factorization and removal of one neighbour: largest relative error %.1e" % err)

for L in (3, 5, 7):
    pts, T = box(L)
    n = len(pts)
    x, y = pts.index((L // 2, L // 2)), pts.index((L // 2, L // 2 + 1))
    out = []
    for E in (-2.0, 0.0, 1.5, 3.0, 5.0):
        vals = []
        for trial in range(20000 if L < 7 else 8000):
            A = np.diag(rng.uniform(0, W, n)) + T
            A[y, y] = 3 * W1
            e = np.zeros(n); e[y] = 1
            vals.append(abs(np.linalg.solve(A - E * np.eye(n), e)[x]))
        vals = np.array(vals)
        out.append((E, np.mean(vals ** -0.25), np.mean(vals ** -0.5)))
    print("L=%d  E: mean |g|^(-1/4), mean |g|^(-1/2): " % L, "  ".join("%g: %.2f, %.2f" % o for o in out), flush=True)
