"""
Solve eta_tau = A eta + i F(eta) backwards from tau1 to 0 with eta(tau1) = G[e^{-i tau1(1+k^2)} h1], n = 0,
h1 flat of order N = 8 at k = 0, and test Theorem A / B:
  * eta(0) - G[h1] = O(eps^2)  (Psi quadratically small),
  * the 6 + 2N functionals of eta(0) are O(eps^2) (tangent space Y_0),
  * u - S -> z*, formula (5.6), in X_{N/2}, rate in lambda.
Integrating-factor RK4 for eta (soliton exact).
"""
import numpy as np, sys, time
from math import comb
from fft_transform import FastDFT
from dw import Q, w

M, dy = 2 ** 15, 0.05
D = FastDFT(M=M, dy=dy, Kmax=8.0)
k, y = D.k, D.y
kk = 2 * np.pi * np.fft.fftfreq(M, dy)
yy = dy * (np.arange(M) - M // 2)
QQ = Q(np.clip(yy, -300, 300))
ww = 3 * w(np.clip(yy, -300, 300)) / 3
co = [(i, j, comb(3, i) * comb(2, j)) for i in range(4) for j in range(3) if 2 <= i + j <= 5]
Qp = [QQ ** n for n in range(6)]


def to_full(ep, em):
    f = np.zeros(M, complex)
    f[M // 2:] = ep
    f[1: M // 2] = em[1:][::-1]
    f[0] = 0
    return f


def to_half(f):
    ep = f[M // 2:].copy()
    em = np.zeros(M // 2, complex)
    em[0] = f[M // 2]
    em[1:] = f[1: M // 2][::-1]
    return ep, em


def nonlin(eta):
    e, c = eta, np.conj(eta)
    a2 = Qp[3] * (3 * e * e + 6 * e * c + c * c)
    a3 = Qp[2] * (e * e * e + 6 * e * e * c + 3 * e * c * c)
    a4 = Qp[1] * (2 * e * e * e * c + 3 * e * e * c * c)
    a5 = e * e * e * c * c
    return 1j * (9 * ww * e + 6 * ww * c) + 1j * (a2 + a3 + a4 + a5)


def evolve(eta, t0, t1, dt, callback=None, every=0):
    n = int(round(abs(t1 - t0) / dt))
    h = (t1 - t0) / n
    E = np.exp(-1j * (kk ** 2 + 1) * h / 2)
    E2 = E * E
    v = np.fft.fft(eta)
    N_ = lambda vh: np.fft.fft(nonlin(np.fft.ifft(vh)))
    for s in range(n):
        a = h * N_(v)
        b = h * N_(E * (v + a / 2))
        c = h * N_(E * v + b / 2)
        d = h * N_(E2 * v + E * c)
        v = E2 * v + (E2 * a + 2 * E * (b + c) + d) / 6
        if callback and (s + 1) % every == 0:
            callback(t0 + (s + 1) * h, np.fft.ifft(v))
    return np.fft.ifft(v)


# root space basis on the half-line grid
dQ = -np.tanh(2 * y) * Q(np.minimum(y, 300))
q0 = Q(np.minimum(y, 300))
LQ = 0.5 * q0 + y * dQ
d = np.load("n0.npz")
rho = np.interp(y, d["y"], d["rho"], right=0)
basis = {"iQ": (1j * q0, 1j * q0), "Q'": (dQ + 0j, -dQ + 0j), "LQ": (LQ + 0j, LQ + 0j),
         "iyQ": (1j * y * q0, -1j * y * q0), "iy2Q": (1j * y ** 2 * q0, 1j * y ** 2 * q0), "rho": (rho + 0j, rho + 0j)}


def om(a, b):
    return np.imag(np.sum(D.wy * a[0] * np.conj(b[0])) + np.sum(D.wy * a[1] * np.conj(b[1])))


def odd_taylor(h):
    """coefficients of k, k^3, k^5, k^7 of an odd function from a fit on |k| <= 0.5"""
    idx = (k > 0) & (k <= 0.8)
    x = k[idx]
    A = np.vstack([x ** (2 * j + 1) for j in range(8)]).T
    sc = np.abs(A).max(0)
    c = np.linalg.lstsq(A / sc, h[idx], rcond=None)[0] / sc
    return c[:4]


if __name__ == "__main__":
    tau1 = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    dt = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0025
    shape = {"+": (k ** 9) * np.exp(-1.2 * k ** 2) * (1 + 0.5j), "-": (k ** 9) * np.exp(-1.0 * k ** 2) * (0.6 - 0.8j)}
    nrm = max(np.abs(shape[s]).max() for s in "+-")
    shape = {s: shape[s] / nrm for s in "+-"}
    res = {}
    for eps in (0.4, 0.2, 0.1):
        h1 = {s: eps * shape[s] for s in "+-"}
        ph = np.exp(-1j * tau1 * (1 + k ** 2))
        eta1 = to_full(*D.G({s: ph * h1[s] for s in "+-"}))
        t = time.time()
        eta0 = evolve(eta1, tau1, 0.0, dt)
        lin = to_full(*D.G(h1))
        # linear check: evolution under A alone equals G[e^{..}h]  (done through eps scaling)
        diff = eta0 - lin
        h0 = D.F(*to_half(eta0))
        P = [om(to_half(eta0), b) for b in basis.values()]
        ty = {s: odd_taylor(h0[s]) for s in "+-"}
        print("eps=%.2f time %.0fs  ||eta0||=%.4e ||eta0-G h1||/eps^2 = %.5f" %
              (eps, time.time() - t, np.sqrt(np.sum(abs(eta0) ** 2) * dy), np.sqrt(np.sum(abs(diff) ** 2) * dy) / eps ** 2))
        print("    omega(eta0,n)/eps^2:", " ".join("%9.5f" % (p / eps ** 2) for p in P))
        for s in "+-":
            print("    Taylor coeffs k,k^3,k^5,k^7 of F_%s[eta0] / eps^2:" % s, " ".join("%.4f%+.4fi" % (c.real / eps ** 2, c.imag / eps ** 2) for c in ty[s]))
        sys.stdout.flush()
        np.save("eta0_%.2f.npy" % eps, eta0)
