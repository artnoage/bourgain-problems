"""Checks of the reduction for a moderate coupling: (27.30), (28.5), (27.31), Lemma 28.6 conjugation."""
import numpy as np
from cocycle import *

for lam in (50.0, 200.0, 800.0):
    for (u, w) in ((3.0, (np.sqrt(5) - 1) / 2), (2.5, 0.47 + 1e-3 * np.sqrt(2))):
        md = Model(lam, u, w)
        r = 2 * u / np.sin(np.pi * w) ** 2       # lam * r_w
        for frac in (0.3, 0.9):
            s = frac * r
            A, X, uu, ww = md.cocycle(s)
            p = md.p(md.grid)
            B = np.zeros((NG, 2, 2))
            B[:, 0, 0] = 1 + s * p
            B[:, 0, 1] = s
            B[:, 1, 0] = p
            B[:, 1, 1] = 1
            e30 = np.abs(A - B).max()
            mean = np.mean(np.log(1 + ww))
            mu = s * np.sin(np.pi * w) ** 2 / (2 * u)
            kap = u * u / np.sin(np.pi * w) ** 2
            e = 2 - (kap - 2) * mu
            T = np.array([[1, 0], [1, -s]])
            S = T @ B @ np.linalg.inv(T)
            err31 = max(abs(S[:, 0, 0] - (e - 2 * mu * np.cos(2 * np.pi * (2 * md.grid + w)))).max(),
                        abs(S[:, 0, 1] + 1).max(), abs(S[:, 1, 0] - 1).max(), abs(S[:, 1, 1]).max())
            print('lam=%5.0f u=%.1f w=%.5f s/(lam r)=%.1f: iter.res %.1e  |u-p| %.2e |w| %.2e  |A-B| %.2e (x lam: %.2f)'
                  '  mean log(1+w) %.1e  (27.31) err %.1e'
                  % (lam, u, w, frac, md.last_res, abs(uu - p).max(), abs(ww).max(), e30, lam * e30, mean, err31))
