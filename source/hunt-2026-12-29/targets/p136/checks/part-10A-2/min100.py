"""|I| = 100: smallest eigenvalue of -D^2H^* near the minimizer that was found for N = 2, now for N = 4, 8, 12 (n = 128 nodes)."""
import numpy as np, fg_np
from scipy.optimize import minimize
def low(v, N):
    I = np.full(N, 1e-7); m = min(len(v), N); I[:m] = np.maximum(np.abs(v[:m]), 1e-7); I *= 100/np.linalg.norm(I)
    g = fg_np.path(I, n=96, steps=7).quant(); return np.linalg.eigvalsh(-(g.Hess+g.Hess.T)/2)[0], I
for N in (2, 4, 8):
    best = None
    for st in ([94.7, 32.0, 1.0, 0.5], [90.0, 40.0, 10.0, 5.0], [99.0, 5.0, 5.0, 5.0]):
        st = np.array(st[:min(N, 4)])
        r = minimize(lambda v: low(v, N)[0], st, method="Nelder-Mead", options=dict(maxfev=40 if N == 8 else 90, xatol=0.05, fatol=1e-6, initial_simplex=np.vstack([st]+[st+8*e for e in np.eye(len(st))])))
        if best is None or r.fun < best[0]: best = (r.fun, low(r.x, N)[1])
    print("N=%d  smallest eigenvalue found %.5f at I=%s" % (N, best[0], np.round(best[1], 3)), flush=True)
