"""More precise repetition of the last triple of ks_check.py, n=6, x=3, y=6 (difference there: 2.6 standard errors), with new seeds."""
import re, sys
import numpy as np
from multiprocessing import Pool

src = open('ks_check.py').read().split('# exact Jacobian')[0]


def job(seed):
    g = {}
    exec(src, g)
    g['rng'] = np.random.default_rng(1000 + seed)
    l = g['left'](6, 3, 6, N=250000)[0]
    r = g['right'](6, 3, 6, N=20000000, chunks=10)[0]
    return l, r


if __name__ == '__main__':
    with Pool(6) as p:
        a = np.array(p.map(job, range(36), chunksize=1))
    m, s = a.mean(0), a.std(0, ddof=1) / np.sqrt(len(a))
    print(f"n=6 x=3 y=6, 9e6 matrices, 7.2e8 points: left {m[0]:.6f} +- {s[0]:.6f}   right {m[1]:.6f} +- {s[1]:.6f}   diff/sigma {(m[0]-m[1])/np.hypot(*s):+.2f}")
