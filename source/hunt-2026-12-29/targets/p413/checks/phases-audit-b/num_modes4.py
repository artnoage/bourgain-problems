"""Row C6: which vector makes T_zeta(1e-3) small for zeta = .9, p = 1?  Weight of the smallest singular vector on the corners C, and scan in zeta."""
import numpy as np
from num_modes import Model
np.set_printoptions(linewidth=160, precision=3)
for f, name in (({0: 3.0}, "u=3"), ({0: 0.5}, "u=.5")):
    M = Model(10.0, 0.5, f, 1, k=16, b0=9, Lc=3, K0=4.0, s0=1e-9)
    for z in (0.0, 0.9, -0.9, 1j):
        T = M.T(1e-3, z, 0.0)
        U, S, Vh = np.linalg.svd(T)
        v = Vh[-1].conj()
        x = M.Q @ v
        print(f"{name} p=1 zeta={z}: sigma_min = {S[-1]:.3e}, next {S[-2]:.3e}; ||1_C v||^2 = {np.sum(np.abs(x[M.C > 0]) ** 2):.3f}, second vector {np.sum(np.abs((M.Q @ Vh[-2].conj())[M.C > 0]) ** 2):.3f}")
    zs = np.linspace(-2, 2, 161)
    sm = np.array([np.linalg.svd(M.T(1e-3, z, 0.0), compute_uv=False)[-1] for z in zs])
    ref = np.median(sm)
    print(f"   scan of 161 values zeta in [-2,2]: median sigma_min {ref:.3e}, min {sm.min():.3e} at zeta = {zs[sm.argmin()]:.3f}; fraction of zeta with sigma_min < median/2: {np.mean(sm < ref / 2):.3f}")
