# Numerical tests for the changes of the addendum to [B] after version 9 (items 1-5, 14, 19). Evidence, not proof.
import os

# with one BLAS thread per core this script takes more than ten minutes, with two threads about 20 seconds
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "2"
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(5)
NQ = 6000
x = (np.arange(NQ) + 0.5) * np.pi / NQ          # midpoint rule: exact for the trigonometric sums used here
w = np.pi / NQ


def sines(n):
    return np.sqrt(2 / np.pi) * np.sin(np.outer(np.arange(1, n + 1), x))


def galerkin(V, n):
    """V may be complex; H is complex symmetric. Eigenfunctions with int psi^2 = 1 (no conjugation)."""
    phi = sines(n)
    H = (phi * (V * w)) @ phi.T + np.diag(np.arange(1, n + 1) ** 2).astype(V.dtype)
    if np.isrealobj(V):
        ev, U = np.linalg.eigh(H)
        U = U * np.where(U[np.arange(n), np.arange(n)] < 0, -1, 1)
        return ev, U, phi
    ev, U = np.linalg.eig(H)
    o = np.argsort(ev.real)
    ev, U = ev[o], U[:, o]
    U = U / np.sqrt(np.sum(U * U, axis=0))
    return ev, U, phi


def E_from_U(U, J, I):
    """the double sum in item 1"""
    n = U.shape[0]
    a = np.arange(1, n + 1)
    S = a[:, None] + a[None, :]
    D = np.abs(a[:, None] - a[None, :])
    E = np.zeros((J, I), dtype=U.dtype)
    for j in range(J):
        T = np.outer(U[:, j], U[:, j])
        T[j, j] -= 1
        p = np.bincount(S.ravel(), T.real.ravel(), 2 * n + 1) - np.bincount(D.ravel(), T.real.ravel(), 2 * n + 1)
        if np.iscomplexobj(U):
            p = p + 1j * (np.bincount(S.ravel(), T.imag.ravel(), 2 * n + 1) - np.bincount(D.ravel(), T.imag.ravel(), 2 * n + 1))
        E[j] = p[2 * np.arange(1, I + 1)]
    return E


def E_direct(psi, J, I):
    c = np.cos(2 * np.outer(x, np.arange(1, I + 1)))
    E = -2 * (psi[:J] ** 2 * w) @ c
    E[np.arange(min(J, I)), np.arange(min(J, I))] -= 1
    return E


def bound(j, b, n=4000, extra=1.0):
    a = np.arange(1, n + 1)
    d = np.abs(a * a - j * j).astype(float)
    u = np.where(a == j, 0, 2 * b / np.where(d == 0, 1, d))
    s1, s2 = u.sum(), (u ** 2).sum()
    return 2 * (s2 + 2 * extra * s1 + s1 ** 2)


print("== items 1 and 4: formula for E_ji and estimate (9) ==")
n, J, I = 260, 60, 120
pots = {
    "3cos x-2cos2x+x": 3 * np.cos(x) - 2 * np.cos(2 * x) + x,
    "6 sign(1-x)": 6 * np.sign(1.0 - x),
    "random +-6 steps": 6 * np.sign(rng.standard_normal(40))[np.minimum((x / np.pi * 40).astype(int), 39)],
}
for name, V in pots.items():
    ev, U, phi = galerkin(V, n)
    psi = U.T @ phi
    E1, E2 = E_from_U(U, J, I), E_direct(psi, J, I)
    b = np.abs(V).max()
    js = np.arange(1, J + 1)
    rows = np.abs(E1).sum(axis=1)
    R = rows * js / np.log(js + 1)
    ok = all(rows[j - 1] <= bound(j, b) for j in js)
    print(f"  {name:18s} |double sum - integral| <= {np.abs(E1 - E2).max():.1e};  max_j j/log(j+1) sum_i|E_ji| = {R.max():.2f};"
          f"  rows below 2[..] of (3): {ok}")
s0 = np.array([1.0, -2.0])
for ds in (np.array([0.3j, -0.2j]), np.array([0.2 + 0.4j, 0.1 - 0.4j])):
    s = s0 + ds
    V = (pots["6 sign(1-x)"] + s[0] * np.cos(2 * x) + s[1] * np.cos(4 * x)).astype(complex)
    ev, U, phi = galerkin(V, n)
    psi = U.T @ phi
    E1, E2 = E_from_U(U, J, I), E_direct(psi, J, I)
    js = np.arange(1, J + 1)
    R = np.abs(E1).sum(axis=1) * js / np.log(js + 1)
    print(f"  complex s={s}: |double sum - integral| <= {np.abs(E1 - E2).max():.1e};  max_j ... = {R.max():.2f};"
          f"  max ||psi_j||^2 = {(np.abs(U) ** 2).sum(axis=0)[:J].max():.4f};  max|lambda_j-j^2| = {np.abs(ev[:J] - js ** 2).max():.2f}")

print("== items 2 and 3: quotient formula, Cauchy-Riemann test ==")
V0 = pots["6 sign(1-x)"]


def data(s, n=160):
    V = (V0 + s[0] * np.cos(2 * x) + s[1] * np.cos(4 * x)).astype(complex)
    return galerkin(V, n)


_, U0, _ = galerkin(V0 + s0[0] * np.cos(2 * x) + s0[1] * np.cos(4 * x), 160)
worst_den, worst_q = 0, 0
for _ in range(20):
    s = s0 + 0.35 * (rng.uniform(-1, 1, 2) + 1j * rng.uniform(-1, 1, 2)) / np.sqrt(2)
    _, U, phi = data(s)
    for j in range(30):
        P = np.outer(U[:, j], U[:, j])
        f = U0[:, j].astype(complex)
        Pf = P @ f
        den = f @ Pf
        worst_den = max(worst_den, abs(den - 1))
        lhs = (U[:, j] @ phi) ** 2
        rhs = (Pf @ phi) ** 2 / den
        worst_q = max(worst_q, np.abs(lhs - rhs).max())
print(f"  max |psi_j^2-(P f)^2/int f P f| = {worst_q:.1e},  max |denominator-1| = {worst_den:.3f} (claim <= 1/4)")


def F(s, n=160, M=60):
    _, U, phi = data(s, n)
    E = E_from_U(U, M, M)
    return np.linalg.det(np.eye(M) + E) * np.exp(-np.trace(E)), E


h = 1e-4
for k in range(2):
    e = np.eye(2)[k]
    Fx = (F(s0 + h * e)[0] - F(s0 - h * e)[0]) / (2 * h)
    Fy = (F(s0 + 1j * h * e)[0] - F(s0 - 1j * h * e)[0]) / (2 * h)
    Ex = (F(s0 + h * e)[1] - F(s0 - h * e)[1]) / (2 * h)
    Ey = (F(s0 + 1j * h * e)[1] - F(s0 - 1j * h * e)[1]) / (2 * h)
    print(f"  variable s_{k + 1}: |F_x| = {abs(Fx):.3e}, |F_x + i F_y| = {abs(Fx + 1j * Fy):.1e};"
          f"  Hilbert-Schmidt norm of E_x: {np.linalg.norm(Ex):.3e}, of E_x + i E_y: {np.linalg.norm(Ex + 1j * Ey):.1e}")

print("== item 5: Fejer means, V_1 = 2cos x + 1.5 sign(1-x), G = 3 ==")
V1 = 2 * np.cos(x) + 1.5 * np.sign(1 - x)
S1 = (V1 + V1[::-1]) / 2
A = (V1 - V1[::-1]) / 2
G = 3.0
Sst = G ** 2 * (x - np.pi / 2) ** 2 - S1


def Freal(V, n=200, M=80):
    _, U, _ = galerkin(V, n)
    E = E_from_U(U, M, M)
    return np.linalg.det(np.eye(M) + E) * np.exp(-np.trace(E))


target = Freal(A + G ** 2 * (x - np.pi / 2) ** 2)
odd = max(abs(np.sum(Sst * np.cos((2 * i - 1) * x)) * w) for i in range(1, 40))
print(f"  largest odd cosine coefficient of S*: {odd:.1e};  F(A+G^2 y^2) = {target:.6e}")
for k in (4, 16, 64, 256):
    sig = np.full_like(x, np.sum(Sst) * w / np.pi)
    c0 = sig[0]
    for m in range(2, k, 2):
        sig += (1 - m / k) * (2 / np.pi) * np.sum(Sst * np.cos(m * x)) * w * np.cos(m * x)
    print(f"  k={k:4d}: max|sigma_k|={np.abs(sig).max():.3f} <= {np.abs(Sst).max():.3f}; L2 error {np.sqrt(np.sum((sig - Sst) ** 2) * w):.3f};"
          f"  F(V_1+sigma_k) = {Freal(V1 + sig):.6e};  without the constant term: {Freal(V1 + sig - c0):.6e}")

print("== item 14: Lemma 3 at V = (3 pi^2/8) cos x, eps = sgn c ==")
V = 3 * np.pi ** 2 / 8 * np.cos(x)
ev, U, phi = galerkin(V, 260)
M = 120
E = E_direct(U.T @ phi, M, M)
B = np.eye(M) + E
u, sv, vt = np.linalg.svd(B)
c = u[:, -1]
c = c * np.sign(c[0])
print(f"  smallest singular values of B: {sv[-1]:.1e}, {sv[-2]:.2e};  max_i |sum_j c_j B_ji| = {np.abs(c @ B).max():.1e}")
print("  c_1..c_8 =", np.array2string(c[:8], precision=6))
bnorm = np.abs(B).sum(axis=1).max()
print(f"  sup_j sum_i |B_ji| = {bnorm:.3f};  sum |c_j| = {np.abs(c).sum():.4f};  tails below about 1e-12 are rounding errors")
for N in (2, 4, 6, 8, 10, 14):
    tail = np.abs(c[N:]).sum()
    head = np.abs(c[:N]).sum()
    print(f"    N={N:3d}: sum_(j>N)|c_j| = {tail:.2e};  the inequality of item 14 forces C_0 >= {7 / 8 * head / (bnorm * max(tail, 1e-300)):.2e}")


def least_residual(N, C0):
    BN = B[:N, :N]
    eps = np.sign(c[:N])
    A_ub = np.block([[BN, -np.ones((N, 1))], [-BN, -np.ones((N, 1))]])
    b_ub = np.concatenate([eps, -eps])
    r = linprog(np.r_[np.zeros(N), 1.0], A_ub=A_ub, b_ub=b_ub, bounds=[(-C0, C0)] * N + [(0, None)], method="highs")
    assert r.status == 0, r.message
    return np.abs(BN @ r.x[:N] - eps).max()


for C0 in (10, 100, 1000):
    print(f"  C_0={C0:5d}: least possible max_j |z_j-eps_j| for N=2,4,6,8,10,14:",
          " ".join(f"{least_residual(N, C0):.4f}" for N in (2, 4, 6, 8, 10, 14)), " (Lemma 3 needs <= 0.125)")

print("== item 19: boxes in the variables v_i/(2i) ==")
K = 1.5
N = 3000
i = np.arange(1, N + 1)
kap, kap1 = 0.5 * i ** -K, 0.2 * i ** -1.3
worst = 0
for m0 in (6, 12, 20, 30):
    bnd = 2 * (np.minimum(2 * kap, 4 * i * 2.0 ** -m0) + np.minimum(2 * kap1, 4 * i * 2.0 ** -m0)).sum()
    for _ in range(300):
        tot = 0
        for ka in (kap, kap1):
            kt = ka / (2 * i)
            hh = np.where(kt <= 2.0 ** -m0, 0, np.ceil(np.log2(np.maximum(kt * 2.0 ** m0, 1))))
            tau = kt / 2.0 ** hh
            vs = rng.uniform(-kt, kt)
            cell = np.floor((vs + kt) / (2 * tau))
            lo = -kt + 2 * tau * cell
            v = np.where(rng.uniform(size=N) < 0.5, lo, lo + 2 * tau)     # corners of the box
            tot += 2 * (2 * i * np.abs(v - vs)).sum()
        worst = max(worst, tot / bnd)
    print(f"  m_0={m0:3d}: bound for the first sum = {bnd:.4f}")
print(f"  largest quotient (l1 distance of two points of a box)/(bound) = {worst:.3f} (claim <= 1)")
