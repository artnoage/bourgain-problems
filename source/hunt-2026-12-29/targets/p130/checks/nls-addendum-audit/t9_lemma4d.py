"""Lemma 4(d): sup_m sum_j |int (psi_j(V)^2-psi_j^2) w_m| for V=A+G^2 y^2 ; must be <1 for large G (then c=0)."""
import numpy as np, common as cm
A_ = 800; N = 380; M = 90
for nm, Af in [('3.7 cos x', lambda x: 3.7 * np.cos(x)), ('30 sign(pi/2-x)', lambda x: 30 * np.sign(np.pi / 2 - x)), ('10 sin 2x+20cos 5x', lambda x: 10 * np.sin(2 * x) + 20 * np.cos(5 * x))]:
    for G in (1, 4, 15, 40, 80, 120):
        S = lambda x: G * G * (x - np.pi / 2) ** 2
        V = lambda x: S(x) + Af(x)
        lS, US = cm.eig(cm.cos_integrals_numeric(S, 2 * A_, breaks=(np.pi / 2,)), A_)
        lV, UV = cm.eig(cm.cos_integrals_numeric(V, 2 * A_, breaks=(np.pi / 2,)), A_)
        BS, _ = cm.split(cm.Bmat(US, N, 2 * N + 1), N)
        BV, _ = cm.split(cm.Bmat(UV, N, 2 * N + 1), N)
        X = np.linalg.inv(BS)
        Q = np.abs((BV - BS) @ X)[:M, :M]
        print('%-20s G=%-4g sup_m sum_j |.| = %.4f' % (nm, G, Q.sum(0).max()))
