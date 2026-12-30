# Illustration only (no proof): power law fits through the local maxima in tau of |eta|_loc and of ||u-S-z||_{L2}.
# The modulus of eta beats with the period pi (eta solves a real-linear equation with the frequencies +-(1+k^2)),
# so the maxima, and not the values at fixed tau, show the decay.
import numpy as np, sys
def fit(t, v, a, b):
    s = (t >= a) & (t <= b)
    if s.sum() < 3:
        return float('nan'), int(s.sum())
    x = np.log(1 + t[s]); y = np.log(v[s])
    return -np.polyfit(x, y, 1)[0], int(s.sum())
for f in sys.argv[1:]:
    r = np.load(f)['rows']; r = r[np.argsort(r[:, 0])]; t = r[:, 0]
    print('==', f, 'tau from', t[0], 'to', t[-1])
    for name, c in (('||u-S-z||', 1), ('|eta|_loc', 2), ('|zeta|_loc', 3)):
        v = r[:, c]
        if name == '|zeta|_loc':
            pt, pv = t, v
        else:
            i = np.where((v[1:-1] >= v[:-2]) & (v[1:-1] > v[2:]))[0] + 1
            pt, pv = t[i], v[i]
        T = t[-1]
        out = []
        for a, b in ((8, 16), (12, 24), (16, 32), (24, 48), (32, 64), (48, 90), (12, 0.8 * T), (20, 0.8 * T)):
            if b <= 0.85 * T + 1e-9:
                e, n = fit(pt, pv, a, b); out.append('[%g,%g]: %.2f (%d)' % (a, b, e, n))
        print('  %-11s' % name, '  '.join(out))
