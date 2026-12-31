"""
The same for large k: N(Lambda) = norm of the orthogonal projection of C(bd B_2) onto E_Lambda,  ||P_Lambda|| <= N <= 2 ||P_Lambda||.
N = sup_u  (k+1)/k * int_0^k || sum_{j in Lambda} B_j Phi(j,u) Phi(j,v) e^{ijt} ||_{L^1(dt/2pi)} dv,  B_j = binom(k,j)(j/k)^j((k-j)/k)^(k-j).
The supremum is sampled at points u near the middle.  Numerical evidence only.
"""
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, math, sys
from multiprocessing import Pool
from scipy.special import gammaln, xlogy
from sec8_basis import logPhi, tau
def logB(j, k): j = np.asarray(j, float); return gammaln(k+1)-gammaln(j+1)-gammaln(k-j+1)+xlogy(j, j/k)+xlogy(k-j, (k-j)/k)
def N_at(k, tu, member, dv=.05, W=6.5):
    T = math.pi/2*math.sqrt(k); x = lambda t: k*math.sin(min(T, max(0, t))/math.sqrt(k))**2
    j = np.arange(math.ceil(x(tu-W)), math.floor(x(tu+W))+1); j = j[member(j)]
    if len(j) == 0: return 0.0
    a = logB(j, k)+logPhi(j, x(tu), k); L = 1 << int(math.ceil(math.log2(4*(j[-1]-j[0]+2)))); tot = 0
    for tv in np.arange(max(dv/2, tu-W-3), min(T, tu+W+3), dv):
        v = x(tv); c = np.zeros(L); c[j-j[0]] = np.exp(a+logPhi(j, v, k)); om = math.sqrt(k)*math.sin(2*tv/math.sqrt(k))
        tot += np.abs(np.fft.fft(c)).mean()*om*dv
    return (k+1)/k*tot
def slow_table(k, h):
    """modulus grows by 1 every h windows, from 1, over 12 windows on each side of the middle"""
    T = math.pi/2*math.sqrt(k); x = lambda t: k*math.sin(min(T, max(0, t))/math.sqrt(k))**2
    lo = max(0, T/2-12); j = int(x(lo)); S = []; q = 1; nx = lo+h
    while j <= min(k, x(T/2+12)):
        while tau(j, k) > nx: q += 1; nx += h
        S.append(j); j += q
    m = np.zeros(k+2, bool); m[S] = True; return m
def members(k):
    phi = (1+5**.5)/2; h = k//2; sl = slow_table(k, 1.0); sq = lambda j: np.floor(np.sqrt(j)+1e-9)**2 == j
    return {
     "B  0 mod 2 or 0 mod 3": lambda j: (j % 2 == 0) | (j % 3 == 0),
     "B  (0 mod 3) xor squares": lambda j: (j % 3 == 0) ^ sq(j),
     "B  (0 mod 2) xor one point per window": lambda j: (j % 2 == 0) ^ (np.floor(tau(j, k)) != np.floor(tau(np.maximum(j-1, 0), k))),
     "U  j <= k/2": lambda j: j <= h,
     "U  even left, odd right": lambda j: (j % 2 == 0) == (j <= h),
     "U  modulus grows by 1 each window": lambda j: sl[j],
     "U  class mod 3 moves each window": lambda j: (j-np.floor(tau(j, k))) % 3 == 0,
     "U  Beatty floor(n phi)": lambda j: np.floor(np.ceil(j/phi)*phi) == j,
     "U  pseudo-random set made from j^2": lambda j: ((j.astype(np.int64)**2 % 10**9)*(phi % 1) % 1) < .5,
    }
def job(a): k, name, d = a; return k, name, N_at(k, math.pi/4*math.sqrt(k)+d, members(k)[name])
if __name__ == "__main__":
    ks = [int(float(s)) for s in sys.argv[1:]]
    assert abs(N_at(400, math.pi/4*20, lambda j: j >= 0)-2*401/402) < 1e-3
    jobs = [(k, n, d) for k in ks for n in members(ks[0]) for d in (-1.5, -.75, 0, .75, 1.5)]
    with Pool(6) as p: R = p.map(job, jobs, chunksize=1)
    res = {}
    for k, n, v in R: res[n, k] = max(res.get((n, k), 0), v)
    print("N(Lambda), maximum over 5 points u near the middle;  k =", ks)
    for n in members(ks[0]): print(f"{n:42s}", "  ".join(f"{res[n, k]:.2f}" for k in ks))
