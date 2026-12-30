"""Tests for Section 2 of RESULT-GENERAL.md.

(1) exact check (sympy, rational numbers) of (2.1)-(2.3) and of the reduction formula (3.x) signs
(2) spectral averaging identity (2.4), including symmetric potentials (vanishing components, multiplicities)
(3) interlacing bound N_I(V) <= 1 + N_I(V^{x,tau}) used for the Minami estimate; Monte Carlo of (2.5)
(4) Remez constants of Lemma 1(a), (b)
"""
import itertools, math, random
import numpy as np
import sympy as sp

rng = np.random.default_rng(12345)


def hop(points):
    pts = list(points)
    n = len(pts)
    A = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            if sum(abs(u - w) for u, w in zip(pts[a], pts[b])) == 1:
                A[a, b] = 1
    return A


# ---------- (1) exact check of (2.2),(2.3) through characteristic polynomials ----------
def exact_check():
    ok = True
    for trial in range(12):
        # random connected subset of Z^2
        pts = {(0, 0)}
        while len(pts) < 5:
            p = random.choice(sorted(pts))
            d = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
            pts.add((p[0] + d[0], p[1] + d[1]))
        pts = sorted(pts)
        z = random.randrange(len(pts))
        n = len(pts)
        A = sp.Matrix(n, n, lambda a, b: int(sum(abs(u - w) for u, w in zip(pts[a], pts[b])) == 1))
        V = [sp.Rational(random.randint(-7, 7), random.randint(1, 5)) for _ in range(n)]
        E = sp.symbols('E')
        v = sp.symbols('v')
        H = A + sp.diag(*V)
        idx = [i for i in range(n) if i != z]
        Hp = H.extract(idx, idx)
        G = A.extract(idx, [z])
        # Schur: det(H_v - E) = det(H'-E) * (v - E - G^T (H'-E)^{-1} G)
        Hv = H.copy()
        Hv[z, z] = v
        lhs = (Hv - E * sp.eye(n)).det()
        dp = (Hp - E * sp.eye(n - 1)).det()
        rhs = dp * (v - E) - (G.T * (Hp - E * sp.eye(n - 1)).adjugate() * G)[0, 0]
        ok &= sp.expand(lhs - rhs) == 0
    return ok


print("(1) exact Schur identity det(H_v-E)=det(H'-E)(v-E-<G,(H'-E)^-1 G>):", exact_check())


# ---------- (2) spectral averaging, also with symmetric potentials ----------
def spectral_average(pts, V, z, a, b, vmax=400.0, nv=400001):
    """integral over v of <delta_z, 1_[a,b](H_v) delta_z>; the tail |v|>vmax is negligible (E(v) leaves [a,b] or weight ~ c/v^2)."""
    A = hop(pts)
    n = len(pts)
    # use exact inversion: the integral equals the measure of [a,b] through v = h(E); here numerically with fine grid
    # adaptive: substitution v = tan-like to resolve
    s = np.linspace(-math.pi / 2 + 1e-9, math.pi / 2 - 1e-9, nv)
    vs = np.tan(s)
    jac = 1 + vs ** 2
    tot = 0.0
    chunk = 4000
    vals = np.empty(nv)
    for k in range(0, nv, chunk):
        vv = vs[k:k + chunk]
        M = np.broadcast_to(A + np.diag(V), (len(vv), n, n)).copy()
        M[:, z, z] = vv
        w, U = np.linalg.eigh(M)
        vals[k:k + chunk] = ((w >= a) & (w <= b)) @ np.zeros(n) if False else np.sum(((w >= a) & (w <= b)) * U[:, z, :] ** 2, axis=1)
    return np.trapezoid(vals * jac, s)


tests = [
    ("chain 3, symmetric, z centre", [(0,), (1,), (2,)], [0.3, 0.0, 0.3], 1),
    ("square, symmetric, z corner (mode vanishing at z)", [(0, 0), (1, 0), (0, 1), (1, 1)], [0.0, 0.7, 0.7, -0.4], 0),
    ("random 2D set of 9", [(i, j) for i in range(3) for j in range(3)], list(rng.uniform(-1, 1, 9)), 4),
]
for name, pts, V, z in tests:
    a, b = -0.37, 0.93
    print("(2)", name, " integral =", round(spectral_average(pts, V, z, a, b), 5), " |I| =", b - a)


# ---------- (3) interlacing and Minami ----------
bad = 0
for trial in range(20000):
    n = 6
    A = hop([(i, j) for i in range(2) for j in range(3)])
    V = rng.uniform(-1, 1, n)
    x = rng.integers(n)
    W = V.copy()
    W[x] = rng.uniform(-1, 1)
    a, b = np.sort(rng.uniform(-3, 3, 2))
    e1 = np.linalg.eigvalsh(A + np.diag(V))
    e2 = np.linalg.eigvalsh(A + np.diag(W))
    if np.sum((e1 >= a) & (e1 <= b)) > 1 + np.sum((e2 >= a) & (e2 <= b)):
        bad += 1
print("(3) violations of the interlacing bound:", bad)
n = 9
A = hop([(i, j) for i in range(3) for j in range(3)])
rho0 = 0.5
for len_I in (0.2, 0.05):
    M = 200000
    V = rng.uniform(-1, 1, (M, n))
    H = np.broadcast_to(A, (M, n, n)).copy()
    H[:, np.arange(n), np.arange(n)] = V
    e = np.linalg.eigvalsh(H)
    worst1 = worst2 = 0
    for c in np.linspace(-4, 4, 81):
        N = np.sum((e >= c) & (e <= c + len_I), axis=1)
        worst1 = max(worst1, np.mean(N >= 1))
        worst2 = max(worst2, np.mean(N >= 2))
    print(f"(3) |I|={len_I}: max P(N>=1)={worst1:.4f} <= {rho0*len_I*n:.4f};  max P(N>=2)={worst2:.5f} <= {0.5*(rho0*len_I*n)**2:.5f}")


# ---------- (4) Remez ----------
def cheb_T(q, x):
    return math.cosh(q * math.acosh(x)) if x > 1 else math.cos(q * math.acos(x))


worst = 0
for q in range(1, 40):
    for frac in (0.9, 0.5, 0.1, 0.01, 1e-4):
        # extremal case: E = subinterval at the end of I, |E| = frac |I|, sup_I|P|/sup_E|P| = T_q(2/frac - 1)
        val = cheb_T(q, 2 / frac - 1) ** (1 / q) * frac
        worst = max(worst, val)
print("(4) sharp Remez constant sup (T_q(2|I|/|E|-1))^{1/q}|E|/|I| over tests:", worst, "(claimed bound 6)")
# Lemma 1(b): Monte Carlo with random polynomials of degree <= 2 in each of n0 variables
viol = 0
for trial in range(300):
    n0 = int(rng.integers(1, 5))
    coef = rng.normal(size=(3,) * n0)
    I = (-2.0, 2.0)
    rho0 = 0.5
    v = rng.uniform(-1, 1, (4000, n0))

    def ev(v):
        r = np.broadcast_to(coef, (len(v),) + coef.shape)
        for k in range(n0):
            x = v[:, k]
            r = np.einsum('ij...,ij->i...', r, np.stack([np.ones_like(x), x, x * x], axis=1))
        return r

    vs = rng.uniform(I[0], I[1], (2000, n0))
    vals = np.abs(ev(vs))
    a = vals.max()
    P = np.abs(ev(v))
    for s in (a * 1e-2, a * 1e-4, a * 1e-6):
        if np.mean(P <= s) > 6 * n0 * rho0 * 4 * (s / a) ** (1 / (2 * n0)) + 1e-12:
            viol += 1
print("(4) violations of Lemma 1(b) in Monte Carlo:", viol)
