"""
||P_Lambda|| on H_k (numerical evidence only).  By (5.2) and torus invariance
   ||P_Lambda|| = sup_{u} max { sum_{j in Lambda} y_j Phi(j,u) : |sum_j y_j Phi(j,v) e^{ijt}| <= 1 for all v, t },   y real (no restriction).
For fixed u: barrier Newton method on a grid (v,t).  upper = optimum on the grid + duality gap (upper bound for this u),
lower = value / (maximum of |f_v(t)| on a finer grid).  Then maximum over a grid of points u.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np, math, scipy.linalg as sl
from functools import lru_cache
def x_of(tau, k): return k*np.sin(np.asarray(tau, float)/math.sqrt(k))**2
def Phi_mat(k, taus):
    j = np.arange(k+1.0); u = x_of(taus, k)[:, None]
    with np.errstate(divide='ignore', invalid='ignore'):
        a = np.where(j > 0, j/2*(np.log(u)-np.log(np.maximum(j, 1))), 0.0)
        b = np.where(j < k, (k-j)/2*(np.log(k-u)-np.log(np.maximum(k-j, 1))), 0.0)
    return np.exp(a+b)
@lru_cache(maxsize=4)
def grids(k, dv=.3, ct=.45):
    T = math.pi/2*math.sqrt(k); n = max(8, int(round(T/dv))); tv = (np.arange(n)+.5)*T/n
    P = Phi_mat(k, tv); j = np.arange(k+1.0); R, I = [], []
    for a, t0 in enumerate(tv):
        w = max(1.0, math.sqrt(k)*math.sin(2*t0/math.sqrt(k))); m = max(12, int(math.pi*w/ct))
        t = np.pi*np.arange(m+1)/m; ph = np.outer(t, j-round(float(x_of(t0, k))))
        R.append(P[a]*np.cos(ph)); I.append(P[a]*np.sin(ph))
    nf = max(16, int(round(T/.1))); tf = (np.arange(nf)+.5)*T/nf
    return np.vstack(R), np.vstack(I), Phi_mat(k, tf)
def supnorm(y, PF, L=None):
    n = len(y); L = L or 1 << max(10, int(math.ceil(math.log2(6*n))))
    return max(np.abs(np.fft.fft(B*y, L, axis=1)).max() for B in np.array_split(PF, max(1, len(PF)//64)))
def solve_u(k, c, A, B, PF, tmax=3e6, y0=None):
    m, n = A.shape; y = np.zeros(n); t = 20.0
    def st(y): zr, zi = A@y, B@y; return zr, zi, 1-zr*zr-zi*zi
    while True:
        for it in range(40):
            zr, zi, s = st(y); G = zr[:, None]*A+zi[:, None]*B
            g = -t*c+2*(G.T@(1/s)); r = np.sqrt(2/s)[:, None]; q = (2/s)[:, None]
            A1, B1, G1 = r*A, r*B, q*G
            H = A1.T@A1+B1.T@B1+G1.T@G1; H[np.diag_indices(n)] += 1e-9*np.trace(H)/n
            d = -sl.cho_solve(sl.cho_factor(H, lower=True, check_finite=False), g, check_finite=False); dec = -g@d
            if dec < 1e-3: break
            a = 1.0; f0 = -t*(c@y)-np.log(s).sum()
            while True:
                yn = y+a*d; sn = st(yn)[2]
                if sn.min() > 0 and -t*(c@yn)-np.log(sn).sum() <= f0-.1*a*dec: break
                a *= .5
                if a < 1e-9: break
            y = yn if a >= 1e-9 else y
            if a < 1e-9: break
        if t >= tmax: break
        t *= 12
    val = c@y; z = np.sqrt(np.maximum(1-st(y)[2], 0)); s = st(y)[2]
    gap = float((2*z*(1-z)/(t*s)).sum())
    return y, val/supnorm(y, PF), val+gap
def pnorm(k, Lam, us=None, step=.5, sym=False, verbose=False, full=False):
    A, B, PF = grids(k); T = math.pi/2*math.sqrt(k); ind = np.zeros(k+1); ind[np.asarray(sorted(Lam), int)] = 1
    if us is None:
        n = max(3, int(round(T/step))); us = (np.arange(n)+.5)*T/n
        if sym: us = us[us <= T/2+1e-9]
    lo = up = 0; best = None; prof = []
    for tu in us:
        c = ind*Phi_mat(k, np.array([tu]))[0]
        if c.max() < 1e-6: continue
        y, l, h = solve_u(k, c, A, B, PF); prof.append((round(float(tu), 2), round(l, 3), round(h, 3)))
        if l > lo: lo, best = l, (float(tu), y)
        up = max(up, h)
        if verbose: print(tu, l, h, flush=True)
    return (lo, up, best, prof) if full else (lo, up)
if __name__ == "__main__":
    import time
    for k in (16, 64, 128):
        t0 = time.time(); g = grids(k); print(k, g[0].shape, "full set:", pnorm(k, range(k+1), us=[math.pi/4*math.sqrt(k)]), f"{time.time()-t0:.1f}s", flush=True)
        t0 = time.time(); print("   evens:", pnorm(k, range(0, k+1, 2), us=[math.pi/4*math.sqrt(k)]), f"{time.time()-t0:.1f}s", flush=True)
        t0 = time.time(); print("   j<=k/2:", pnorm(k, range(0, k//2+1), us=[math.pi/4*math.sqrt(k)]), f"{time.time()-t0:.1f}s", flush=True)
