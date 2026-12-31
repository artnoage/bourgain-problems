"""Where the reducibility hypothesis of Proposition 28.4 fails: eigenvectors of L_phi near f(k) (see test_bloch.py) for growing
lam^2*eta.  Localized eigenvectors in the Fourier variable m = Bloch solutions; eigenvectors spread over all modes = none.
An illustration in double precision, not a proof."""
import numpy as np
from exact_cocycle import *
from test_count import make, v1, f1, v3, golden
from test_bloch import L_op

for name, v, f, lam in (("cos, u=3, lam=60", v3, lambda j: 3.0 if j == 0 else 0.0, 60.), ("general v, lam=80", v1, f1, 80.)):
    for e in (0.0, 0.03, 0.1, 0.2, 0.3, 0.5):
        mod = make(v, f, golden, lam, e)
        out = []
        for M in (60, 120):
            H, ms, js = L_op(mod, 0.1377, M, 3)
            ev, U = np.linalg.eigh(H)
            near = np.nonzero(np.abs(ev) < 0.3 * lam)[0] if name[0] == "g" else np.nonzero(np.abs(ev - 3 * lam) < 0.3 * lam)[0]
            f0 = mod.lam * mod.f(0)
            pm = (np.abs(U[:, near].reshape(len(js), len(ms), -1)) ** 2).sum(axis=0)
            c = ms @ pm
            spread = np.sqrt(((ms[:, None] - c) ** 2 * pm).sum(axis=0))
            ipr = 1 / (pm ** 2).sum(axis=0)
            s = lam * (ev[near] - f0)
            wide = ipr > 0.2 * len(ms)
            out.append("modes %d: %3d eigenvalues near f(k), %3d eigenvectors spread over more than 20%% of the modes%s" % (
                len(ms), len(near), wide.sum(), (", with s in [%.3f, %.3f] (%d of the %d eigenvectors with s < 0)" % (s[wide].min(), s[wide].max(), (wide & (s < 0)).sum(), (s < 0).sum())) if wide.any() else ""))
        print("%-18s lam^2*eta=%.2f  " % (name, e) + " | ".join(out))
