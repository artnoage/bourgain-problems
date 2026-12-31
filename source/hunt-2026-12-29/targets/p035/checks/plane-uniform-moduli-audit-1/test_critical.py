"""
The most dangerous situation for Proposition 4 that I can construct (numerical evidence only).
Exact tail of a pole, arc length theta:  the core {e ~ 1} expands with the speed 2/sqrt3, alpha is transported with the speed sqrt3
(and alpha >> e far outside of the core), the free path Y drifts with the speed 1/sqrt3.  A weight psi = exp(R0 theta) adds the drift 2 R0:
   R0 = 1/(2 sqrt3) = 0.289 : the weighted path moves with the core;    R0 = 1/sqrt3 = 0.577 : it moves with alpha.
Attack 5: in addition d = K_0 * 1[e > eta] kills the path in the core, so that the term int int rho e cannot pay for alpha.
The tail is long: ratio q between two scales down to 1e-14 (about 48 units of n).  nbar is placed inside the tail.
ratio = A / (max(J,B) + E) as in test_prop4_adv.py.
usage: like test_lacunary.py
"""
import sys
import numpy as np
from test_lacunary import *
from test_prop4 import prolong

HEAD = open(__file__.replace('test_critical', 'test_prop4_adv')).read().split('def run(')[1].split('zero = lambda')[0]
exec('def run(' + HEAD)


def slope_weight(jb, R0, sign, sig=0.4):
    """log psi = sign*R0*theta, theta = arc length from the pole at 0 (both sides), smoothed at 0 and at the far end"""
    yy = R.y0[R.idx[jb]]; l = np.sqrt(R.Lam[jb]); th, tot = arc(yy, l)
    i0 = int(np.argmin(np.abs(yy)))
    d = np.abs(th - th[i0]); d = np.minimum(d, tot - d)
    g = sign * R0 * d
    hp = np.diff(np.append(th, tot)); hm = np.roll(hp, 1); vol = 0.5 * (hp + hm)
    up = -sig ** 2 / hp / vol; lo = -sig ** 2 / hm / vol; di = 1.0 - up - lo
    for _ in range(2):
        g = tri_periodic(lo, di, up, g)
    return g


zero = lambda al, e, V: 0 * V
s3 = np.sqrt(3.0)
slopes = [0.0, 0.1, 0.2, 0.5 / s3, 0.35, 0.45, 1 / s3, 0.7, 1.0, 1.5, 2.5]
Lq = 1.5 * np.log(1 / q)
top = 1.5 * np.log(0.3)
nbars = [top - f * Lq for f in (0.05, 0.2, 0.4, 0.6, 0.8)] if K <= 3 else [top - f * Lq for f in (0.1, 0.5, 1.1, 1.5)]
modes = [('v=d=0', zero, zero)]
for K0 in (1.0, 10.0):
    for eta in (1.2, 0.5, 0.1, 0.02):
        modes.append((f'5: d={K0:g}*1[e>{eta:g}]', zero, lambda al, e, V, K0=K0, eta=eta: K0 * (e > eta)))
modes.append(('5: d=min(10 e,4)', zero, lambda al, e, V: np.minimum(10 * e, 4.0)))
modes.append(('v=.3V, d=.6V', lambda al, e, V: 0.3 * V, lambda al, e, V: 0.6 * V))
modes.append(('v=.02V, d=10*1[e>.1]', lambda al, e, V: 0.02 * V, lambda al, e, V: 10.0 * (e > 0.1)))
for nm, vf, df in modes:
    table = {}
    for R0 in slopes:
        b = (-1, 0, 0, 0)
        for nb in nbars:
            jb = int(round((nb - nmin) / dn))
            for sgn in (1, -1):
                res = run(jb, slope_weight(jb, R0, sgn), vf, df)
                i = int(np.nanargmax(res[:, 1]))
                if res[i, 1] > b[0]:
                    b = (res[i, 1], nb, res[i, 0], res[i, 2])
        table[R0] = b
    w = max(table, key=lambda r: table[r][0])
    print(f'  {nm:24s}' + ' '.join(f'{r:.2f}:{table[r][0]:.2f}' for r in slopes) + f'   | worst R0={w:.3f} nbar={table[w][1]:.1f} n0={table[w][2]:.1f} y={table[w][3]:+.1e}')
    sys.stdout.flush()
print(f'  [{time.time() - t0:.0f}s]')
