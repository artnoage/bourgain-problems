"""Controls for n3_cell_attack.py: the same attack with (i) a set F without gaps, (ii) gaps 1/(n+2) at every dyadic scale, (iii) gaps of FIXED relative size 0.3 at
every scale (then c0 is not a density point, (6.2) fails and the ratio must NOT tend to 0; this shows that the attack can detect a failure)."""
import numpy as np, sys, time
from multiprocessing import Pool
import n3_cell_attack as n3
from cell import Cell

def gaps(gfun, seed=1, Nmax=60):
    r = np.random.default_rng(seed); g = []
    for n in range(1, Nmax + 1):
        for side in (-1, 1):
            rel = gfun(n); lo, hi = 2.0 ** (-n), 2.0 ** (-n + 1); w = rel * (hi - lo)
            a = lo + r.random() * (hi - lo - w)
            if rel > 0: g.append((a, a + w) if side > 0 else (-a - w, -a))
    g.sort()
    return np.array([-1.0] + [x[1] for x in g]), np.array([x[0] for x in g] + [1.0])

G = {'none': lambda n: 0.0, '1/(n+2)': lambda n: 1 / (n + 2), '0.3': lambda n: 0.3}

def job(a):
    name, L, mode, seed, args = a
    n3.GA, n3.GB = gaps(G[name])
    return name, L, mode, seed, n3.job(args)

if __name__ == '__main__':
    nu = 1.0; k = 3; cand = []
    for a in np.linspace(-3.3, 3.7, 36):
        for u in (-0.5, -0.2, 0.0, 0.2, 0.5):
            try: c = Cell(L=8, k=k, nu=nu, a=a, u=u)
            except Exception: continue
            dev = max(abs(np.r_[c.v0o, c.v0z] - c.E))
            if dev < 4.6 and abs(c.c0 - c.E) > 0.4: cand.append((c.nrm, a, u))
    cand.sort(); _, a, u = cand[0]
    jobs = [(name, L, mode, seed, (L, nu, a, u, k, seed, mode, 500, 0)) for L in (10, 14) for name in G for mode in ('zero', 'abs', 'coe', 'corner') for seed in ((0, 1) if mode in ('coe', 'corner') else (0,))]
    t0 = time.time()
    with Pool(8) as P:
        for name, L, mode, seed, r in P.imap(job, jobs):
            b = r[6]
            print('L=%2d gaps %-8s %-7s seed %d: test ratio %.4f  median|X| %.1f  (%.0fs)' % (L, name, mode, seed, b[1], b[3], time.time() - t0), flush=True)
