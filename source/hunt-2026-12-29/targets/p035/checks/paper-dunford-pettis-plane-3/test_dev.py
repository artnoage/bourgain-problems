"""Where does |m-y| > 2 l come from in the 'pole' examples?  Refinement of the mesh, position and time of the maximum."""
import numpy as np, time
from fd import *
def track(delta, per, dn, lamf, n_a, n_b, label):
    mesh = Mesh(delta, per); lam0 = lamf(mesh); sol = FD(mesh, lam0, np.exp(n_a), per_unit=per)
    best = (0,); amax = 0; grad = np.max(np.abs(np.diff(np.log(lam0))))
    for q in range(1, int(round((n_b-n_a)/dn))+1):
        n = n_a+q*dn; sol.step(np.exp(n)); sol.maybe_coarsen()
        l = np.sqrt(sol.s/sol.w); z = np.abs(sol.xm/l); i = int(np.argmax(z)); amax = max(amax, sol.al.max())
        if z[i] > best[0]: best = (z[i], n, sol.m.y[i], l[i]/sol.m.h[i], sol.w[i]**2)
    print(f'{label:32s} per={per:4d} dn={dn:.3f}: largest jump of log lambda_0 between neighbours {grad:6.2f}; max|m-y|/l = {best[0]:8.4f} at n={best[1]:7.2f}, y={best[2]:9.2e}, l/h there {best[3]:8.4f}, lambda there {best[4]:8.2e}; max alpha {amax:6.3f}', flush=True)
delta = 1e-6
for width in (0.10, 0.25):
    for per, dn in ((50, 0.02), (100, 0.02), (200, 0.02), (400, 0.02)):
        f = lambda mesh: poles_density(mesh, 0.2, width, lambda j, r: 10.0**r.uniform(-6, 0), 1e-12)
        track(delta, per, dn, f, np.log(delta**2)-16, 3.0, f'random masses, width {width}')
