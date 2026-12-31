import numpy as np, time, sys
from law import *
K = 96; nu = 18; delta = 1e-12; n0 = np.log(delta**2)+2
xi = np.abs(np.random.default_rng(5).normal(size=(nu, K)))          # positive components: the sources of all scales have the same sign
def run(name, dens, ext, per, dn, As, kaps):
    mesh = Mesh(delta, per); t0 = time.time(); H = shells_even(mesh, 1.5, nu)
    fl = Flow(mesh, dens(mesh), H, n0-10-ext, 3.0, dn, per, n0)
    print(f'{name}, N={mesh.N}, dn={dn}, levels {len(fl.lev)}, max|g| {max(np.sqrt((L[4]**2).sum(1)).max() for L in fl.lev):.6f}, max Qb/alpha {max((L[6]/L[3]).max() for L in fl.lev):.6f}  [{time.time()-t0:.0f}s]', flush=True)
    for A in As:
        for kap in kaps:
            t0 = time.time(); rec, big = solve_law(fl, xi, A, 10.0, kap, kap > 0, record=6.0)
            print(f"  A={A:3.1f} kappa={kap:4.2f}: sup_y E|u| at n = " + ' '.join(f'{r[0]:.0f}:{r[1]:.3f}' for r in rec) + f" (end: y={rec[-1][3]:.0e}, int E|u| dy {rec[-1][4]:.4f}, P(u!=0) {rec[-1][5]:.2f}) | max|u|/A1 {big[0]/(10*A):.3f} (<=1) max|U'|/A {big[1]/A:.2f}  max|int(F+u)| {big[2]:.1e} [{time.time()-t0:.0f}s]", flush=True)
run('uniform density', lambda m: np.ones(m.N), 0, 20, 0.05, (1.0, 1.5, 2.0), (0.0, 0.05, 0.2))
run('random density amp=6', lambda m: random_density(m, 6, 1.0, 2), 6, 20, 0.05, (1.0, 1.5, 2.0), (0.0, 0.05, 0.2))
run('random density amp=6', lambda m: random_density(m, 6, 1.0, 2), 6, 40, 0.025, (1.0,), (0.0, 0.2))
