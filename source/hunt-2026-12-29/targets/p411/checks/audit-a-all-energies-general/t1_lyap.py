"""Test 1: L(e,.) for real e in the spectrum: L>0, slope 2 pi up to a height, then 4 pi; a'(e)."""
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from common import *

for pot in (POT_A, POT_B, POT_AMO):
    N = 6765
    d = pot.v(0.1234567 + OMEGA * np.arange(N))
    ev = eigvalsh_tridiagonal(d, np.ones(N - 1))
    print("==", pot.name, " spec in [%.4f, %.4f]" % (ev[0], ev[-1]), " largest gaps", np.sort(np.diff(ev))[-4:])
    # five energies close to the spectrum
    for q in (0.02, 0.25, 0.5, 0.75, 0.98):
        e = ev[int(q * N)]
        ys = np.array([0.0, 0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5])
        Ls = []
        for y in ys:
            if y == 0:
                L, s = lyap(pot, e, 0.0, N=20000, nx=64)
            else:
                g, L = green_avg(pot, e, y, nx=1024, nit=200)
            Ls.append(L)
        Ls = np.array(Ls)
        slopes = np.diff(Ls) / np.diff(ys) / (2 * np.pi)
        print("e=%.6f L(e,0)=%.5f" % (e, Ls[0]), "slopes/2pi:", np.array2string(slopes, precision=4, suppress_small=True))
