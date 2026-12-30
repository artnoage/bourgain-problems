"""(LD_2) and (7.1)_M at small scales: fraction of t for which the residual functional J_{M,gamma}(0) > e^{-2 gamma M}, axis-parallel and diagonal lines."""
import numpy as np
from multiprocessing import Pool
g = (np.sqrt(5) - 1) / 2; s2 = np.sqrt(2) - 1; lam = 2.0; gam = .25
def setup(M):
    cols = [(a, b) for a in range(-M, M + 1) for b in range(-M, M + 1)]; rows = [(a, b) for a in range(-M - 1, M + 2) for b in range(-M - 1, M + 2)]
    ri = {p: k for k, p in enumerate(rows)}; T0 = np.zeros((len(rows), len(cols))); dg = np.zeros(len(cols), int)
    for j, (a, b) in enumerate(cols):
        dg[j] = ri[(a, b)]
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)): T0[ri[(a + d[0], b + d[1])], j] = 1
    return np.array(cols), T0, dg, ri[(0, 0)]
def frac(args):
    M, w, th, dirn, E, u, nt = args; cols, T0, dg, o = setup(M); k2 = np.exp(-2 * gam * M - 2 * M ** .95); bad = 0; n1, n2 = cols[:, 0], cols[:, 1]
    j0 = int(np.where((n1 == 0) & (n2 == 0))[0][0])
    for t in (np.arange(nt) + .5) / nt:
        V = 2 * lam * np.cos(2 * np.pi * (th[0] + t * dirn[0] + n1 * w[0])) + 2 * lam * np.cos(2 * np.pi * (th[1] + t * dirn[1] + n2 * w[1])) + u * (n1 == n2)
        T = T0.copy(); T[dg, np.arange(len(dg))] = V - E; G = T.T @ T + k2 * np.eye(len(dg)); r = T[o]
        J = 1 - r @ np.linalg.solve(G, r); bad += J > np.exp(-2 * gam * M)
    return bad / nt
if __name__ == "__main__":
    jobs = []; lab = []
    for M in (4, 6, 8, 10, 12):
        for nm, w, th, d, E, u in (("indep, e1, E=0, U=0", (g, s2), (.1, .3), (1, 0), 0., 0.), ("indep, e2, E=0, U=0", (g, s2), (.1, .3), (0, 1), 0., 0.),
                                   ("indep, e1, E=0, U=.02 diag", (g, s2), (.1, .3), (1, 0), 0., .02), ("indep, e1, E=1.3, U=0", (g, s2), (.1, .3), (1, 0), 1.3, 0.),
                                   ("equal, e1, E=0, U=0", (g, g), (.1, .3), (1, 0), 0., 0.), ("equal, diagonal (1,1), th2=th1+1/2, E=0", (g, g), (.1, .6), (1, 1), 0., 0.),
                                   ("indep, diagonal (1,1), th2=th1+1/2, E=0", (g, s2), (.1, .6), (1, 1), 0., 0.)):
            jobs.append((M, w, th, d, E, u, 1500 if M < 10 else 600)); lab.append((M, nm))
    with Pool(6) as p: R = p.map(frac, jobs, chunksize=1)
    for (M, nm), r in zip(lab, R): print(f"M={M:3d} {nm:45s} bad fraction {r:.4f}   (e^-M^.5 = {np.exp(-M**.5):.3f})")
