"""Numerical illustration (floating point, Monte Carlo, no proof) of Proposition 6 with letters of real Schottky groups.

mean over (b_1,...,b_k), letters with |p_b-q_a|,|p_a'-q_b| >= c2, of exp(i<N,O_a0 Z_1 ... O_a(k-1) Z_k> + i sum_j c_j (zeta_1...zeta_k)^(2j)),
for fixed random letters a_0,...,a_k; |frequency| = M. Shown: maximum and median over random directions of the frequency.
Letters are normalised by the median of zeta (a harmless dilation of the frequency).
"""
import numpy as np
from schottky_test import generators, words, arrays

rng = np.random.default_rng(6)


def pair_letters(A, a, a1, tau, c2, d):
    P, Q, L, O = A
    u, w = P - Q[a], P[a1] - Q
    nu, nw = np.linalg.norm(u, axis=1), np.linalg.norm(w, axis=1)
    m = (nu >= c2) & (nw >= c2)
    u, w, nu, nw, L, O = u[m], w[m], nu[m], nw[m], L[m], O[m]
    R1 = np.eye(d) - 2 * u[:, :, None] * u[:, None, :] / (nu ** 2)[:, None, None]
    R2 = np.eye(d) - 2 * w[:, :, None] * w[:, None, :] / (nw ** 2)[:, None, None]
    z = L / tau / (nu * nw) ** 2
    z = z / np.median(z)
    return z, A[3][a] @ R1 @ O @ R2


def sample(A, tau, k, c2, d, n):
    while True:
        a = rng.integers(len(A[2]), size=k + 1)
        data = [pair_letters(A, a[l], a[l + 1], tau, c2, d) for l in range(k)]
        if min(len(z) for z, _ in data) > 0.3 * len(A[2]):
            break
    X = None
    r = np.ones(n)
    for z, U in data:
        i = rng.integers(len(z), size=n)
        r = r * z[i]
        X = U[i] if X is None else np.einsum("nij,njk->nik", X, U[i])
    return r, X * r[:, None, None]


def table(name, A, tau, d, J, ks, c2, n=400000, dirs=12):
    print(f"\n{name}: d={d}, J={J}, {len(A[2])} letters; columns M = 3, 10, 30, 100, 300, 1000, 3000")
    Ms = [3, 10, 30, 100, 300, 1000, 3000]
    for k in ks:
        r, X = sample(A, tau, k, c2, d, n)
        x = X.reshape(n, -1)
        t = np.stack([r ** (2 * j) for j in range(1, J + 1)], 1)
        for kind in ("N only", "c only", "both"):
            vals = np.zeros((dirs, len(Ms)))
            for q in range(dirs):
                N = rng.normal(size=d * d)
                N /= np.linalg.norm(N)
                c = rng.normal(size=J)
                c /= np.linalg.norm(c)
                ph = {"N only": x @ N, "c only": t @ c, "both": (x @ N + t @ c) / 2 ** 0.5}[kind]
                vals[q] = [abs(np.exp(1j * M * ph).mean()) for M in Ms]
            print(f"  k={k} {kind:7s} max", np.round(vals.max(0), 4), " median", np.round(np.median(vals, 0), 4))
    print(f"  (Monte Carlo noise about {n ** -0.5:.4f})")


if __name__ == "__main__":
    c = np.array([[1.0, 0.1], [-0.9, 0.35], [0.25, 1.05], [-0.3, -1.0], [0.05, 0.1], [0.95, -0.95]])
    A2 = arrays(words(generators(2, c, 0.40), 6e-6))
    for J in (1, 2):
        table("Schottky group in PSL(2,C)", A2, 6e-6, 2, J, (1, 2, 3, 4), 0.25)
    V = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    V = V[[0, 7, 1, 6, 2, 5, 3, 4]] * 0.6 + 0.06 * np.random.default_rng(402).normal(size=(8, 3))
    A3 = arrays(words(generators(3, V, 0.50), 0.0015))
    table("Schottky group in Isom(H^4)", A3, 0.0015, 3, 2, (1, 2, 3, 4), 0.25)
