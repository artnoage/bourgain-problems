"""Numerical test of the exponents in Lemma 2.2, p = 2 (four factors).
S_0(k) = sum_{j2,j3,j4} |int psi_k psi_j2 psi_j3 psi_j4| prod j_l^-2          claimed <= C k^-2
S_1(k): split into the part where the derivative falls on psi_k and the part where it falls on psi_j2 (times 3),
sum_i 2i |d/dv_i ...|                                                        claimed <= C k^-1
The sup over v is replaced by the value at one random v (lower bound for the sup) - only the exponents are tested."""
import numpy as np, sys, time

rng = np.random.default_rng(5)


def run(tau, K, J, N, A, ks, label):
    a = np.arange(1, A + 1)
    S = a[:, None] + a[None, :]
    D = np.abs(a[:, None] - a[None, :])
    i = np.arange(1, N + 1)
    kap = i ** (-float(K))
    kap *= tau / (2 * kap.sum())
    v = rng.uniform(-1, 1, N) * kap
    H = np.diag(a.astype(float) ** 2)
    for m in i:
        H += v[m - 1] * ((S == 2 * m).astype(float) - (D == 2 * m).astype(float))
    lam2, U = np.linalg.eigh(H)
    U = U * np.sign(np.diag(U))[None, :]
    # quadrature: products of four functions, exact for degree < 2*nx in cosines
    nx = 2 * A + 8
    x = (np.arange(nx) + 0.5) * np.pi / nx
    phi = np.sqrt(2 / np.pi) * np.sin(np.outer(x, a))      # nx, A
    psi = phi @ U                                           # nx, A
    gap = lam2[None, :] - lam2[:, None]
    np.fill_diagonal(gap, np.inf)
    dpsi = np.zeros((N, nx, J), dtype=np.float32)           # 2i d psi_j / dv_i
    for m in i:
        M = U.T @ (((S == 2 * m).astype(float) - (D == 2 * m).astype(float)) @ U)
        dU = U @ (M / gap)
        dpsi[m - 1] = (2 * m * (phi @ dU[:, :J])).astype(np.float32)
    w = np.pi / nx
    j = np.arange(1, J + 1)
    iu, ju = np.triu_indices(J)
    mult = np.where(iu == ju, 1.0, 2.0)
    G = (psi[:, iu] * psi[:, ju]).astype(np.float32)        # nx, pairs (j3<=j4)
    wt = (mult / (j[iu] ** 2 * j[ju] ** 2.0)).astype(np.float32)
    out = []
    for k in ks:
        s0 = 0.0
        s1k = 0.0
        s1j = 0.0
        for j2 in range(1, J + 1):
            f = (psi[:, k - 1] * psi[:, j2 - 1]).astype(np.float32)
            s0 += (np.abs(f @ G) @ wt) * w / j2 ** 2
            B1 = (dpsi[:, :, k - 1] * psi[:, j2 - 1].astype(np.float32)[None, :]) @ G     # N, pairs
            s1k += (np.abs(B1).sum(0) @ wt) * w / j2 ** 2
            B2 = (dpsi[:, :, j2 - 1] * psi[:, k - 1].astype(np.float32)[None, :]) @ G
            s1j += 3 * (np.abs(B2).sum(0) @ wt) * w / j2 ** 2
        out.append((k, s0 * k ** 2, s1k * k, s1j * k))
        print(label, "k=%3d  k^2 S0 = %8.4f   k S1(der. on psi_k) = %8.4f   k S1(der. on psi_j2) = %8.4f" % out[-1], flush=True)
    return out


t = time.time()
run(0.0, 2.0, 60, 60, 260, [1, 2, 3, 5, 8, 12, 17, 24, 34, 48], "V=0      ")
run(0.125, 2.0, 60, 60, 260, [1, 2, 3, 5, 8, 12, 17, 24, 34, 48], "tau=1/8  ")
print("time", time.time() - t)
