"""Numerical test of Lemma 2.1 (a), (b), (c) in the sine basis, for random potentials of the kind (1.1).
W_ab = <phi_a, V phi_b>.  All derivative formulas are the ones of the text; they are also compared with finite differences."""
import numpy as np

rng = np.random.default_rng(1)


def build(A, N, tau, K, share1=0.5, odd=True):
    """returns W1 (matrix of V_1), list of dW_i (matrices), kappa"""
    a = np.arange(1, A + 1)
    S = a[:, None] + a[None, :]
    D = np.abs(a[:, None] - a[None, :])
    # V_1 = sum_k w_k cos kx, k>=0 (also odd k); <phi_a, cos kx phi_b> = (1_{|a-b|=k} - 1_{a+b=k})/2 for k>=1, delta_ab for k=0
    kmax = 60
    w = rng.uniform(-1, 1, kmax + 1) / (1 + np.arange(kmax + 1)) ** 1.1
    if not odd:
        w[1::2] = 0
    w *= share1 * tau / np.sum(np.abs(w))
    W1 = w[0] * np.eye(A)
    for k in range(1, kmax + 1):
        W1 += 0.5 * w[k] * ((D == k).astype(float) - (S == k).astype(float))
    i = np.arange(1, N + 1)
    kappa = i ** (-float(K))
    kappa *= (1 - share1) * tau / (2 * kappa.sum())
    dW = [((S == 2 * m).astype(float) - (D == 2 * m).astype(float)) for m in i]
    return W1, dW, kappa


def spectral(W1, dW, v):
    A = W1.shape[0]
    H = np.diag(np.arange(1, A + 1).astype(float) ** 2) + W1
    for m, x in enumerate(v):
        H += x * dW[m]
    lam2, U = np.linalg.eigh(H)
    s = np.sign(np.diag(U))
    U = U * s[None, :]
    return lam2, U


def derivs(lam2, U, dW, N):
    """2i d/dv_i U_aj  and  d/dtilde v_i lambda_j"""
    A = len(lam2)
    gap = lam2[None, :] - lam2[:, None]          # gap[b,j] = lam_j^2 - lam_b^2
    np.fill_diagonal(gap, np.inf)
    dU = np.zeros((N, A, A))
    dlam = np.zeros((N, A))
    for m in range(N):
        M = U.T @ dW[m] @ U                       # <psi_b, dV psi_j>
        dU[m] = 2 * (m + 1) * (U @ (M / gap))
        dlam[m] = (m + 1) / np.sqrt(lam2) * np.diag(M)
    return dU, dlam


for tau, K in [(1 / 150, 1.5), (1 / 150, 4.0), (1 / 8, 1.5), (1 / 8, 4.0)]:
    A, N = 160, 40
    J = 60                                        # rows/columns reported (truncation of the basis harmless there)
    W1, dW, kappa = build(A, N, tau, K)
    sup0 = np.zeros((A, A))
    supd = np.zeros((N, A, A))
    supl = np.zeros((N, A))
    supd_l = 0
    for trial in range(12):
        v = rng.uniform(-1, 1, N) * kappa if trial else np.zeros(N)
        if trial in (1, 2):
            v = np.sign(rng.uniform(-1, 1, N)) * kappa
        lam2, U = spectral(W1, dW, v)
        dU, dlam = derivs(lam2, U, dW, N)
        if trial == 3:                            # finite difference check
            h = 1e-5
            m = 6
            vp, vm = v.copy(), v.copy()
            vp[m] += h
            vm[m] -= h
            lp, Up = spectral(W1, dW, vp)
            lm, Um = spectral(W1, dW, vm)
            e1 = np.abs((Up - Um) / (2 * h) * 2 * (m + 1) - dU[m])[:J, :J].max()
            e2 = np.abs((np.sqrt(lp) - np.sqrt(lm)) / (2 * h) * 2 * (m + 1) - dlam[m])[:J].max()
            supd_l = (e1, e2)
        sup0 = np.maximum(sup0, np.abs(U))
        supd = np.maximum(supd, np.abs(dU))
        E = dlam.copy()
        E[np.arange(N), np.arange(N)] -= 1
        supl = np.maximum(supl, np.abs(E))
        assert np.all(np.abs(np.sqrt(lam2[:J]) - np.arange(1, J + 1)) <= tau / np.arange(1, J + 1) + 1e-12)
    a = np.arange(1, J + 1)
    dist = np.abs(a[:, None] - a[None, :]).astype(float)
    dist2 = np.abs(a[:, None] ** 2 - a[None, :] ** 2).astype(float)
    n1 = sup0[:J, :J] + supd[:, :J, :J].sum(0)
    off = dist > 0
    print(f"tau={tau:.5f} K={K}: (a) max_j<=N sum_i sup|d(lam_j - tv_j)| = {supl[:, :N].sum(0).max():.5f} (<= 0.0625 claimed for tau<=1/150);"
          f" (b) max |a^2-j^2| |U_aj| = {(dist2 * sup0[:J, :J])[off].max():.4f} (<= 2 tau = {2*tau:.4f});"
          f" max |a-j| ||U_aj||_1 = {(dist * n1)[off].max():.3f}; max ||U_jj||_1 = {np.diag(n1).max():.4f}; fd errors {supd_l}")
s = [sum(1 / abs(a * a - j * j) for a in range(1, 200000) if a != j) for j in range(1, 30)]
print("max_j sum_{a!=j} 1/|a^2-j^2| =", max(s), "at j =", 1 + int(np.argmax(s)), " 41/48 =", 41 / 48)
