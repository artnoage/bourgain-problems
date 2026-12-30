"""Sanity test of the statements (iii), (iv), of 1.3 item 3 and of Prop. 5.2(c),(d) for a truncated system with 3 or 4 modes:
the torus is computed by a Lindstedt iteration (coefficient of psi_j cos(theta_j) prescribed), then the action integrals are computed for all
values of the other angles, and  sum_{l_j != 0, l != -e_j} |q_{j,l}| / I_j^{1/2}."""
import numpy as np, itertools

rng = np.random.default_rng(7)


def setup(N, tau=0.1, A=60, seed=0):
    r = np.random.default_rng(seed)
    a = np.arange(1, A + 1)
    S = a[:, None] + a[None, :]
    D = np.abs(a[:, None] - a[None, :])
    i = np.arange(1, 21)
    v = r.uniform(-1, 1, 20) * i ** -2.0
    w = r.uniform(-1, 1, 20) * i ** -2.0
    sc = tau / (2 * np.sum(np.abs(v)) + np.sum(np.abs(w)))
    v, w = v * sc, w * sc
    H = np.diag(a.astype(float) ** 2)
    for m in i:
        H += v[m - 1] * ((S == 2 * m).astype(float) - (D == 2 * m).astype(float))
        H += 0.5 * w[m - 1] * ((D == 2 * m - 1).astype(float) - (S == 2 * m - 1).astype(float))
    l2, U = np.linalg.eigh(H)
    U *= np.sign(np.diag(U))[None, :]
    nx = 4 * A
    x = (np.arange(nx) + 0.5) * np.pi / nx
    psi = (np.sqrt(2 / np.pi) * np.sin(np.outer(x, a))) @ U
    return np.sqrt(l2[:N]), psi[:, :N], np.pi / nx


def torus(N, I, mu, n=16, seed=0, iters=200, tau=0.9):
    lam, psi, w = setup(N, tau=tau, seed=seed)
    a = np.sqrt(2 * np.array(I) / lam)
    # quartic tensor  T_{jklm} = int psi_j psi_k psi_l psi_m
    T = np.einsum('xj,xk,xl,xm->jklm', psi, psi, psi, psi) * w
    k1 = np.fft.fftfreq(n, 1 / n).round().astype(int)
    L = np.meshgrid(*([k1] * N), indexing='ij')
    sh = (n,) * N
    ej = [tuple(1 if q == j else 0 for q in range(N)) for j in range(N)]
    mj = [tuple(-1 if q == j else 0 for q in range(N)) for j in range(N)]
    Yh = np.zeros((N,) + sh, complex)
    for j in range(N):
        Yh[j][ej[j]] = Yh[j][mj[j]] = a[j] / 2
    om = lam.copy()
    for it in range(iters):
        Y = np.fft.ifftn(Yh, axes=range(1, N + 1)).real * n ** N
        F = np.einsum('jklm,k...,l...,m...->j...', T, Y, Y, Y, optimize=True)
        Fh = np.fft.fftn(F, axes=range(1, N + 1)) / n ** N
        om2 = np.array([lam[j] ** 2 + 2 * mu * Fh[j][ej[j]].real / a[j] for j in range(N)])
        omn = np.sqrt(om2)
        lw = sum(omn[q] * L[q] for q in range(N))
        Yn = np.zeros_like(Yh)
        for j in range(N):
            d = lam[j] ** 2 - lw ** 2
            d[ej[j]] = d[mj[j]] = 1
            Yn[j] = -mu * Fh[j] / d
            Yn[j][ej[j]] = Yn[j][mj[j]] = a[j] / 2
        # aliasing guard: kill the highest third
        mask = np.ones(sh, bool)
        for q in range(N):
            mask &= np.abs(L[q]) <= n // 2 - 2
        Yn *= mask
        err = np.abs(Yn - Yh).max() + np.abs(omn - om).max()
        Yh, om = Yn, omn
        if err < 1e-16:
            break
    Y = np.fft.ifftn(Yh, axes=range(1, N + 1)).real * n ** N
    lw = sum(om[q] * L[q] for q in range(N))
    Z = np.fft.ifftn(1j * lw * Yh, axes=range(1, N + 1)).real * n ** N
    act = []
    for j in range(N):
        dY = np.fft.ifftn(1j * L[j] * Yh, axes=range(1, N + 1)).real * n ** N
        J = np.mean(np.sum(Z * dY, axis=0), axis=j)          # (1/2pi) int dtheta_j, function of the other angles
        act.append((J.mean(), np.abs(J - J.mean()).max()))
    q = np.sqrt(lam / 2)[(slice(None),) + (None,) * N] * Y + 1j * (2 * lam)[(slice(None),) + (None,) * N] ** -0.5 * Z
    qh = np.fft.fftn(q, axes=range(1, N + 1)) / n ** N
    return lam, om, a, Yh, act, qh, L, err, ej, mj, T


for N, I, mu, n in [(1, [1.0], 0.05, 64), (2, [1.0, 1e-2], 0.005, 24), (2, [1.0, 1e-2], 0.0005, 24), (3, [1.0, 1e-3, 1e-6], 0.001, 14), (3, [1.0, 1e-3, 1e-6], 0.0001, 14), (3, [0.7, 1e-4, 1e-10], 0.001, 14)]:
    lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(N, I, mu, n)
    print(f"N={N} mu={mu} lam={np.array2string(lam, precision=4)} prescribed amplitudes a_j=(2I_j/lam_j)^1/2, I={I}; residual of the iteration {err:.1e}; om-lam = {np.array2string(om-lam, precision=4)}")
    for j in range(N):
        Ij, dev = act[j]
        m = (L[j] != 0)
        s = np.abs(qh[j])[m].sum() - abs(qh[j][mj[j]])
        full = np.abs(np.fft.ifftn(qh[j]) * n ** N).max()
        print(f"   j={j+1}: action/(lam a^2/2) = {Ij/I[j]:.6f} (variation with the other angles {dev/Ij:.1e});  q_(j,-e_j)/I_j^1/2 = {abs(qh[j][mj[j]])/np.sqrt(Ij):.6f};"
              f"  sum_(l_j!=0, l!=-e_j)|q_jl|/I_j^1/2 = {s/np.sqrt(Ij):.2e};  sup|q_j|/I_j^1/2 = {full/np.sqrt(Ij):.3e}")
    if N == 3:
        j = 2
        c1 = -mu * a[0] ** 3 * T[2, 0, 0, 0] * 0.75 / (lam[2] ** 2 - lam[0] ** 2)
        c3 = -mu * a[0] ** 3 * T[2, 0, 0, 0] * 0.25 / (lam[2] ** 2 - 9 * lam[0] ** 2)
        print(f"   forced response of mode 3 to mode 1: coefficient of cos(th1): {2*Yh[2][(1,0,0)].real:.6e}, formula of 1.3(3): {c1:.6e};  cos(3 th1): {2*Yh[2][(3,0,0)].real:.6e}, formula {c3:.6e}")
