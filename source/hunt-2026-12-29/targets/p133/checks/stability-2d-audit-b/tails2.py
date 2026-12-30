"""|| |y|^8 P_c w || restricted to |y| <= R0 (outside the rounding errors of size 1e-21..1e-13 are multiplied by |y|^8 ~ 1e18..1e23)."""
import numpy as np
from radial import *
for src in ('runs/C1.npz', 'runs/C2.npz'):
    D = np.load(src); R, n = float(D['R']), int(D['n']); G = Radial(R, n); S = Soliton(G); polish(G, S); r = G.r; ts = D['times']; tm = float(D['tau1']) - float(D['L'])
    print(src); print('  tau   R0=60        100         160        | T^.5 * same | noise estimate for R0 = 60, 100, 160 (from max|w| in the outer part)')
    for t in (0., 1., 2., 3., 4., 6., 8., 10., 12., 15., 18., 20., 22., 25., 28., 30., 35., 40., 45., 50.):
        if t > tm + 1e-9: break
        i = np.where(np.abs(ts - t) < 1e-9)[0][0]; w = D['w'][i][:, 0]; wc = w - S.P0(w); T = np.sqrt(1 + t * t)
        fl = np.abs(wc / G.sq)[(r > 0.6 * R) & (r < 0.75 * R)].max()
        v = [np.linalg.norm((r ** 8 * wc)[r <= a]) for a in (60, 100, 160)]
        nz = [fl * np.sqrt(2 * np.pi * a ** 18 / 18) for a in (60, 100, 160)]
        print('%5.0f' % t, ' '.join('%11.3e' % x for x in v), '|', ' '.join('%10.2e' % (np.sqrt(T) * x) for x in v), '|', ' '.join('%9.1e' % x for x in nz))
