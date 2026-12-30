"""Exact zero modes at eta = 0, s = 0, E = 0, f = u delta_0 (explanation of the quadratic law in C8, C11 to C13).
HA = hA - Ah + u diag(A); h commutes with the reflection J: n -> p-n.  A = sum_j alpha_j |u_j><u_j| with zero diagonal solves HA = 0.
Check: singular values of the box operator at s = 0 and the law sigma_min ~ C s^2 (p = 1) in 220 bits."""
import numpy as np
from gmpy2 import mpfr
import num_highprec
from num_highprec import smin
num_highprec.TOL = "1e-6"
OM = (np.sqrt(5) - 1) / 2
lam, u = 10.0, 0.3
for p in (0, 1):
    L = 14
    n = np.arange(int(np.ceil(p / 2 - L)), int(np.floor(p / 2 + L)) + 1)
    ts = -p * OM / 2                                  # 2 t_* + p omega = 0 = -eta
    h = np.diag(np.cos(2 * np.pi * (ts + n * OM))) + (np.diag(np.ones(len(n) - 1), 1) + np.diag(np.ones(len(n) - 1), -1)) / lam
    I = np.eye(len(n))
    H = np.kron(h, I) - np.kron(I, h) + np.diag((u * I).ravel())
    w = np.sort(np.abs(np.linalg.eigvalsh(H)))
    J = np.eye(len(n))[::-1]                          # reflection; parity-adapted eigenvectors, because far pairs are degenerate in float64
    q, V = np.linalg.eigh(J); U = np.zeros_like(h); c = 0
    for sg in (-1, 1):
        Vs = V[:, np.abs(q - sg) < .5]; e, X = np.linalg.eigh(Vs.T @ h @ Vs); U[:, c:c + len(e)] = Vs @ X; c += len(e)
    A = U @ np.diag(np.linalg.svd(U ** 2)[2][-1]) @ U.T   # one vector of the kernel
    print(f"p={p}: |diag A| = {np.abs(np.diag(A)).max():.1e}, |H A| = {np.linalg.norm(H @ A.ravel()):.1e}, |A| = {np.linalg.norm(A):.3f}")
    s = np.linalg.svd(U ** 2, compute_uv=False)       # kernel of alpha -> diag(sum alpha_j |u_j><u_j|)
    print(f"p={p} L={L}: box {len(n)}, number of pairs {{a,p-a}}: {len(n) // 2}, eigenvalues of H below 1e-13: {(w < 1e-13).sum()}, singular values of (u_j(n)^2) below 1e-13: {(s < 1e-13).sum()}")
for x in ("1e-3", "1e-4", "1e-5", "1e-6", "1e-7", "1e-8"):
    r = smin((20, 1, 10, 0, {0: 3}, 0, mpfr(x), 0))
    print(f"p=1, eta=0, f=3 delta_0, E=0, L=20, s={x}: log10 sigma_min = {r:.3f}, sigma_min/s^2 = {10 ** (r - 2 * np.log10(float(x))):.1f}", flush=True)

# second order perturbation theory for the zero mode of the pair {a,p-a}: energy s^2 g_a^2 (u/lam) / delta_a^2
def pair(p, a, L=14):
    n = np.arange(int(np.ceil(p / 2 - L)), int(np.floor(p / 2 + L)) + 1)
    ts = -p * OM / 2
    h = np.diag(np.cos(2 * np.pi * (ts + n * OM))) + (np.diag(np.ones(len(n) - 1), 1) + np.diag(np.ones(len(n) - 1), -1)) / lam
    e, X = np.linalg.eigh(h)
    ia, ib = np.where(n == a)[0][0], np.where(n == p - a)[0][0]
    j = np.argsort(-(X[ia] ** 2 + X[ib] ** 2))[:2]
    g = 2 * np.pi * np.sin(2 * np.pi * (ts + a * OM))
    return abs(g), abs(e[j[0]] - e[j[1]])

for p, a in ((1, 1), (0, 1), (1, 2)):
    g, d = pair(p, a)
    print(f"p={p}, pair {{{a},{p - a}}}: |g_a| = {g:.4f}, splitting delta_a = {d:.4e}, predicted coefficient g_a^2 (u/lam)/delta_a^2 = {g * g * u / d ** 2:.4g}, crossover to the linear law at |s| ~ {d * d / (u * g):.1e}")
for x in ("1e-6", "1e-7", "1e-8"):
    r = smin((20, 0, 10, 0, {0: 3}, 0, mpfr(x), 0))
    print(f"p=0, eta=0, f=3 delta_0, E=0, L=20, s={x}: log10 sigma_min = {r:.3f}, sigma_min/s^2 = {10 ** (r - 2 * np.log10(float(x))):.4g}", flush=True)
