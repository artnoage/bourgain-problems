"""Largest eigenvalue of the strip operator in the window (f(0), f(0)+g0*lam/2), against |mu(s_+)| (NOT a proof)."""
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from cocycle import *
from theorem19 import blocks, count_below
near = 0.5 - 1/(10*np.pi) + 1e-4*np.sqrt(2)
for lam, u, w, L in ((50., 2.5, near, 1000), (50., 2.2, near, 1000), (200., 2.5, near, 1000), (200., 2.2, near, 1000)):
    r = 2*u/np.sin(np.pi*w)**2                       # lam * r_w
    A, B, b = blocks(lam, u, w, 0.1234, L, 4)
    top = count_below(lam*u + (u-2)*lam/2, A, B)
    lo, hi = 0.0, (u-2)*lam*lam/2                     # in units of s
    for _ in range(45):
        mid = (lo + hi)/2
        if count_below(lam*u + mid/lam, A, B) >= top: hi = mid
        else: lo = mid
    n = np.arange(-1, 4*L)
    wn = v(0.1234 + (n+1)*w) - v(0.1234 + n*w)
    q = 2*u/(u*u - wn*wn)
    lim = eigvalsh_tridiagonal(q[1:] + q[:-1], -q[1:-1], select='i', select_range=(len(q)-2, len(q)-2))[0]
    print('lam=%g u=%g w=%.8f: largest s/(lam r_w) = %.4f, |mu(s_+)| = %.4f' % (lam, u, w, hi/r, lim/r))
