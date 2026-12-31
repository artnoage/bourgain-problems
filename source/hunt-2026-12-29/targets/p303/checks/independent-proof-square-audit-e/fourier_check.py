"""Definition of R (0.1) against the published eigenvalues (arXiv:1302.7286v1, p. 32) for the Fourier and Grover coins on Z^2 (audit e).
a_n from the renewal equation with mu_n = P U^n P = int (D(k)C)^n dk (exact on a grid with more than n points)."""
import numpy as np
def series(C, n, L):
    k = np.arange(L) * 2 * np.pi / L
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    D = np.stack([np.exp(1j * K1), np.exp(-1j * K1), np.exp(1j * K2), np.exp(-1j * K2)], -1)
    U = D[..., :, None] * C
    P = np.broadcast_to(np.eye(4), U.shape).astype(complex)
    mu = [np.eye(4, dtype=complex)]
    for _ in range(n):
        P = U @ P
        mu.append(P.mean((0, 1)))
    mu = np.array(mu)
    a = np.zeros((n + 1, 4, 4), complex)
    for m in range(1, n + 1):
        a[m] = mu[m] - np.einsum("jab,jbc->ac", mu[m - 1:0:-1], a[1:m]) if m > 1 else mu[m]
    S = np.cumsum(np.einsum("nba,nbc->nac", a.conj(), a), axis=0)
    return S
w = 1j
F = 0.5 * np.array([[w ** (i * j) for j in range(4)] for i in range(4)])   # basis E,N,W,S as in the paper
G = 0.5 * (np.ones((4, 4)) - 2 * np.eye(4))
perm = [0, 2, 1, 3]   # E,W,N,S from E,N,W,S
for nm, C in (("Fourier", F), ("Grover", G)):
    C = C[np.ix_(perm, perm)]
    S = series(C, 480, 512)
    for n in (120, 240, 480):
        print(nm, n, np.round(np.linalg.eigvalsh(S[n])[::-1], 5))
