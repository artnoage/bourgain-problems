"""Path estimate with nbar in the middle of the scales and psi peaked at a point (R0 = 3, floor 1e-6; only points where the mesh resolves l at the time nbar); control: delta0 = 0 (linear growth expected)."""
import numpy as np, time
from fd import *
from test_path import *
delta = 1e-10; per, dn = 25, 0.04; mesh = Mesh(delta, per)
cases = [('one point mass at 0', lambda m: 1e-13+np.exp(-0.5*(m.y/(3*m.delta))**2)/(np.sqrt(2*np.pi)*3*m.delta), 0),
         ('random amp=10 seed=3', lambda m: random_density(m, 10, 1.0, 3), 10), ('random amp=10 corr=2 seed=5', lambda m: random_density(m, 10, 2.0, 5), 10),
         ('poles, equal masses', lambda m: poles_density(m, 0.3, 0.1, lambda j, r: 1.0, 1e-6), 0), ('poles, random masses', lambda m: poles_density(m, 0.2, 0.1, lambda j, r: 10.0**r.uniform(-6, 0), 1e-12), 8)]
for name, f, ext in cases:
    lev = forward(mesh, f(mesh), np.log(delta**2)-10-ext, 0.0, dn, per); phi = majorant(lev, dn, 3.0)
    for nb in (0.0, -15.0, -30.0):
        k = max(i for i, L in enumerate(lev) if L[0] <= nb+1e-9); lv = lev[:k+1]; ph = phi[:k+1]
        n, m, c, V, al = lv[-1]; X, L = arclen(m, c, np.exp(n)); w0, w1 = 0, 0; N = m.N
        ratio = np.sqrt(np.exp(n)*c)/m.h; good = np.where(np.array([ratio[max(0, i-30):i+31].min() for i in range(N)]) > 4)[0]
        if len(good) == 0: print(name, nb, 'no resolved point'); continue
        for i1 in good[np.linspace(0, len(good)-1, 7).astype(int)]:
            d = np.abs(X-X[i1]); psi = np.maximum(np.exp(-3*np.minimum(np.minimum(d, L-d), 200)), 1e-6)
            for d0 in (0.25,):
                res, w = backward(lv, dn, psi, d0, ph, 0.0); w0, w1 = max(w0, w[0]), max(w1, w[1])
        r0, wc = backward(lv, dn, np.ones(N), 0.0, ph, 0.0)
        print(f"{name:28s} nbar={nb:5.1f}  psi peaked at 7 points: worst (a) {w0:6.2f}  worst (b) {w1:6.2f} | control delta0=0, psi=1: sup P/E at nbar-n = " + ' '.join(f'{a:.0f}:{b:.1f}' for a, b, _ in r0[::2]), flush=True)
