"""Near a stationary front between two far poles: decay of e, p, alpha in arc length (prediction by linearization in the tail a^2=4/3, k=2/3:
e, p ~ exp(-2 sqrt3 theta), alpha ~ exp(-4 theta/sqrt3), hence alpha ~ e^(2/3), alpha/e ~ e^(-1/3))."""
import numpy as np
from fd import *
from test_prop4 import arc
b = 1e-9
cs = np.array([-0.25, 0.25])
y = make_grid(cs, np.array([b, b]), 0.05, core=14.0)
lam0 = sum(np.exp(-0.5 * np.minimum(((y - c) / b) ** 2, 1400.0)) / b for c in cs) + 1e-18
nmin = 1.5 * np.log(b) - 36
R = Run(y, lam0, nmin, 0.0, 0.05, 0.1)
for n in (-20.0, -12.0):
    j = int(np.argmin(np.abs(R.n - n)))
    yy, l, a, k, e, p = R.geom(j)
    th, tot = arc(yy, l)
    i0 = int(np.argmin(np.abs(yy)))            # front at y = 0
    t = th - th[i0]
    al = R.al[j]
    sel = (t > 1.5) & (e > 1e-9) & (yy < 0.25)
    # part between the front and the minimum of e
    im = np.nonzero(sel)[0]; im = im[: int(np.argmin(e[im])) + 1]
    im = im[(e[im] > 1e-7)]
    se = np.polyfit(t[im], np.log(e[im]), 1)[0]; sp = np.polyfit(t[im], np.log(p[im]), 1)[0]; sa = np.polyfit(t[im], np.log(al[im]), 1)[0]
    r = np.where(e > 1e-9, al / np.maximum(e, 1e-300), 0)
    print(f'n={R.n[j]:.1f}: slopes of log e {se:.3f}, log p {sp:.3f} (predicted {-2*np.sqrt(3):.3f}), log alpha {sa:.3f} (predicted {-4/np.sqrt(3):.3f}), quotient {sa/se:.3f} (2/3);'
          f' alpha(0)={al[i0]:.3f} e(0)={e[i0]:.3f} V(0)={(e[i0]+p[i0])/2:.3f}; max alpha/e where e>1e-9: {r.max():.0f} at e={e[r.argmax()]:.1e}')
    for q in (1e-2, 1e-4, 1e-6, 1e-8):
        w = np.nonzero((t > 0) & (e < q))[0]
        if w.size == 0: continue
        ii = w[0]
        print(f'     e={e[ii]:.1e}: alpha/e = {al[ii]/e[ii]:.1f}, alpha/e^(2/3) = {al[ii]/e[ii]**(2/3):.3f}')
