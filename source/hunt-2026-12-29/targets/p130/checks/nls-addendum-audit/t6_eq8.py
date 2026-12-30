"""(8) of the addendum: |int (psi_j(V)^2-psi_j^2) w_m| <= 6 a^2 d_j^{-2} |w_m|_inf for V=A+S, A antisymmetric, G>=4a.
w_m = -2 sum_i x_i cos 2ix with B(S) x = e_m, so the left side is ((B(V)-B(S)) B(S)^{-1})_{jm}."""
import numpy as np
import common as cm
A_ = 800; N = 380; M = 80
xs = np.linspace(0, np.pi, 1501)
C2 = np.cos(2 * np.outer(xs, np.arange(1, N + 1)))
for nm, Af in [('a sign(pi/2-x)', lambda x, a: a * np.sign(np.pi / 2 - x)), ('a cos x', lambda x, a: a * np.cos(x)),
               ('a sin 2x', lambda x, a: a * np.sin(2 * x)), ('a sin 22x', lambda x, a: a * np.sin(22 * x))]:
    for a, G in [(1, 4), (2, 8), (4, 16), (6, 24)]:
        S = lambda x: G * G * (x - np.pi / 2) ** 2
        V = lambda x: S(x) + Af(x, a)
        lS, US = cm.eig(cm.cos_integrals_numeric(S, 2 * A_, breaks=(np.pi / 2,)), A_)
        lV, UV = cm.eig(cm.cos_integrals_numeric(V, 2 * A_, breaks=(np.pi / 2,)), A_)
        BS, _ = cm.split(cm.Bmat(US, N, 2 * N + 1), N)
        BV, _ = cm.split(cm.Bmat(UV, N, 2 * N + 1), N)
        X = np.linalg.inv(BS)
        W = -2 * C2 @ X[:, :M]
        winf = np.abs(W).max(0)
        gaps = np.diff(lS[:N + 1]); d = np.minimum(gaps[1:], gaps[:-1]); d = np.concatenate([[gaps[0]], d])[:N]
        Q = np.abs((BV - BS) @ X)[:M, :M]
        ratio = Q / (6 * a * a / d[:M, None] ** 2 * winf[None, :])
        print('%-16s a=%g G=%g:  max ratio lhs/rhs of (8) = %.4f ;  sup|w_m| (m<=%d) = %.3f ; shift |lam_j-nu_j| max %.3g' %
              (nm, a, G, ratio.max(), M, winf.max(), np.abs(lV - lS)[:M].max()))
