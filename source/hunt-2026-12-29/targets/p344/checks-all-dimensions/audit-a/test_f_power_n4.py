"""
Item (f), n=4: sup over ALL coefficient arrays on [N]^3 (monotone ascent of test_f_power.py), N = 4, 8, 12, 16.
"""
import numpy as np, time, sys
import test_f_power as t
t.rng = np.random.default_rng(17)
t0 = time.time()
plan = [(4, (2.5, 2.9, 3.0, 3.2, 10 / 3, 3.5), 80), (8, (2.5, 2.9, 3.0, 3.2, 10 / 3, 3.5), 60), (12, (2.9, 3.0, 10 / 3), 25), (16, (3.0, 10 / 3), 15)]
for N, ps, iters in plan:
    for p in ps:
        res = []; best = 0
        for name, a in t.starts(N, 3):
            if N >= 12 and name in ('random sparse', 'oblique plane'): continue
            if N >= 16 and name in ('random complex', 'hyperplane'): continue
            h, _ = t.ascend(a.astype(complex), N, 3, p, iters)
            best = max(best, h[-1]); res.append('%s %.3f->%.3f' % (name, h[0], h[-1]))
        print('n=4 p=%.3f N=%2d max %.3f : ' % (p, N, best), ' | '.join(res), ' [%ds]' % (time.time() - t0), flush=True)
