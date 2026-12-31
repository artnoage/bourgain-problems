"""Does alpha <= C e hold pointwise?  (then Proposition 4 would be trivial)   max of alpha/e over space-time for 2 scales of ratio q"""
import sys
import numpy as np
for q in ('1e-2', '1e-4', '1e-7', '1e-14'):
    sys.argv = ['x', '2', q, 'equal', 'one']
    ns = {}
    src = open('test_lacunary.py').read().split("if __name__")[0]
    exec(compile(src, 't', 'exec'), ns)
    R = ns['R']; best = (0, 0, 0); 
    for j in range(5, len(R.n)):
        y, l, a, k, e, p = R.geom(j)
        ok = e > 1e-5
        r = np.where(ok, R.al[j] / np.maximum(e, 1e-300), 0)
        i = int(r.argmax())
        if r[i] > best[0]: best = (r[i], R.n[j], y[i], e[i], R.al[j][i])
    print(f'   q={q}: max alpha/e (where e>1e-5) = {best[0]:.1f} at n={best[1]:.1f} y={best[2]:.2e} (e={best[3]:.2e}, alpha={best[4]:.2e})')
