"""Size of the error in (25.22) as a function of s_0 (row C4 of the report)."""
import numpy as np
from num_modes import Model, OM
for phi in (0.5, 0.501):
    for p in (0, 1):
        for s0 in (1e-5, 1e-6, 1e-7, 1e-8, 1e-9):
            M = Model(10.0, phi, {0: 3.0}, p, k=16, b0=9, Lc=3, K0=4.0, s0=s0)
            ff = M.cls()[0]
            s = 1e-3
            Dff = M.H0(s)[np.ix_(ff, ff)]
            g = np.array([M.psi[:, M.ia[i]] @ (-2 * np.pi * np.sin(2 * np.pi * (M.ts + M.n * OM)) * M.psi[:, M.ia[i]]) for i in ff])
            u = np.sin(np.pi * s) / np.pi
            r = np.abs(Dff - np.diag(u * g)).max()
            print(f"phi={phi} p={p} s0={s0:.0e}: max|D_ff - u g| = {r:.3e}, ratio to s0 = {r / s0:.3g}")
