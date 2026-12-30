"""Exact rational check of the algebra behind the second derivation of (E3).

N = D_E D_E' (Phi_z(E) - Phi_z(E')) as a polynomial in the 2D variables V_y, y a neighbour of z.
Claim: N has degree <= 2 in each V_y and the coefficient of prod_y V_y^2 is exactly E - E'.
We compute N in exact rational arithmetic for boxes B_z = Lambda_d(z), with random rational values of the potential
(also very large ones), and read off the top coefficient by divided second differences in every variable.
A third difference in each single variable must vanish."""
import itertools, random, sys
from fractions import Fraction as F

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def det(M):
    M = [r[:] for r in M]
    n, s = len(M), F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            s = -s
        s *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return s


def solve(M, b):
    n = len(M)
    A = [r[:] + [b[i]] for i, r in enumerate(M)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i] != 0)
        A[i], A[p] = A[p], A[i]
        A[i] = [a / A[i][i] for a in A[i]]
        for r in range(n):
            if r != i and A[r][i]:
                f = A[r][i]
                A[r] = [a - f * c for a, c in zip(A[r], A[i])]
    return [A[i][n] for i in range(n)]


def adj(M):
    n = len(M)
    return [[(-1) ** (i + j) * det([[M[a][b] for b in range(n) if b != i] for a in range(n) if a != j])
             for j in range(n)] for i in range(n)]


def setup(D, d, size):
    pts = [p for p in itertools.product(range(-d, d + 1), repeat=D) if any(p)]
    Y = [p for p in pts if sum(map(abs, p)) == 1]
    rest = [p for p in pts if p not in Y]
    V = {p: F(random.randint(-10 ** size, 10 ** size), random.randint(1, 1000)) for p in pts}
    nb = lambda p, q: sum(abs(a - b) for a, b in zip(p, q)) == 1
    return pts, Y, rest, V, nb


def sigma(E, Y, rest, V, nb):
    M = [[(E - V[p] if p == q else F(0)) - (1 if nb(p, q) else 0) for q in rest] for p in rest]
    cols = [solve(M, [F(1 if nb(p, y) else 0) for p in rest]) for y in Y] if rest else [[] for _ in Y]
    return [[sum((c for p, c in zip(rest, cols[j]) if nb(p, y)), F(0)) for j in range(len(Y))] for y in Y]


def DP(E, S, v):
    n = len(v)
    M = [[(E - v[i] if i == j else F(0)) - S[i][j] for j in range(n)] for i in range(n)]
    return det(M), sum(sum(r) for r in adj(M))


for D, d, size, reps in ((1, 1, 1, 5), (1, 3, 3, 5), (1, 3, 9, 5), (2, 1, 2, 3), (2, 1, 8, 2)):
    for _ in range(reps):
        pts, Y, rest, V, nb = setup(D, d, size)
        E, E2 = (F(random.randint(-10 ** size, 10 ** size), 997) for _ in range(2))
        S, S2 = sigma(E, Y, rest, V, nb), sigma(E2, Y, rest, V, nb)

        def N(v):
            a, p = DP(E, S, v)
            b, q = DP(E2, S2, v)
            return (E - E2) * a * b - p * b + q * a

        k = len(Y)
        base = [F(random.randint(-50, 50), 7) for _ in range(k)]
        top = sum((-1) ** (sum(e.count(o) for o in (1,))) * N([b + s for b, s in zip(base, e)])
                  for e in itertools.product((0, 1, 1, 2), repeat=k)) / 2 ** k
        third = max(abs(sum(c * N([b + (s if i == j else 0) for j, b in enumerate(base)])
                            for s, c in ((0, -1), (1, 3), (2, -3), (3, 1)))) for i in range(k))
        # direct check of Phi_z(E) - Phi_z(E') = N / (D_E D_E') with the full matrix on B'_z
        full = {p: V[p] for p in pts}
        for y, b in zip(Y, base):
            full[y] = b

        def Phi(e):
            M = [[(e - full[p] if p == q else F(0)) - (1 if nb(p, q) else 0) for q in pts] for p in pts]
            x = solve(M, [F(1 if p in Y else 0) for p in pts])
            return e - sum(c for p, c in zip(pts, x) if p in Y)

        a, _p = DP(E, S, base)
        b, _q = DP(E2, S2, base)
        ok = (Phi(E) - Phi(E2)) * a * b == N(base)
        print(D, d, size, "top coefficient == E - E':", top == E - E2, " third differences vanish:", third == 0,
              " identity for Phi:", ok)
