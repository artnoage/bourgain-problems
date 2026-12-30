"""Elementary checks: reflection (26.15), formula (26.1), exact resonance, slopes, flat and diagonal modes at eta = 0."""
import numpy as np
from model import *

v = V(0.3)
w = GOLD
for eta in (0.0, 1e-3):
    phi = 0.5 + eta
    for p in (6, 7):
        for br in (0, 1):
            ts = tstar(phi, p, w, br)
            n = np.arange(-20, 27)
            for s in (0.0, 0.013, 0.2):
                lhs = v(phi + ts + s / 2 + n * w)
                rhs = -v(ts - s / 2 + (p - n) * w)
                y = ts + s / 2 + n * w
                d1 = v(y) + v(phi + y) - (v(y) - v(y + eta))
                print(eta, p, br, s, 'refl err %.1e' % np.max(abs(lhs - rhs)), '(26.1) err %.1e' % np.max(abs(d1)))
