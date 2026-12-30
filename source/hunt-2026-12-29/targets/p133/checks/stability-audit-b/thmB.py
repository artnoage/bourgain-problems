"""Test of Theorem B part 1 and formula (5.6): u(t)-S(t) -> z* in X_{N/2}, N = 8."""
import numpy as np, time
from pde import *

tau1, dt, eps = 40.0, 0.005, 0.2
shape = {"+": (k ** 9) * np.exp(-1.2 * k ** 2) * (1 + 0.5j), "-": (k ** 9) * np.exp(-1.0 * k ** 2) * (0.6 - 0.8j)}
nrm = max(np.abs(shape[s]).max() for s in "+-")
h1 = {s: eps * shape[s] / nrm for s in "+-"}
eta1 = to_full(*D.G({s: np.exp(-1j * tau1 * (1 + k ** 2)) * h1[s] for s in "+-"}))

from scipy.interpolate import make_interp_spline
Hp = np.exp(1j * D.delta["+"]) * h1["+"] + np.exp(1j * D.delta["-"]) * h1["-"]
Hm = np.exp(1j * D.delta["+"]) * h1["+"] - np.exp(1j * D.delta["-"]) * h1["-"]
vh = np.concatenate([-1j * Hm[1:][::-1], -1j * Hp])          # (4.11) on k in [-Kmax,Kmax]
kf = np.concatenate([-k[1:][::-1], k])
spl = make_interp_spline(kf, vh, k=7)


def vhat(x):
    return np.where(np.abs(x) < 7.9, spl(np.clip(x, -7.9, 7.9)), 0)


def XM(f, dx, x, M_):
    F = np.fft.fft(f)
    kx = 2 * np.pi * np.fft.fftfreq(len(f), dx)
    tot = 0
    for b in range(M_ + 1):
        df = np.fft.ifft((1j * kx) ** b * F)
        for a in range(M_ + 1 - b):
            tot += np.sqrt(np.sum(np.abs(x ** a * df) ** 2) * dx)
    return tot


def report(tau, eta):
    lam = 1 / (1 + tau)
    x = lam * yy
    dx = lam * dy
    D_ = np.exp(1j) * lam ** -0.5 * np.exp(-1j * x ** 2 / (4 * lam)) * np.exp(1j * tau) * eta
    z = (4 * np.pi) ** -0.5 * np.exp(1j - 1j * np.pi / 4) * np.exp(1j * x ** 2 / 4) * vhat(x / 2)
    # rate of gradient: | |t| ||u_x|| - ||Q'|| |
    ux_S = lam ** -1.5 * (-np.tanh(2 * yy) * QQ - 0.5j * lam * yy * QQ) * np.exp(-1j * x ** 2 / (4 * lam)) * np.exp(1j / lam)
    kx = 2 * np.pi * np.fft.fftfreq(M, dx)
    dD = np.fft.ifft(1j * kx * np.fft.fft(D_))
    g = lam * np.sqrt(np.sum(np.abs(ux_S + dD) ** 2) * dx)
    dQn = np.sqrt(np.sum((np.tanh(2 * yy) * QQ) ** 2) * dy)
    # mass splitting
    S = np.exp(1j / lam) * lam ** -0.5 * QQ * np.exp(-1j * x ** 2 / (4 * lam))
    print("tau=%6.2f lam=%.4f  ||u-S||_X4=%.4f ||z*||_X4=%.4f  ||u-S-z*||_X4=%.4e  /lam=%.3f   L2: %.3e  L2/lam=%.4f  (|t| ||u_x|| - ||Q'||)/lam = %.3e" %
          (tau, lam, XM(D_, dx, x, 4), XM(z, dx, x, 4), XM(D_ - z, dx, x, 4), XM(D_ - z, dx, x, 4) / lam,
           np.sqrt(np.sum(abs(D_ - z) ** 2) * dx), np.sqrt(np.sum(abs(D_ - z) ** 2) * dx) / lam, (g - dQn) / lam), flush=True)


report(tau1, eta1)
cur, t = eta1, tau1
for tt in (31.0, 23.0, 15.0, 11.0, 7.0, 5.0, 3.0, 2.0, 1.0, 0.0):
    cur = evolve(cur, t, tt, dt)
    t = tt
    report(t, cur)
