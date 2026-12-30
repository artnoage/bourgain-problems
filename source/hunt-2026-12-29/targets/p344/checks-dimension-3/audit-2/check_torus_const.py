"""Constant coefficients on the full (2N+1)x(2N+1) lattice, regular grid (replaces the noisy rows N >= 128 of
check_torus_extremals.py, which used a random sample in t).

F(x,t) = D(x1,t) D(x2,t), D(x,t) = sum_{|k|<=N} e(kx + k^2 t).   Normalised: ||a||_2 = 1, i.e. f = F/(2N+1).
Prints  int |f|^p  and  the level-set quantity  alpha^4 |{|f|>alpha}|  for dyadic alpha.
Grid: nt = 16 N^2 values of t (|F|^4 has t-frequencies <= 4N^2), nx >= 4(2N+1) values of x.
Numerical evidence only.
"""
import sys
from multiprocessing import Pool

import numpy as np

PS = (3.0, 3.5, 3.8, 4.0)


def work(arg):
    N, s, e, nt, nx = arg
    k = np.arange(-N, N + 1)
    tt = (np.arange(s, e) + 0.5) / nt
    c = np.exp(2j * np.pi * ((np.outer(tt, k.astype(float)**2)) % 1.0))
    buf = np.zeros((len(tt), nx), complex)
    buf[:, k % nx] = c
    D = np.abs(np.fft.ifft(buf, axis=1) * nx) / np.sqrt(2 * N + 1)
    mom = [float((((D**p).mean(1))**2).sum()) for p in PS]
    # level sets of the tensor product through histograms of log2 D (1/8-octave bins)
    J = int(np.ceil(np.log2(2 * N + 1))) + 1
    lev = np.zeros(J)
    L = np.log2(np.maximum(D, 1e-9))
    b = np.clip(np.floor(L * 16).astype(int) + 512, 0, 1023)
    for r in range(len(tt)):
        h = np.bincount(b[r], minlength=1024) / nx
        tail = np.concatenate([np.cumsum(h[::-1])[::-1], [0.0]])      # tail[j] = |{bin >= j}|
        for a in range(J):
            # log2 D1 + log2 D2 > a, resolved to 1/16 octave (midpoint convention)
            j = np.clip(a * 16 + 1024 - np.arange(1024), 0, 1024)
            lev[a] += float((h * tail[j]).sum())
    return mom, lev


def main():
    print("   N   " + "   ".join(f"p={p}" for p in PS) + "     alpha^4|{|f|>alpha}| for alpha = 1,2,4,...")
    for N in [int(v) for v in sys.argv[1:]] or [4, 8, 16, 32, 64, 128, 256]:
        nt = 16 * N * N
        nx = int(2**np.ceil(np.log2(4 * (2 * N + 1))))
        half = nt // 2                                       # D(x,-t) = conj D(-x,t)
        step = max(64, min(512, half // 64))
        jobs = [(N, s, min(s + step, half), nt, nx) for s in range(0, half, step)]
        mom = np.zeros(len(PS))
        lev = 0
        with Pool(8) as P:
            for m, l in P.imap_unordered(work, jobs):
                mom += np.array(m)
                lev = lev + l
        mom /= half
        lev = lev / half
        al = 2.0**np.arange(len(lev))
        print(f"{N:5d}  " + "  ".join(f"{v:7.4f}" for v in mom) + "     " + " ".join(f"{v:6.3f}" for v in lev * al**4), flush=True)


main()
