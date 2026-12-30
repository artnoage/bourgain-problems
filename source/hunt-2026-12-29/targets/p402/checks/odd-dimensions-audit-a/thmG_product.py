# Single-scale two-sided form of Theorem G (second derivation in AUDIT.md): on the product set P_r = Lambda_1(r) x (-r,r) in S^2
#   || 1_{P_r} B_chi 1_{P_r} || = (2 pi h)^{-1/2} * 2r * N_1(h; chi, r) * (1 + O(h^{2 rho -1})).
import numpy as np, sys
from thmG_circle import chi
from thmG_cantor import lam_points, power
def run(a, alph, h, rho, ppw=5.0, nz=6):
    r = h ** rho; lam = lam_points(a, alph, r)
    M = int(2 * np.pi * ppw / h); th = 2 * np.pi * (np.arange(M) + 0.5) / M; dth = 2 * np.pi / M
    best = np.full(M, 9.0)
    for sh in (-2 * np.pi, 0, 2 * np.pi):
        tt = th + sh; i = np.clip(np.searchsorted(lam, tt), 1, len(lam) - 1)
        best = np.minimum(best, np.minimum(np.abs(tt - lam[i - 1]), np.abs(tt - lam[i])))
    X = th[2 * np.sin(np.minimum(best, np.pi) / 2) <= r]
    C = np.cos(X[:, None] - X[None, :])
    D2 = 2 - 2 * C
    n1 = np.linalg.norm((2 * np.pi * h) ** -0.5 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2) * dth, 2)
    z, w = np.polynomial.legendre.leggauss(nz); z *= r; w *= r
    b = np.sqrt(1 - z ** 2); m = len(X); K = np.empty((nz * m, nz * m), complex)
    for i in range(nz):
        for j in range(nz):
            E2 = 2 - 2 * (b[i] * b[j] * C + z[i] * z[j])
            K[i * m:(i + 1) * m, j * m:(j + 1) * m] = np.sqrt(w[i] * w[j]) * dth / (2 * np.pi * h) * np.exp(1j / h * np.log(np.maximum(E2, 1e-300))) * chi(E2)
    n2 = power(K, 200)
    return n1, n2, n2 / ((2 * np.pi * h) ** -0.5 * 2 * r * n1), m
for (a, alph, name) in ((3, (0, 2), "delta=0.63"), (4, (0, 3), "delta=0.5")):
    for rho in (1.0, 0.75, 0.6):
        print(name, "rho=", rho, "; ratio (predicted 1+O(h^(2rho-1))):", ", ".join(f"h=1/{round(1/h)}: {run(a, alph, h, rho)[2]:.5f}" for h in (1/27, 1/81, 1/243))); sys.stdout.flush()
