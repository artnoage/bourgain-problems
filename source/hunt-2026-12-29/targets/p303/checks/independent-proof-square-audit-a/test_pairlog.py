"""(1.4),(1.5) with m=2: coins on the pair walls of the classes A,B,C0,C0' (both points at energy 0)"""
import numpy as np
from walls import pair_coin
from qw import critical_points, summary
from fastM import Mfast
rng = np.random.default_rng(21)
for cls in ('A', 'B', 'C0', 'C0p'):
    done = 0
    while done < 2:
        C, u1, u2, kap, mm = pair_coin(rng, cls)
        r = critical_points(C, N=32, iters=45)
        s = summary(r)
        d = lambda x: min(x['omega'], np.pi - x['omega'])
        at0 = [x for x in r if d(x) < 1e-7]
        rest = [d(x) for x in r if d(x) >= 1e-7]
        if s['min'] + s['max'] != s['sad'] or len(at0) != 2 or min(rest) < 0.05 or min(abs(x['det']) for x in at0) < 1e-3:
            continue
        done += 1
        rad = min(min(rest) / 8, 0.0015)
        pts, vals = [], []
        for rho in (rad, rad / 2, rad / 4):
            for ph in np.linspace(0.12, 0.88, 6) * np.pi:
                sp = rho * np.exp(1j * ph)
                pts.append(sp)
                vals.append(Mfast(sp, C, tol=1e-12)[0].ravel())
        pts = np.array(pts)
        L = np.log(pts)
        B = np.stack([f for p in range(5) for f in (pts ** p, pts ** p * L)], 1)
        sc = np.abs(B).max(0)
        sol, *_ = np.linalg.lstsq(B / sc, np.array(vals), rcond=None)
        a0 = (sol[1] / sc[1]).reshape(4, 4)
        pred = 0
        for x in at0:
            u = x['u']
            pred = pred + {'min': 1j, 'max': -1j, 'sad': -1}[x['type']] / (2 * np.pi * np.sqrt(abs(x['det']))) * np.outer(u, u.conj()) / np.vdot(u, u).real
        print(cls, s, 'types at the common energy', [x['type'] for x in at0], 'det', ['%.3f' % x['det'] for x in at0], 'rel. error of a_1+a_2: %.1e' % (np.linalg.norm(a0 - pred) / np.linalg.norm(pred)), 'rank2 sv', np.round(np.linalg.svd(a0, compute_uv=False), 6), flush=True)
