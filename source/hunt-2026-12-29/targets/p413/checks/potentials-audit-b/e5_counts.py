"""(E5) lower bounds of |v(t_*+n1 w) - v(t_*+(p-n2) w)| off the diagonal and off the antidiagonal ((26.17), item 2 of 26.7), and
(E6) number of sites with |n1-n2| <= R, n1+n2 != p and small weighted potential ((26.18)), as functions of the size k of the box."""
import numpy as np
from model import V, tstar, GOLD

w = GOLD
for c3 in (0.3, 0.6):
    v = V(c3)
    for eta in (0.0, 1e-3):
        for p in (0, 1):
            row = []
            for k in (50, 200, 800, 3200):
                phi = 0.5 + eta; ts = tstar(phi, p, w, 0)
                I = np.arange(int(np.ceil(p / 2 - k)), int(np.floor(p / 2 + k)) + 1)
                x = v(ts + I * w)
                o = np.argsort(x); best = np.inf
                # nearest values among sites n' not in {n, p-n}: compare with a few neighbours in the sorted list
                for d in (1, 2, 3):
                    dd = x[o[d:]] - x[o[:-d]]; a = I[o[d:]]; b = I[o[:-d]]
                    ok = (a != b) & (a != p - b)
                    if ok.any(): best = min(best, dd[ok].min())
                row.append('k=%d: %.1e (k^-2=%.1e)' % (k, best, k ** -2.0))
            print('min |v(n)-v(n\')|, c3=%.1f eta=%.0e p=%d:' % (c3, eta, p), ' '.join(row))
rng = np.random.default_rng(3)
for c3 in (0.3, 0.6):
    v = V(c3)
    for eta, f0E in ((0.0, 0.01), (1e-3, 0.0), (0.02, 0.0)):
        p = 1; phi = 0.5 + eta; ts = tstar(phi, p, w, 0)
        for h in (1e-1, 1e-2, 1e-3):
            out = []
            for k in (50, 200, 800, 3200):
                I = np.arange(int(np.ceil(p / 2 - k)), int(np.floor(p / 2 + k)) + 1)
                cnt = 0
                for d in range(-2, 3):
                    n2 = I + d; y = ts + I * w
                    W = v(y) + v(phi + ts + n2 * w)
                    if d == 0:
                        b2 = 1 / max(abs(eta), abs(f0E)); F = b2 * (W + f0E)
                    else:
                        F = W + 0.3 * d
                    cnt += int(np.sum((np.abs(F) < h / 2) & (I + n2 != p)))
                out.append('k=%d: %d' % (k, cnt))
            print('#{|n1-n2|<=2, |V|<h/2}, c3=%.1f eta=%.0e f0-E=%.2g h=%.0e:' % (c3, eta, f0E, h), ' '.join(out), '  (density of the set ~ C h)')
