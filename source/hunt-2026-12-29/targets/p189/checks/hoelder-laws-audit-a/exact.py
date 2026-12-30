"""Exact (symbolic / rational / certified) checks of the identities used in Sections 1 and 2."""
import random
from fractions import Fraction as Fr
import sympy as sp
import flint
from flint import fmpq_mat, fmpq, fmpq_poly, arb, ctx

random.seed(5)
ok = True


def rq(k=9):
    return fmpq(random.randint(-99, 99), random.randint(1, k))


def lap(shape, eps):
    from itertools import product
    pts = list(product(*[range(s) for s in shape]))
    n = len(pts)
    A = [[eps if sum(abs(a - b) for a, b in zip(p, q)) == 1 else fmpq(0) for q in pts] for p in pts]
    return pts, A


# --- (1.1): <d_x,(H-z)^{-1} d_x> = 1/(V_x - a), a independent of V_x;  a(z)=e+ i delta + sum over neighbours of G_{minor}
print("(1.1), Schur complement, exact over Q (real z not in the spectrum):")
for shape in ((5,), (3, 3), (2, 2, 3)):
    for _ in range(4):
        eps = rq()
        pts, A = lap(shape, eps)
        n = len(pts)
        z = rq()
        V = [rq() for _ in range(n)]
        x = random.randrange(n)
        vals = []
        for vx in (V[x], V[x] + 1, V[x] - fmpq(7, 3)):
            M = fmpq_mat(n, n, [A[i][j] + (((vx if i == x else V[i]) - z) if i == j else 0) for i in range(n) for j in range(n)])
            Gxx = M.inv()[x, x]
            vals.append(vx - 1 / Gxx)
        keep = [i for i in range(n) if i != x]
        m = fmpq_mat(n - 1, n - 1, [A[i][j] + ((V[i] - z) if i == j else 0) for i in keep for j in keep]).inv()
        a = z + sum((A[x][keep[i]] * m[i, j] * A[keep[j]][x] for i in range(n - 1) for j in range(n - 1)), fmpq(0))
        ok &= all(v == a for v in vals)
print("   ", ok)

# --- (2.3) depleted resolvent identity: G_L(x,y) = -eps G_L(x,x) sum_{w~x} G_{L\x}(w,y)
print("(2.3):")
for shape in ((6,), (3, 3), (2, 3, 2)):
    for _ in range(4):
        eps = rq()
        pts, A = lap(shape, eps)
        n = len(pts)
        z = rq()
        V = [rq() for _ in range(n)]
        G = fmpq_mat(n, n, [A[i][j] + ((V[i] - z) if i == j else 0) for i in range(n) for j in range(n)]).inv()
        x, y = random.sample(range(n), 2)
        keep = [i for i in range(n) if i != x]
        g = fmpq_mat(n - 1, n - 1, [A[i][j] + ((V[i] - z) if i == j else 0) for i in keep for j in keep]).inv()
        rhs = -G[x, x] * sum((A[x][w] * g[keep.index(w), keep.index(y)] for w in keep), fmpq(0))
        ok &= rhs == G[x, y]
print("   ", ok)

# --- transfer matrices (eps=1): T(v)=[[e-v,-1],[1,0]] ; A_[1,n]=T(v_n)...T(v_1); (1,1) entry = det(e-H_n) (sign +)
print("transfer matrices, Cramer, corner Green function, symbolic:")
e = sp.symbols("e")
for n in range(1, 7):
    v = sp.symbols("v1:%d" % (n + 1))
    A = sp.eye(2)
    for k in range(n):
        A = sp.Matrix([[e - v[k], -1], [1, 0]]) * A
    H = sp.zeros(n)
    for i in range(n):
        H[i, i] = v[i]
        if i + 1 < n:
            H[i, i + 1] = H[i + 1, i] = 1
    det = sp.expand((e * sp.eye(n) - H).det(method="berkowitz"))
    d1 = sp.expand((e * sp.eye(n - 1) - H[:n - 1, :n - 1]).det(method="berkowitz")) if n > 1 else sp.Integer(1)
    d2 = sp.expand((e * sp.eye(n - 1) - H[1:, 1:]).det(method="berkowitz")) if n > 1 else sp.Integer(1)
    d3 = sp.expand((e * sp.eye(n - 2) - H[1:n - 1, 1:n - 1]).det(method="berkowitz")) if n > 2 else (sp.Integer(1) if n == 2 else sp.Integer(0))
    t = [sp.expand(A[0, 0] - det) == 0, sp.expand(A[1, 0] - d1) == 0, sp.expand(A[0, 1] + d2) == 0, sp.expand(A[1, 1] + d3) == 0]
    ok &= all(t)
    # corner element: |G(1,n;e)| = 1/|det(e-H)|: cofactor
    if n > 1:
        minor = (H - e * sp.eye(n))[[i for i in range(n) if i != n - 1], [j for j in range(n) if j != 0]]
        c = sp.expand(minor.det(method="berkowitz"))
        ok &= c in (1, -1)
print("   ", ok)

# --- G(x,y) in an interval: |G_[1,n](x,y)| = |D_[1,x-1]| |D_[y+1,n]| / |D_[1,n]|, x<y
print("Cramer inside an interval, exact over Q:")
for _ in range(30):
    n = random.randint(2, 9)
    V = [rq() for _ in range(n)]
    z = rq()
    G = fmpq_mat(n, n, [(V[i] - z) if i == j else (fmpq(1) if abs(i - j) == 1 else fmpq(0)) for i in range(n) for j in range(n)])

    def D(a, b):
        m = b - a
        if m <= 0:
            return fmpq(1)
        return fmpq_mat(m, m, [G[a + i, a + j] for i in range(m) for j in range(m)]).det()
    if D(0, n) == 0:
        continue
    Gi = G.inv()
    x, y = sorted(random.sample(range(n), 2))
    ok &= abs(Gi[x, y]) == abs(D(0, x) * D(y + 1, n) / D(0, n))
print("   ", ok)
print("ALL EXACT CHECKS:", ok)
