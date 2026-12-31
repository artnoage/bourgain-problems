"""Attempts to refute Theorem 1.2: ||P_Lambda|| for structured and unstructured sets, k = 64 ... 512 (numerical evidence only)."""
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, math, sys, time
from multiprocessing import Pool
from pnorm import pnorm, x_of
def tau(j, k): return math.sqrt(k)*math.asin(math.sqrt(j/k))
def slow(k, h, q0=1):
    """gaps: the modulus grows by 1 whenever tau has grown by h (h windows), starting with q0 at the left end of the middle part"""
    T = math.pi/2*math.sqrt(k); S = []; j = 0; q = q0; nxt = T/2-3
    while j <= k:
        S.append(j)
        while tau(j, k) > nxt+h: nxt += h; q += 1
        j += q
    return S
def slow_phase(k, h, q=3):
    """fixed modulus q, the residue class moves by 1 every h windows"""
    return [j for j in range(k+1) if (j-int(math.floor(tau(j, k)/h))) % q == 0]
def fams(k):
    J = range(k+1); rng = np.random.default_rng(k); phi = (1+5**.5)/2; h = k//2
    sq = set(i*i for i in range(int(k**.5)+1))
    flips = set(int(round(float(x_of(t, k)))) for t in np.arange(.5, math.pi/2*k**.5, 1.0))
    return {
     "B1  0 mod 2 or 0 mod 3": [j for j in J if j % 2 == 0 or j % 3 == 0],
     "B2  0,1 mod 5": [j for j in J if j % 5 < 2],
     "B3  squares": sorted(sq),
     "B4  (0 mod 3) xor squares": sorted(set(range(0, k+1, 3)) ^ sq),
     "B5  (0 mod 2) xor one point per window": sorted(set(range(0, k+1, 2)) ^ flips),
     "U1  j <= k/2": list(range(h+1)),
     "U2  even left, odd right": [j for j in J if (j % 2 == 0) == (j <= h)],
     "U3  0 mod 2 left, 0 mod 3 right": [j for j in J if (j % 2 == 0 if j <= h else j % 3 == 0)],
     "U4  modulus grows by 1 each window": slow(k, 1.0),
     "U5  modulus grows by 1 each 2 windows": slow(k, 2.0),
     "U6  class mod 3 moves each window": slow_phase(k, 1.0),
     "U7  class mod 3 moves each 3 windows": slow_phase(k, 3.0),
     "U8  Beatty floor(n phi)": sorted(set(int(n*phi) for n in range(k+1)) & set(J)),
     "U9  Beatty floor(n sqrt 8)": sorted(set(int(n*8**.5) for n in range(k+1)) & set(J)),
     "U10 {j^2 phi} < 1/2": [j for j in J if (j*j*phi) % 1 < .5],
     "U11 random, density 1/2": [j for j in J if rng.random() < .5],
     "U12 random, density 1/6": [j for j in J if rng.random() < 1/6],
    }
def job(a):
    k, name, u = a; t0 = time.time(); l, h = pnorm(k, fams(k)[name], us=[u]); return k, name, u, l, h
if __name__ == "__main__":
    ks = [int(s) for s in sys.argv[1:]] or [64, 128, 256]
    jobs = []
    for k in ks:
        T = math.pi/2*math.sqrt(k)
        for name in fams(k):
            for d in (-2.0, -1.25, -.6, 0.0, .6, 1.25, 2.0): jobs.append((k, name, T/2+d))
    res = {}
    with Pool(8) as p:
        for k, name, u, l, h in p.imap_unordered(job, jobs, chunksize=1):
            r = res.setdefault((name, k), [0, 0, 0]); r[2] += 1
            if l > r[0]: r[0] = l
            r[1] = max(r[1], h)
    print("maximum over 7 points u within 2 windows of the middle:  lower-upper (grid)")
    for name in fams(ks[0]): print(f"{name:42s}", "  ".join(f"k={k}: {res[(name,k)][0]:.2f}-{res[(name,k)][1]:.2f}" for k in ks), flush=True)
