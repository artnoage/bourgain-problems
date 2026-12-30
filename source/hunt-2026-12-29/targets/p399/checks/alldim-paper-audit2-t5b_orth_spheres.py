"""(4b) two orthogonal unit 2-spheres in R^3 (centres at distance sqrt 2 on the x1-axis), azimuthal Fourier decomposition, low memory."""
import numpy as np
from numpy.linalg import norm as nn
def smooth(t, lo, hi):
    s = np.clip((t-lo)/(hi-lo), 0, 1); return s*s*s*(10-15*s+6*s*s)
def opnorm(M):
    v = np.random.default_rng(0).normal(size=M.shape[1]).astype(complex); n = 0
    for _ in range(40):
        w = M@v; v = M.conj().T@w; n = nn(v); v /= n
    return np.sqrt(n)
c = np.sqrt(2.); hs, ns = [], []
for k in range(3, 8):
    h = 2.0**-k; n = int(5/h)+40; m = 2*(int(4/h)+24)
    th = (np.arange(n)+.5)/n*np.pi; ph = np.arange(m)/m*2*np.pi
    x1, xr, y1, yr = np.cos(th), np.sin(th), c+np.cos(th), np.sin(th)
    wt = np.sqrt(np.sin(th)*np.pi/n)
    F = np.empty((m//2, n, n), np.complex64)
    for i in range(n):
        D2 = ((x1[i]-y1)**2+xr[i]**2+yr**2)[:, None]-2*xr[i]*yr[:, None]*np.cos(ph)[None]
        D = np.sqrt(np.maximum(D2, 1e-18))
        F[:, i, :] = (np.fft.fft(np.exp(2j/h*np.log(D))*smooth(D, .3, .6), axis=1)[:, :m//2]*(2*np.pi/m)).T
    best = 0
    for q in range(m//2):
        M = wt[:, None]*F[q]*wt[None]
        fr = nn(M)
        if fr > best: best = max(best, opnorm(M))
    hs.append(h); ns.append(best)
    print(f"h=2^-{k} n={n} m={m} ||E||={best:.4f}", "" if len(ns) < 2 else f"local e={np.log(ns[-1]/ns[-2])/np.log(hs[-1]/hs[-2]):.3f}  total={-0.5+np.log(ns[-1]/ns[-2])/np.log(hs[-1]/hs[-2]):.3f}", flush=True)
