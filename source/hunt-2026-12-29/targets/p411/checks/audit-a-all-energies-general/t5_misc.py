"""Test 5: (a) condition (A1) for the examples: slope of L(e,.) on [0.24,0.27] for all e with dist(e,Sigma)<=r;
(b) Lemma 2.2: smallest singular value of (d,d1,d2) -> -d theta'+d1 theta-d2 on discs high above the spectrum (real parameters);
(c) Lemma 4.4: the function g built from the modes of h(x), q1 != q2."""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh_tridiagonal
from common import *
from t2_zeros import POT_C, dtheta, integ, YM


def slope(pot, e, y1=0.24, y2=0.27):
    L1 = green_avg(pot, e, y1, nx=256, nit=60)[1]
    L2 = green_avg(pot, e, y2, nx=256, nit=60)[1]
    return (L2 - L1) / (y2 - y1) / (2 * np.pi)


for pot in (POT_A, POT_B, POT_C):
    ev = eigvalsh_tridiagonal(pot.v(0.1234567 + OMEGA * np.arange(4181)), np.ones(4180))
    # remove edge states: keep eigenvalues that have a neighbour within 0.02
    gaps = np.diff(ev)
    keep = np.r_[True, gaps < 0.03] | np.r_[gaps < 0.03, True]
    S = ev[keep]
    maxgap = np.diff(S).max()
    worst = 0
    cnt = 0
    r = 2.05
    for re in np.arange(S[0] - r, S[-1] + r + 1e-9, 0.15):
        for im in np.arange(-r, r + 1e-9, 0.15):
            e = re + 1j * im
            if np.abs(S - e).min() <= r:
                s = slope(pot, e)
                cnt += 1
                worst = max(worst, abs(s - 1))
    print("(a)", pot.name, "largest bounded gap %.4f; r=%.2f: max |slope/2pi - 1| on [0.24,0.27] over %d energies = %.2e" % (maxgap, r, cnt, worst), flush=True)

    # (b)
    out = []
    e0 = S[0] - 0.3
    for x0 in np.linspace(S[0] - 0.2, S[-1] + 0.2, 9):
        Y = 0.2
        c = x0 + 1j * Y
        # theta up to a constant at the centre is enough, because d2 is a free real parameter only: we need Im theta, so compute l
        L0 = green_avg(pot, c, 0.0, nx=768, nit=200)[1]
        for s in (1, -1):
            ee = c if s > 0 else np.conj(c)
            ell = green_avg(pot, ee, YM, nx=256, nit=60)[1] - 2 * np.pi * YM
            y = s * (L0 - ell) / (2 * np.pi)
            ths, dths = [], []
            for q in range(8):
                z = c + (Y / 16) * np.exp(2j * np.pi * q / 8)
                th = 1j * y + integ(lambda t: dtheta(pot, t, s), c, z)
                ths.append(th)
                dths.append(dtheta(pot, z, s))
            ths = np.array(ths)
            dths = np.array(dths)
            A = np.zeros((16, 3))
            A[:8, 0], A[8:, 0] = -dths.real, -dths.imag
            A[:8, 1], A[8:, 1] = ths.real, ths.imag
            A[:8, 2], A[8:, 2] = -1, 0
            out.append(np.linalg.svd(A, compute_uv=False)[-1])
    print("(b)", pot.name, "smallest singular value over 9 discs (Y=0.2) and both signs: %.3e" % min(out), flush=True)

    # (c)
    x = 0.31830988618
    R = 900
    n = np.arange(-R, R + 1)
    ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
    cen = n[np.argmax(np.abs(U), axis=0)]
    for M in (20, 40, 60, 80, 120):
        q1, q2 = -(M // 2 + 1) - 7, M // 2 + 1 - 7
        d = 1e-9
        a1 = np.where(np.abs(cen - q1) <= M / 4)[0]
        a2 = np.where(np.abs(cen - q2) <= M / 4)[0]
        ker = np.arange(-M - 1, M + 2)
        chi = (np.abs(ker) <= M).astype(float)
        P1 = U[(q1 + ker) + R][:, a1]
        P2 = U[(q2 + ker) + R][:, a2]
        C = U[q1 + R, a1][:, None] * U[q2 + R, a2][None, :] / (ev[a1][:, None] - ev[a2][None, :] - d)
        g = (chi[:, None] * P1) @ C @ (chi[:, None] * P2).T
        v1 = pot.v(x + (q1 + ker) * OMEGA)
        v2 = pot.v(x + (q2 + ker) * OMEGA)
        Kg = (v1[:, None] - v2[None, :] - d) * g
        Kg[1:] += g[:-1]
        Kg[:-1] += g[1:]
        Kg[:, 1:] -= g[:, :-1]
        Kg[:, :-1] -= g[:, 1:]
        Kg[M + 1, M + 1] -= 1
        print("(c)", pot.name, "M=%d q1=%d q2=%d: ||(K-d)g-delta_0|| = %.2e, ||g|| = %.2e, min |e_a-e_b| = %.2e" % (M, q1, q2, np.linalg.norm(Kg), np.linalg.norm(g), np.abs(ev[a1][:, None] - ev[a2][None, :]).min()), flush=True)
