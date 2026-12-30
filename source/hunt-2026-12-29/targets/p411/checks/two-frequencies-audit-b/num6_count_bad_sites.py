"""(7.2)_M at small scales: number of sites of Q_L(0) that are not fairly M-good; independent / near / equal frequencies, theta2 = theta1+1/2, E = 0."""
import numpy as np
from multiprocessing import Pool
from num5_LD import setup, g, s2
lam = 2.0; gam = .25
def count(args):
    M, L, w, th, E, u, rows = args; cols, T0, dg, o = setup(M); k2 = np.exp(-2 * gam * M - 2 * M ** .95); n1, n2 = cols[:, 0], cols[:, 1]; bad = []
    for x1 in rows:
        for x2 in range(-L, L + 1):
            V = 2 * lam * np.cos(2 * np.pi * (th[0] + (n1 + x1) * w[0])) + 2 * lam * np.cos(2 * np.pi * (th[1] + (n2 + x2) * w[1])) + u * (n1 + x1 == n2 + x2)
            T = T0.copy(); T[dg, np.arange(len(dg))] = V - E; G = T.T @ T + k2 * np.eye(len(dg)); r = T[o]
            if 1 - r @ np.linalg.solve(G, r) > 2 * np.exp(-2 * gam * M): bad.append((x1, x2))
    return bad
if __name__ == "__main__":
    M = 6
    for nm, w in (("independent", (g, s2)), ("near 1e-2", (g, g + 1e-2 * np.sqrt(3) / 2)), ("equal", (g, g))):
        for u in (0., .02):
            for L in (20, 40, 80):
                jobs = [(M, L, w, (.137, .637), 0., u, range(-L + k, L + 1, 12)) for k in range(12)]
                with Pool(6) as p: B = sum(p.map(count, jobs), [])
                B = np.array(B).reshape(-1, 2)
                print(f"M={M} {nm:12s} u={u:.2f} L={L:3d}: bad sites {len(B):5d}, on the diagonal {int(np.sum(B[:,0]==B[:,1])):4d}, L^0.7={L**.7:.0f}, L^0.8={L**.8:.0f}, 2L+1={2*L+1}", flush=True)
