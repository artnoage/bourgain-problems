# Continuation of t30_A1.py, v(x) = 4 cos(2 pi x) + 0.4 cos(4 pi x), golden mean.
# (i) on the spectrum: L(e) > 0 and slope 2 pi near y = 0 (acceleration one);
# (ii) e = -5.6, dist(e, Sigma) = 1.69 < 1.93 = largest gap: no interval of slope 2 pi.
import numpy as np
from t30_A1 import lyap, spectrum

lam, c2 = 2.0, 0.4
ev = spectrum(lam, c2)
print("min, max of box spectrum", ev[0], ev[-1])
ys = np.array([0.0, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18, 0.21])
idx = np.linspace(0, len(ev) - 1, 13).astype(int)
for i in idx:
    e = ev[i]
    L = lyap(e, ys, lam, c2, n=60000)
    print("e=%8.4f L=%.4f slopes/2pi: %s" % (e, L[0], " ".join("%.3f" % t for t in np.diff(L) / (0.03 * 2 * np.pi))))
for e in (-5.6, -5.8):
    ys2 = np.array([0.0, 0.20, 0.23, 0.24, 0.245, 0.2475, 0.25, 0.2525, 0.255, 0.26, 0.27, 0.30])
    L = lyap(e, ys2, lam, c2, n=200000)
    top = np.log(c2 / 2) + 4 * np.pi * ys2
    print("e=%.2f: L(e,y) - max(L(e,0), log(c2/2)+4 pi y):" % e)
    for y, l, t in zip(ys2, L, top):
        print("   y=%.4f  L=%.5f  diff=%.1e" % (y, l, l - max(L[0], t)))
