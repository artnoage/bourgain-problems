r"""Tests for Section 3.

(1) 3.1: exact check of the off-diagonal recursion G(x,y) = -G(x,x) sum_u G_{Lambda\x}(u,y); of the constant 4 rho0^{1/2};
         Monte Carlo of the Claim for a small box at rho0 < 1/(64 D^2)
(2) 3.1: algebra of the constants
(3) 3.2: Jacobian |det J| = phi(c)^{-2}
(4) 3.2: E Q(c,y) = int Xi(E) dE with the transfer operators, for n = 2 (closed form) and n = 5
(5) 3.2: norm of K_E U K_E for several densities (Galerkin lower bounds for the norm), and inequality chain in the proof of the Claim
"""
import math
import numpy as np
import sympy as sp

rng = np.random.default_rng(7)


def hop(pts):
    n = len(pts)
    A = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            if sum(abs(u - w) for u, w in zip(pts[a], pts[b])) == 1:
                A[a, b] = 1
    return A


# (1)
pts = [(i, j) for i in range(3) for j in range(2)]
A = hop(pts)
n = len(pts)
Aq = sp.Matrix(A.astype(int))
Vq = [sp.Rational(int(a), 7) for a in rng.integers(-20, 20, n)]
E = sp.Rational(3, 11)
M = Aq + sp.diag(*Vq) - E * sp.eye(n)
G = M.inv()
ok = True
for x in range(n):
    idx = [i for i in range(n) if i != x]
    Gp = M.extract(idx, idx).inv()
    for y in range(n):
        if y == x:
            continue
        s = sum(Gp[idx.index(u), idx.index(y)] for u in range(n) if A[x, u] == 1)
        ok &= sp.simplify(G[x, y] + G[x, x] * s) == 0
print("(1) recursion for G exact:", ok)
r = sp.symbols('r', positive=True)
d = 1 / (4 * r)
print("    4 r d^{1/2} + d^{-1/2} - 4 r^{1/2} =", sp.simplify(4 * r * sp.sqrt(d) + 1 / sp.sqrt(d) - 4 * sp.sqrt(r)))
# Monte Carlo of the claim, D=2, uniform density on [-B,B] with rho0 = 1/(2B) < 1/256
pts = [(i, j) for i in range(4) for j in range(4)]
A = hop(pts)
n = len(pts)
D = 2
B = 140.0
rho0 = 1 / (2 * B)
q0 = 8 * D * math.sqrt(rho0)
S = 200000
for E in (0.0, 50.0, 139.0):
    H = np.broadcast_to(A, (S, n, n)).copy()
    H[:, np.arange(n), np.arange(n)] = rng.uniform(-B, B, (S, n)) - E
    e0 = np.zeros((S, n, 1))
    e0[:, 5, 0] = 1
    g = np.abs(np.linalg.solve(H, e0)[:, :, 0]) ** 0.5
    m = g.mean(axis=0)
    dist = np.array([abs(p[0] - pts[5][0]) + abs(p[1] - pts[5][1]) for p in pts])
    print(f"    E={E}: q0={q0:.3f}, max over y of E|G|^(1/2)/(4 rho0^.5 q0^|x-y|) =", np.max(m / (4 * rho0 ** .5 * q0 ** dist)))

# (3) Jacobian
def V_of(Ev, xi, c, n):
    """xi dict z -> value, z != c, sites 1..n"""
    V = np.zeros(n + 1)
    for z in range(1, n + 1):
        if z < c:
            V[z] = Ev - xi[z] - (1 / xi[z - 1] if z > 1 else 0)
        elif z == c:
            V[z] = Ev - (1 / xi[c - 1] if c > 1 else 0) - (1 / xi[c + 1] if c < n else 0)
        else:
            V[z] = Ev - xi[z] - (1 / xi[z + 1] if z < n else 0)
    return V[1:]


worst = 0
for trial in range(300):
    n = int(rng.integers(2, 7))
    c = int(rng.integers(1, n + 1))
    keys = [z for z in range(1, n + 1) if z != c]
    base = np.concatenate([[rng.normal()], rng.normal(size=n - 1)])
    base[1:] += np.sign(base[1:]) * 0.3
    f = lambda q: V_of(q[0], dict(zip(keys, q[1:])), c, n)
    J = np.zeros((n, n))
    h = 1e-6
    for k in range(n):
        dq = np.zeros(n)
        dq[k] = h
        J[:, k] = (f(base + dq) - f(base - dq)) / (2 * h)
    V = f(base)
    H = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    w, U = np.linalg.eigh(H)
    i = np.argmin(np.abs(w - base[0]))
    phi = U[:, i]
    worst = max(worst, abs(abs(np.linalg.det(J)) * phi[c - 1] ** 2 - 1), abs(w[i] - base[0]))
print("(3) max deviation of |det J| phi(c)^2 from 1:", worst)

# (4) transfer operators; quadrature with w = 1/y
B = 1.0
rho = lambda x: 0.5 * (np.abs(x) <= B)
# n = 2, c = 1, y = 2
V = rng.uniform(-1, 1, (4000000, 2))
mc = np.mean(1 / np.sqrt(1 + (V[:, 0] - V[:, 1]) ** 2 / 4))
Es = np.linspace(-3, 3, 1201)
x = np.linspace(-4, 4, 800001)
x = x[np.abs(x) > 1e-12]
Xi = [np.sum(1 / np.abs(x) * rho(e - 1 / x) * rho(e - x)) * (8 / 800000) for e in Es]
print("(4) n=2: Monte Carlo E Q(1,2) =", mc, " int Xi =", np.trapezoid(Xi, Es))


def EQ_transfer(n, c, y, NE=241, NT=6001):
    """int Xi(E)dE, functions are tabulated on a grid in theta, x = tan(theta)"""
    th = (np.arange(NT) + 0.5) / NT * math.pi - math.pi / 2
    xg = np.tan(th)
    dth = math.pi / NT
    jac = 1 + xg ** 2
    tot = []
    Es = np.linspace(-B - 2, B + 2, NE)
    for e in Es:
        phiE = rho(e - xg)
        # kernels K[x,y] = rho(E - x - 1/y); smooth the step by exact cell average in w=1/y: use fine midpoint only
        K = rho(e - xg[:, None] - 1 / xg[None, :])
        T0 = lambda f: K @ (f * jac) * dth
        T1 = lambda f: K @ (f * jac / np.abs(xg)) * dth
        f = phiE.copy()
        for _ in range(n - y):
            f = T0(f)
        for _ in range(y - c - 1):
            f = T1(f)
        h = phiE.copy()
        for _ in range(c - 1):
            h = T0(h)
        # U h (x) = |x|^{-1} h(1/x); grid symmetric under theta -> pi/2 - theta up to offset: interpolate in theta
        th2 = np.arctan(1 / xg)
        Uh = np.interp(th2, th, h) / np.abs(xg)
        tot.append(np.sum(Uh * f * jac) * dth)
    return np.trapezoid(tot, Es)


def EQ_mc(n, c, y, S=400000):
    V = rng.uniform(-1, 1, (S, n))
    H = np.zeros((S, n, n))
    H[:, np.arange(n), np.arange(n)] = V
    H[:, np.arange(n - 1), np.arange(1, n)] = 1
    H[:, np.arange(1, n), np.arange(n - 1)] = 1
    w, U = np.linalg.eigh(H)
    q = np.sum(np.abs(U[:, c - 1, :] * U[:, y - 1, :]), axis=1)
    return q.mean(), q.std() / math.sqrt(S)


for (n, c, y) in [(3, 1, 3), (4, 2, 4), (5, 2, 4)]:
    print(f"    n={n}, c={c}, y={y}: MC =", EQ_mc(n, c, y), " transfer =", EQ_transfer(n, c, y, NE=121, NT=3001))
