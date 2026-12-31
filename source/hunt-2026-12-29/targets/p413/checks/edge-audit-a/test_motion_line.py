"""Limit operator on the line, L = nabla* |p|^{-1} nabla (time in units of lam): time average of the mass in |n-n0|<R*tau."""
import numpy as np, scipy.linalg as sl
from math import pi, sqrt, sin
gold = (sqrt(5) - 1) / 2
b = 3.0
N = 6001; n0 = N // 2
for th in (0.37, 0.81):
    x = th + np.arange(-1, N) * gold
    w = np.cos(2 * pi * (x + gold)) - np.cos(2 * pi * x)
    pinv = 2 * b / (b * b - w * w)          # 1/|p(x_n)|, bond n -> n+1
    d = pinv[:-1] + pinv[1:]                # site n: bonds n-1 and n
    e = -pinv[1:-1]
    ev, U = sl.eigh_tridiagonal(d[:N], e[:N - 1])
    c = U[n0]
    print("theta=%.2f  spectrum in [%.4f, %.4f], |mu(s_max)|=%.4f" % (th, ev[0], ev[-1], ev[-1] * sin(pi * gold) ** 2 / (2 * b)))
    for tau in (100, 400, 1600, 6400):
        ts = (np.arange(160) + .5) / 160 * tau
        row = []
        acc = np.zeros(N)
        for t in ts:
            psi = U @ (np.exp(-1j * ev * t) * c); acc += np.abs(psi) ** 2
        acc /= len(ts)
        for R in (0.01, 0.03, 0.1):
            row.append("R=%.2f: %.3f" % (R, acc[np.abs(np.arange(N) - n0) < R * tau].sum()))
        edge = acc[:50].sum() + acc[-50:].sum()
        print("   tau=%5d" % tau, "  ".join(row), "  (mass at the ends of the box %.1e)" % edge)
