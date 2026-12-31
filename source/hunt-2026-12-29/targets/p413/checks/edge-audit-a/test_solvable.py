"""Solvable case v=0, f = u lam delta_0, eta=0: two free particles with a contact interaction U=u lam.
Exact pair band: E = sign(U) sqrt(U^2+16 cos^2(K/2)); with kappa=K+pi and s=lam(E-U):  2 cos kappa = 2 - u s/2 - s^2/(4 lam^2).
Test: trace of the exact cocycle A_s of 28.2 (computed by (27.29)) against this formula, and w_s=0 (constant cocycle => det X_s=1)."""
import numpy as np
from math import pi
from exact_cocycle import *
v0 = lambda x: 0.0 * np.asarray(x) if np.ndim(x) else 0.0
for u in (3.0, -4.0):
    for lam in (10., 20., 40.):
        mod = Model(v0, None, lambda j: u if j == 0 else 0.0, 0, 0.6180339887, 0.0, lam)
        for s in (0.4 * np.sign(u), 1.5 * np.sign(u), -0.5 * np.sign(u)):
            Nj = N_rows(mod, s, [0.0], 0.0, 4, W=9, pad=6)
            uu, ww, X, it = fixed_point(mod, s, [0.0], 0.0, Nj)
            tr = np.trace(X[0]) / np.sqrt(np.linalg.det(X[0]))
            ex = 2 - u * s / 2 - s * s / (4 * lam * lam)
            print("u=%5.1f lam=%4.0f s=%5.2f  tr A_s=%.12f  exact=%.12f  diff=%.1e  w=%.1e" % (u, lam, s, tr, ex, tr - ex, ww[0]))
