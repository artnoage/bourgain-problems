"""Random hierarchical measures (up to 24 bumps, positions on random scales, masses over many orders): Lemmas 1, 2, 3."""
import numpy as np, sys, time
from fd import *
from test_lemmas123 import density
rng = np.random.default_rng(7)
worst = dict(al=0, z=0, minp=9, ming=9, Dp=0, dne=0, DV=0, pe=0)
t0 = time.time()
ntest = int(sys.argv[1]) if len(sys.argv) > 1 else 40
for tt in range(ntest):
    # random tree of centres
    m = rng.integers(2, 25)
    cs = [0.0]
    for q in range(m - 1):
        base = cs[rng.integers(len(cs))]
        cs.append(base + rng.choice([-1, 1]) * 10 ** rng.uniform(-9, -0.6))
    cs = ((np.array(cs) + 0.5) % 1.0) - 0.5
    cs = np.unique(np.round(cs, 14))
    gap = np.min(np.diff(np.sort(cs))) if cs.size > 1 else 1
    b = 10 ** rng.uniform(-11, -9.5)
    cs2 = [cs[0]]
    for x in cs[1:]:
        if x - cs2[-1] > 60 * b: cs2.append(x)
    cs = np.array(cs2)
    M = 10 ** rng.uniform(-6, 0, cs.size)
    W = np.full(cs.size, b)
    bg = 10 ** rng.uniform(-14, -4)
    y = make_grid(cs, W, 0.05)
    lam0 = density(y, cs, W, M, bg)
    try:
        R = Run(y, lam0, -76, 4, 0.02, 0.12)
    except Exception as ex:
        print('test', tt, 'solver failed', ex); continue
    dn = R.dn
    for j in range(2, len(R.n)):
        yy, l, a, k, e, p = R.geom(j)
        al = R.al[j]
        worst['al'] = max(worst['al'], al.max())
        worst['minp'] = min(worst['minp'], p.min()); worst['ming'] = min(worst['ming'], (e - p / 2).min())
        if j % 10 == 0:
            h = np.diff(np.append(yy, yy[0] + 1))
            x = np.concatenate([[0], np.cumsum(0.5 * ((al - 1)[:-1] + (al - 1)[1:]) * h[:-1])])
            lam = np.exp(2 * R.n[j]) / l ** 4      # lambda = c^-2 = s^2/l^4
            vol = 0.5 * (h + np.roll(h, 1))
            x -= np.sum(x * lam * vol) / np.sum(lam * vol)
            worst['z'] = max(worst['z'], np.max(np.abs(x / l)))
            Dp = l * deriv(yy, p)[0]; De = l * deriv(yy, e)[0]; V = 0.5 * (e + p)
            ok = e > 1e-5
            worst['Dp'] = max(worst['Dp'], np.max(np.abs(Dp[ok]) / e[ok])); worst['DV'] = max(worst['DV'], np.max(0.5 * np.abs(Dp + De)[ok] / V[ok]))
            worst['pe'] = max(worst['pe'], np.max(p[ok] / e[ok]))
            if R.idx[j].size == R.idx[j - 1].size:
                e1 = R.geom(j - 1)[4]
                worst['dne'] = max(worst['dne'], np.max(np.abs((e - e1)[ok]) / dn / e[ok]))
    if tt % 10 == 9: print(tt + 1, {k_: float(f'{v_:.4g}') for k_, v_ in worst.items()}, f'[{time.time() - t0:.0f}s]'); sys.stdout.flush()
print('final', worst)
