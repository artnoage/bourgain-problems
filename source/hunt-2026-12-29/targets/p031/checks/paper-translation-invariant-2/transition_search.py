"""
Search for a counterexample to Theorem 1.2(a): Lambda = even numbers left of the middle part, odd numbers right of it; in the middle part (2 windows to each
side of k/2) Lambda is free and is optimised by local search (single flips and swaps of neighbours) to make ||P_Lambda|| small.
Theorem 1.2(a) says that the minimum must tend to infinity with k.  Numerical evidence only (local minima, grids).
"""
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, math, sys, time
from multiprocessing import Pool
import pnorm as P
def ev(a):
    k, bits = a; A, B, PF = P.grids(k, .4, .6); T = math.pi/2*math.sqrt(k); ind = np.array(bits, float); best = 0
    for d in np.arange(-2.4, 2.41, .6):
        c = ind*P.Phi_mat(k, np.array([T/2+d]))[0]; y, l, h = P.solve_u(k, c, A, B, PF, tmax=4e3); best = max(best, h)
    return best
def start(k, mode):
    h = k//2; b = [(j % 2 == 0) if j <= h else (j % 2 == 1) for j in range(k+1)]
    w = 1.5*math.sqrt(k)
    if mode == 1: b = [bool(b[j] or abs(j-h) < w/3) for j in range(k+1)]
    if mode == 2: b = [bool(b[j] and abs(j-h) > w/3) for j in range(k+1)]
    return tuple(int(x) for x in b)
if __name__ == "__main__":
    with Pool(8) as pool:
        for k in [int(s) for s in sys.argv[1:]]:
            t0 = time.time(); free = [j for j in range(k+1) if abs(j-k/2) <= 2*math.sqrt(k)]; out = []
            for mode in range(3):
                b = start(k, mode); v = ev((k, b)); v0 = v
                for it in range(60):
                    C = []
                    for j in free:
                        c = list(b); c[j] ^= 1; C.append(tuple(c))
                        if j+1 in free and b[j] != b[j+1]: c = list(b); c[j], c[j+1] = c[j+1], c[j]; C.append(tuple(c))
                    vals = pool.map(ev, [(k, c) for c in C], chunksize=2); i = int(np.argmin(vals))
                    if vals[i] > v-1e-3: break
                    b, v = C[i], vals[i]
                out.append((v, v0, b))
            v, v0, b = min(out); l, h = P.pnorm(k, [j for j in range(k+1) if b[j]], step=.5)
            print(f"k={k}: abrupt change {out[0][1]:.3f}; best transition found {l:.3f}-{h:.3f} (all u)  middle part: {''.join(str(b[j]) for j in free)}  [{time.time()-t0:.0f} s]", flush=True)
