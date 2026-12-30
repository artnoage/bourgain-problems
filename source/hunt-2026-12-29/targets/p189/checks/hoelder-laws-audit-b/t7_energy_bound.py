"""Illustration of finding 1(i): lambda<0, V>=0 unbounded (exponential law), one-site datum.
Bound: M(t)^p >= (p+1)(-H-(2D|eps|+B_-)nu)/(|lambda| nu) with B_-=0, eps=1. Splitting method; not a proof."""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(5)


def hop(D, L):
    n = L**D
    A = np.zeros((n, n))
    pts = list(np.ndindex(*([L] * D)))
    pos = {q: i for i, q in enumerate(pts)}
    for q in pts:
        for a in range(D):
            r = list(q)
            r[a] += 1
            r = tuple(r)
            if r in pos:
                A[pos[q], pos[r]] = A[pos[r], pos[q]] = 1
    return A, pos[tuple([L // 2] * D)]


def run(D, L, p, lam, nu, T, dt):
    A, c = hop(D, L)
    n = len(A)
    V = rng.exponential(1.0, n)
    u = np.zeros(n, complex)
    u[c] = np.sqrt(nu)
    U = expm(-1j * dt * A)

    def energy(u):
        return (np.vdot(u, A @ u).real + (V * abs(u)**2).sum()
                + lam / (p + 1) * (abs(u)**(2 * p + 2)).sum())

    H0, mn = energy(u), np.inf
    for _ in range(int(T / dt)):
        u = np.exp(-0.5j * dt * (V + lam * abs(u)**(2 * p))) * u
        u = U @ u
        u = np.exp(-0.5j * dt * (V + lam * abs(u)**(2 * p))) * u
        mn = min(mn, (abs(u)**2).max())
    return H0, energy(u), mn**p, (p + 1) * (-H0 - 2 * D * nu) / (abs(lam) * nu)


for D, L in ((1, 61), (2, 15)):
    for p in (1, 2):
        H0, H1, m, b = run(D, L, p, -(p + 1) * (2 * D + 4.0), 1.0, 20, 0.002)
        print(f"D={D} p={p}  H(0)={H0:.6f} H(T)={H1:.6f}  min M^p={m:.4f}  bound={b:.4f}  ok={m >= b}")
