"""Mode model of 25.6, second series:
(1) number of small eigenvalues of P_c T_zeta(0) P_c when k, b0 grow;
(2) sigma_min(T_zeta(s1)) with and without the far diagonal modes in F;
(3) normality of Y = 1_C P T_i(s1)^{-1} P 1_C and the form 1/(x+i) of its nonzero eigenvalues;
(4) second derivation B: choice of a real zeta from the numbers x_j, and the bound for T_zeta^{-1};
(5) step (6b): size of the residual of the far flat modes (rho^2 against rho)."""
import numpy as np
from num_modes import Model

np.set_printoptions(linewidth=170, precision=3)
lam = 10.0
for phi, f, name in ((0.5, {0: 3.0}, "phi=1/2 u=3"), (0.5, {0: 0.5}, "phi=1/2 u=.5"), (0.5001, {0: 14., 1: -2., -1: 5.}, "phi=.5001 u=14,-2,5")):
    for p in (0, 1):
        for k, b0 in ((16, 9), (22, 12), (28, 15)):
            M = Model(lam, phi, f, p, k=k, b0=b0, Lc=3, K0=4.0, s0=1e-9)
            ff, fc, dc, df, ot = M.cls()
            c = np.r_[fc, dc, df, ot].astype(int)
            out = []
            for z in (0.0, 0.9):
                w = np.abs(np.linalg.eigvalsh(M.T(0.0, z, 0.0)[np.ix_(c, c)]))
                out.append(((w <= 1e-2).sum(), (w <= 1e-3).sum()))
            print(f"{name} p={p} k={k} b0={b0}: dim F={len(M.I)}, far flat {len(ff)}, #|ev(P_cT(0)P_c)|<=1e-2 / 1e-3: zeta=0: {out[0]}, zeta=.9: {out[1]}")
        k, b0 = 16, 9
        s1 = 1e-3
        M = Model(lam, phi, f, p, k=k, b0=b0, Lc=3, K0=4.0, s0=1e-9)
        ff, fc, dc, df, ot = M.cls()
        Mf = Model(lam, phi, f, p, k=k, b0=b0, Lc=3, K0=4.0, s0=1e-9, drop_far_diag=False)
        r = []
        for mod in (M, Mf):
            r.append([np.linalg.svd(mod.T(s1, z, 0.0), compute_uv=False)[-1] for z in (1j, 0.0, 0.9)])
        print(f"   s1={s1}: sigma_min(T) far diagonal modes dropped: {np.array(r[0])}   kept: {np.array(r[1])}")
        Ti = np.linalg.inv(M.T(s1, 1j, 0.0))
        idx = np.nonzero(M.C > 0)[0]
        Q = M.Q[idx]
        Y = Q @ Ti @ Q.T
        nrm = np.linalg.norm(Y @ Y.conj().T - Y.conj().T @ Y) / np.linalg.norm(Y) ** 2
        y = np.linalg.eigvals(Y)
        nz = y[np.abs(y) > 1e-6]
        x = 1 / nz
        grid = np.linspace(-2, 2, 4001)
        xr = x.real
        gap = np.array([np.abs(z + xr).min() for z in grid])
        z = grid[np.argmax(gap)]
        lhs = np.linalg.norm(np.linalg.inv(np.eye(len(idx)) + (z - 1j) * Y), 2)
        print(f"   normality defect of Y {nrm:.1e}; #C={len(idx)}, nonzero eigenvalues {len(nz)}, max|Im(1/y)-1|={np.abs(x.imag-1).max():.1e}; best real zeta {z:.3f} (min|zeta+x_j|={gap.max():.3f} >= 1/#C={1/len(idx):.3f}); |(1+(zeta-i)Y)^-1|={lhs:.2f} <= {1+np.sqrt(5)*len(idx):.1f}; |T_i^-1|={np.linalg.norm(Ti,2):.2e}, |T_zeta^-1|={1/np.linalg.svd(M.T(s1,z,0.0),compute_uv=False)[-1]:.2e}")
        # (6b): take the smallest singular vector v of T_i(s1) and compare the class sizes
        for s1 in (1e-2, 1e-3, 1e-4):
            U_, S_, Vh = np.linalg.svd(M.T(s1, 1j, 0.0))
            v = Vh[-1].conj()
            nn = [np.linalg.norm(v[g]) if len(g) else 0.0 for g in (ff, fc, dc, df, ot)]
            print(f"   s1={s1:.0e}: sigma_min={S_[-1]:.2e}; norms of the smallest vector on (far flat, core flat, core diag, far diag, others) = {np.array(nn)}")
