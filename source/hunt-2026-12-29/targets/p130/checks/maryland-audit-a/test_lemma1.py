"""Lemma 1: eigenvalues lambda_j = Lambda_eps(theta + alpha.j), eigenfunctions, uniform constant C_1 (both signs of eps, d = 1, 2)."""
import numpy as np
from maryland import *

rng = np.random.default_rng(1)

def box(d, L):
    r = np.arange(-L, L + 1)
    if d == 1:
        return r[:, None]
    X, Y = np.meshgrid(r, r, indexing="ij")
    return np.stack([X.ravel(), Y.ravel()], axis=1)

def H(d, L, eps, th, al):
    X = box(d, L)
    n = len(X)
    V = np.tan(np.pi * (th + X @ al))
    D = np.abs(X[:, None, :] - X[None, :, :]).sum(-1)
    M = eps * (D == 1).astype(float)
    M[np.arange(n), np.arange(n)] = V
    return X, M

def explicit_eigenfunction(d, eps, th, al, j, X, E, K=256, nmax=60):
    """varphi_j from the formula of Lemma 1; Fourier series for psi_E on a K^d grid."""
    if d == 1:
        k = np.arange(K) / K
        t = 2 * np.cos(2 * np.pi * k)
        chi = arccot(eps * t - E) - arccot(-E)
        ch = np.fft.fft(chi) / K                       # hat chi(n)
        n = np.fft.fftfreq(K, 1 / K)
        ps = np.zeros(K, complex)
        nz = (n != 0) & (np.abs(n) <= nmax)
        ps[nz] = -2 * ch[nz] / (1 - np.exp(-2j * np.pi * n[nz] * al[0]))
        psi = np.fft.ifft(ps) * K
        G = np.exp(1j * psi) / (1 - eps * t / (E + 1j))
        rho = 1 / np.sqrt(np.mean(np.abs(G) ** 2))
        Gh = np.fft.fft(G) / K                         # hat G(m); int G e^{2 pi i k (x-j)} = hat G(-(x-j))
        idx = (-(X[:, 0] - j[0])).astype(int) % K
        return rho * Gh[idx], np.max(np.abs(psi.imag))
    k = np.arange(K) / K
    c = 2 * np.cos(2 * np.pi * k)
    t = c[:, None] + c[None, :]
    chi = arccot(eps * t - E) - arccot(-E)
    ch = np.fft.fft2(chi) / K ** 2
    n = np.fft.fftfreq(K, 1 / K)
    N1, N2 = np.meshgrid(n, n, indexing="ij")
    ps = np.zeros((K, K), complex)
    nz = (np.abs(N1) + np.abs(N2) > 0) & (np.abs(N1) + np.abs(N2) <= nmax)
    ps[nz] = -2 * ch[nz] / (1 - np.exp(-2j * np.pi * (N1[nz] * al[0] + N2[nz] * al[1])))
    psi = np.fft.ifft2(ps) * K ** 2
    G = np.exp(1j * psi) / (1 - eps * t / (E + 1j))
    rho = 1 / np.sqrt(np.mean(np.abs(G) ** 2))
    Gh = np.fft.fft2(G) / K ** 2
    i1 = (-(X[:, 0] - j[0])).astype(int) % K
    i2 = (-(X[:, 1] - j[1])).astype(int) % K
    return rho * Gh[i1, i2], np.max(np.abs(psi.imag))

golden = (np.sqrt(5) - 1) / 2
cases = [(1, np.array([golden]), 120), (1, np.array([np.sqrt(2) - 1]), 120), (1, np.array([np.e - 2]), 120),
         (2, np.array([np.sqrt(2) - 1, np.sqrt(3) - 1]), 17), (2, np.array([golden, np.sqrt(2) - 1]), 17)]
for d, al, L in cases:
    for eps in ([0.05, -0.05, 0.125, -0.125] if d == 1 else [0.03, -0.03, 0.0625, -0.0625]):
        lam = Lam(d, eps, K=128 if d == 1 else 48)
        werr = 0; C1 = 0; res = 0; C1num = 0; imax = 0; ov = 1; ortho = 0
        for rep in range(4 if d == 1 else 2):
            th = rng.random()
            X, M = H(d, L, eps, th, al)
            w, U = np.linalg.eigh(M)
            inner = np.where(np.abs(X).max(1) <= L // 2)[0]
            lj = lam(th + X @ al)
            # every predicted eigenvalue with centre in the inner box is an eigenvalue of the truncated matrix (relative error)
            for i in inner[:: (1 if d == 1 else 7)]:
                m = np.argmin(np.abs(w - lj[i]))
                werr = max(werr, abs(w[m] - lj[i]) / (1 + abs(lj[i])))
                # eigenvector localised at site i?
                C1num = max(C1num, np.max(np.abs(np.abs(U[:, m]) - (np.arange(len(X)) == i)) *
                                          np.exp(np.abs(X - X[i]).sum(1) / 2)[...] * (np.abs(X - X[i]).sum(1) < 25)) / abs(eps))
            pick = rng.choice(inner, 12, replace=False)
            vecs = []
            for i in pick:
                E = lj[i]
                v, im = explicit_eigenfunction(d, eps, th, al, X[i], X, E, K=256 if d == 1 else 96, nmax=60 if d == 1 else 30)
                imax = max(imax, im)
                r = (M @ v - E * v)
                bd = np.abs(X).max(1) < L
                res = max(res, np.max(np.abs(r[bd])) / (1 + abs(E)))
                dd = np.abs(X - X[i]).sum(1)
                C1 = max(C1, np.max(np.abs(v - (np.arange(len(X)) == i)) * np.exp(dd / 2) * (dd < 25)) / abs(eps))
                vecs.append(v)
            Vv = np.array(vecs)
            Gm = Vv.conj() @ Vv.T
            ortho = max(ortho, np.max(np.abs(Gm - np.eye(len(pick)))))
        print(f"d={d} alpha={np.round(al,4)} eps={eps:+.4f}: rel.err. eigenvalues {werr:.1e}; residual of explicit eigenfunctions {res:.1e}; "
              f"orthonormality {ortho:.1e}; C_1 explicit {C1:.2f}, C_1 from |U| {C1num:.2f}; max|Im psi| {imax:.1e}")
