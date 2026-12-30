"""The attack n3 on Theorem 6.3, repeated with the admissible design of n7 and n9 (q = 3, nu = 0.8, a = -0.2, u = -0.4: max|v0-E| = 3.93 < 4).
Controls: the same exteriors with a set F without gaps, and with gaps of the fixed relative size 0.3 (c0 is then not a density point)."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, time, numpy as np
from multiprocessing import Pool
import n3_cell_attack as n3
from cell import Cell

def gapset(kind, seed=1, Nmax=60):
    if kind == 'none': return np.array([-1.0]), np.array([1.0])
    r = np.random.default_rng(seed); g = []
    for n in range(1, Nmax + 1):
        for side in (-1, 1):
            rel = 1.0 / (n + 2) if kind == '1/(n+2)' else 0.3
            lo, hi = 2.0 ** (-n), 2.0 ** (-n + 1); w = rel * (hi - lo); a = lo + r.random() * (hi - lo - w)
            g.append((a, a + w) if side > 0 else (-a - w, -a))
    g.sort(); return np.array([-1.0] + [x[1] for x in g]), np.array([x[0] for x in g] + [1.0])

def job(arg):
    kind, L, mode, seed, M, it = arg
    n3.GA, n3.GB = gapset(kind)
    return arg, n3.job((L, 0.8, -0.2, -0.4, 3, seed, mode, M, it))

if __name__ == '__main__':
    c = Cell(L=10, k=3, nu=0.8, a=-0.2, u=-0.4)
    print('design: max|v0-E| = %.3f, c0-E = %.3f' % (max(abs(np.r_[c.v0o, c.v0z] - c.E)), c.c0 - c.E), flush=True)
    jobs = []
    for L in (10, 14, 18, 22):
        for kind in ('1/(n+2)', 'none', '0.3'):
            for mode in ('zero', 'abs', 'coe', 'corner') + (('opt', 'optcorner') if kind == '1/(n+2)' and L < 22 else ()):
                for seed in ((0, 1) if mode in ('coe', 'corner', 'opt', 'optcorner') else (0,)):
                    jobs.append((kind, L, mode, seed, 2000 if L < 18 else 1200, 40 if L < 18 else 25))
    t0 = time.time()
    with Pool(8) as P:
        for arg, r in P.imap(job, jobs):
            b = r[6]
            print('L=%2d eps=%.1e gaps %-8s %-10s seed %d : train %.4f test %.4f  weight of |X|>eps^-1/2: %.4f  median|X| %.1f  (%.0fs)' % (arg[1], r[4], arg[0], arg[2], arg[3], b[0], b[1], b[2], b[3], time.time() - t0), flush=True)
