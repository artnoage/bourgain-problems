"""Test of Lemma 2.5: (2.13)-(2.15), against a direct time evolution in a Bessel basis (independent discretisation).
Sectors m = 0, 1, 2; the pair (g_{+m}, g_{-m}) of complex radial profiles is general."""
import sys
import numpy as np
from scipy.special import jv, hankel1, hankel2, jn_zeros, kv
from scipy.linalg import expm
from numpy.polynomial import legendre as LG
from lin import Lin

L = Lin(Rmax=20.0, p=16, hmax=1.0)
g_, r, w, n = L.g, L.r, L.w, L.n


def gl_panels(breaks, p):
    x, wt = LG.leggauss(p)
    a = np.asarray(breaks[:-1]); b = np.asarray(breaks[1:])
    h = (b - a) / 2
    return (a[:, None] + h[:, None] * (x + 1)).ravel(), (h[:, None] * wt).ravel()


# k-quadrature
kb = [0.0] + list(2.0 ** np.arange(-12, -2.0, 1.0)) + list(np.arange(0.25, 5.51, 0.25))
kq, kw = gl_panels(kb, 18)

# extended radial grid for the evaluation outside the support of V
Rext = 80.0
rb = list(L.g.breaks) + list(np.arange(21.0, Rext + 0.5, 1.0))
rx, wx = gl_panels(rb, 16)
assert np.allclose(rx[:n], r)


def profiles(m):
    """hat g_{+m}, hat g_{-m} as functions of k (flat at 0, smooth functions of xi in the sector)"""
    gp = lambda k: (1.0 + 0.5j) * k ** (m + 4) * np.exp(-k ** 2) + 0.7j * k ** (m + 6) * np.exp(-1.2 * k ** 2)
    if m == 0:
        return gp, gp
    gm = lambda k: (0.3 - 0.8j) * k ** (m + 4) * np.exp(-0.9 * k ** 2)
    return gp, gm


def psi(k, m, sign, tilde=False):
    """M_pm(k)(J_m(k r) e_1) on the grid"""
    J = jv(m, k * r)
    rhs = np.concatenate([J, np.zeros(n)]).astype(complex)
    D = L.Dt(k, m) if tilde else L.D(k, m, sign)
    return np.linalg.solve(D, rhs)


def extend(k, m, sign, Psi):
    """values of Psi on the extended grid"""
    F = L.V(Psi)
    F1, F2 = F[:n], F[n:]
    H = hankel1 if sign > 0 else hankel2
    a1 = np.sum(w * r * jv(m, k * r) * F1)
    mu = np.sqrt(2 + k * k)
    from scipy.special import iv
    a2 = np.sum(w * r * iv(m, mu * r) * F2)
    ro = rx[n:]
    p1 = jv(m, k * ro) - sign * 0.5j * np.pi * H(m, k * ro) * a1
    p2 = kv(m, mu * ro) * a2
    return np.concatenate([Psi[:n], p1]), np.concatenate([Psi[n:], p2])


def run(m, T=30.0):
    gp, gm = profiles(m)
    # ---- (2.13) at tau = 0
    A = np.zeros((2, len(rx)), complex)     # int Upsilon^{(+m)} k dk
    B = np.zeros((2, len(rx)), complex)     # int Upsilon^{(-m)} k dk
    Aw = np.zeros((2, len(rx)), complex)    # the same with M_+ instead of M_-
    Bw = np.zeros((2, len(rx)), complex)
    psip = []
    for k, wk in zip(kq, kw):
        Pm = extend(k, m, -1, psi(k, m, -1))
        Pp = extend(k, m, +1, psi(k, m, +1))
        psip.append(Pp)
        c = 1j ** m / (2 * np.pi) * wk * k
        for i in range(2):
            A[i] += c * gp(k) * Pm[i]
            B[i] += c * gm(k) * Pm[i]
            Aw[i] += c * gp(k) * Pp[i]
            Bw[i] += c * gm(k) * Pp[i]
    # pair (f_{+m}, conj f_{-m}) = A + sigma_1 conj(B)
    f_p = A[0] + np.conj(B[1])
    f_mbar = A[1] + np.conj(B[0])
    fw_p = Aw[0] + np.conj(Bw[1])
    fw_mbar = Aw[1] + np.conj(Bw[0])
    # ---- (2.15) applied to f = W g : must give hat g back
    err = 0
    errw = 0
    nrm = 0
    for (k, wk, Pp) in zip(kq, kw, psip):
        val = (-1j) ** m * 2 * np.pi * np.sum(wx * rx * (f_p * Pp[0] - f_mbar * Pp[1]))
        valm = (-1j) ** m * 2 * np.pi * np.sum(wx * rx * (np.conj(f_mbar) * Pp[0] - np.conj(f_p) * Pp[1]))
        err = max(err, abs(val - gp(k)), abs(valm - gm(k)))
        nrm = max(nrm, abs(gp(k)))
    print('sector m=%d: max |hat(Omega W g) - hat g| = %.3e  (max|hat g| = %.3f)' % (m, err, nrm))

    # ---- direct time evolution in the Bessel basis on [0, R]
    R = 260.0
    M = 1250
    jz = jn_zeros(m, M)
    kn = jz / R
    norm = np.sqrt(2.0) / (R * np.abs(jv(m + 1, jz)))            # normalised w.r.t. r dr
    phi = norm[None, :] * jv(m, np.outer(r, kn))                  # n x M
    Qw = (L.Q ** 2 * w * r)[:, None]
    W = phi.T @ (Qw * phi)
    K = np.diag(kn ** 2 + 1)
    H = np.block([[K - 2 * W, -W], [W, -K + 2 * W]])
    # coefficients of g_{+m}: g_m(r) = (1/2pi) i^m int hat g_m(k) J_m(k r) k dk ; coefficient = int g_m phi_n r dr
    # for a function with negligible tail beyond R: int g_m J_m(k_n r) r dr = hat g_m(k_n) / (2 pi (-i)^m)
    cp = norm * gp(kn) / (2 * np.pi * (-1j) ** m)
    cm = norm * gm(kn) / (2 * np.pi * (-1j) ** m)
    # generalised kernel in the sector
    ys = L.r
    Q = L.Q
    ip = lambda u, v: np.sum(w * r * u * v)
    from rad import yuk_kernel
    pj = lambda F: phi.T @ (w * r * F)
    basis = []
    if m == 0:
        Q1 = Q + L.rQp
        Kk = yuk_kernel(L.g, 1.0, 0)
        rho = np.linalg.solve(np.eye(n) - Kk * (3 * Q ** 2)[None, :], Kk @ (r ** 2 * Q))
        for a in [1j * Q, Q1 + 0j, 1j * r ** 2 * Q, rho + 0j]:
            basis.append(np.concatenate([pj(a), pj(np.conj(a))]))
    if m == 1:
        # d_j Q ~ Q'(r) cos, i y_j Q ~ i r Q cos ; pair (f_+, conj f_-) = (a, conj a) or (i a, -conj(i a)...) complex span:
        for a in [L.Qp + 0j, 1j * r * Q]:
            basis.append(np.concatenate([pj(a), pj(np.conj(a))]))
    S3 = np.concatenate([np.ones(M), -np.ones(M)])
    Mdim = 2 * M
    if basis:
        N0 = np.array(basis).T
        G = np.linalg.inv((S3[:, None] * np.conj(N0)).conj().T @ np.conj(np.conj(N0)))   # <n_i, n_j> with sigma_3 (bilinear conj)
        # projection F -> F - N0 G <F, sigma_3 conj(n)>
        Lf = (S3[:, None] * np.conj(N0))
        Gm = Lf.T @ N0
        Pc = lambda F: F - N0 @ np.linalg.solve(Gm, Lf.T @ F)
    else:
        Pc = lambda F: F
    for TT in (T / 2, T):
        F = np.concatenate([cp * np.exp(-1j * TT * kn ** 2 - 1j * TT), np.conj(cm * np.exp(-1j * TT * kn ** 2 - 1j * TT))])
        E = expm(1j * TT * H)
        F = Pc(E @ Pc(F))
        fd_p = phi @ F[:M]
        fd_mb = phi @ F[M:]
        e1 = np.sqrt(np.sum(w * r * (np.abs(fd_p - f_p[:n]) ** 2 + np.abs(fd_mb - f_mbar[:n]) ** 2)))
        e2 = np.sqrt(np.sum(w * r * (np.abs(fd_p - fw_p[:n]) ** 2 + np.abs(fd_mb - fw_mbar[:n]) ** 2)))
        g_p = phi @ cp
        g_mb = phi @ np.conj(cm)
        e3 = np.sqrt(np.sum(w * r * (np.abs(g_p - f_p[:n]) ** 2 + np.abs(g_mb - f_mbar[:n]) ** 2)))
        nn = np.sqrt(np.sum(w * r * (np.abs(f_p[:n]) ** 2 + np.abs(f_mbar[:n]) ** 2)))
        print('   T=%5.1f: |U(-T)P_c U_0(T) g - (2.13)| on r<20: %.3e ; with M_+ in place of M_-: %.3e ; |W g - g|: %.3e ; |W g|: %.3e'
              % (TT, e1, e2, e3, nn))
    np.savez('stationary_m%d.npz' % m, rx=rx, wx=wx, f_p=f_p, f_mbar=f_mbar)


for m in [int(a) for a in sys.argv[1:]] or [0, 1, 2]:
    run(m)
