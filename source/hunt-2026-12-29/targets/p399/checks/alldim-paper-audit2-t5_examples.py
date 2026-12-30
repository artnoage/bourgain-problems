"""T5: the required examples. e = exponent of the norm of E: L2(S')->L2(S), kernel |x-y|^{2i/h} chi(|x-y|);
total exponent for tubes of width h: -d/2 + (codim S + codim S')/2 + e.   [numerical evidence only]"""
import numpy as np
from scipy.special import eval_legendre
def smooth(t, lo, hi):  # smooth cut-off: 0 for t<lo, 1 for t>hi
    s = np.clip((t-lo)/(hi-lo), 0, 1); return s*s*s*(10-15*s+6*s*s)
def norm(M):  # largest singular value via power iteration
    v = np.random.default_rng(0).normal(size=M.shape[1])+0j
    for _ in range(60):
        w = M@v; v = M.conj().T@w; n = np.linalg.norm(v); v /= n
    return np.sqrt(n)
def fit(hs, ns):
    return np.polyfit(np.log(hs), np.log(ns), 1)[0], np.log(ns[-1]/ns[-2])/np.log(hs[-1]/hs[-2])
hs = [2.0**-k for k in range(4, 12)]
def curves(P, Q, name, d, cod):
    ns = []
    for h in hs:
        n = int(12/h)+64
        t = (np.arange(n)+.5)/n*2*np.pi; X, Y = P(t), Q(t)
        D = np.sqrt(((X[:, None, :]-Y[None, :, :])**2).sum(2)); w = 2*np.pi/n
        ns.append(norm(np.exp(2j/h*np.log(np.maximum(D, 1e-9)))*smooth(D, .3, .6)*w))
    e, el = fit(hs, ns)
    print(f"{name:42s} e = {e:.3f} (last pair {el:.3f})  total exponent {-d/2+cod/2+e:.3f} (last {-d/2+cod/2+el:.3f})", flush=True)
import sys
hs_save = hs
hs = [2.0**-k for k in range(4, 9)]
circ = lambda t: np.stack([np.cos(t), np.sin(t)], 1)
curves(circ, circ, "(1) one circle, d=2 (Fuchsian)", 2, 2)
R = 1.0; c = np.sqrt(1+R*R)
curves(circ, lambda t: np.stack([c+R*np.cos(t), R*np.sin(t)], 1), "(4) two orthogonal circles, d=2", 2, 2)
circ3 = lambda t: np.stack([np.cos(t), np.sin(t), 0*t], 1)
curves(circ3, lambda t: np.stack([c+R*np.cos(t), 0*t, R*np.sin(t)], 1), "(3) linked circles, |x-y| = f(x)g(y), d=3", 3, 4)
curves(circ3, lambda t: np.stack([1.6+R*np.cos(t), 0*t, R*np.sin(t)], 1), "(3') linked circles, not in special position", 3, 4)
# (2) S^2 in R^3: Funk-Hecke eigenvalues
ns = []; hh = [2.0**-k for k in range(4, 12)]
for h in hh:
    n = int(40/h)+400
    x, w = np.polynomial.legendre.leggauss(min(n, 6000)) if n <= 6000 else np.polynomial.legendre.leggauss(6000)
    D = np.sqrt(2-2*x); f = np.exp(2j/h*np.log(np.maximum(D, 1e-9)))*smooth(D, .3, .6)
    # Legendre recursion
    p0, p1 = np.ones_like(x), x.copy(); best = max(abs((w*f).sum()), abs((w*f*x).sum()))
    for l in range(1, int(6/h)):
        p0, p1 = p1, ((2*l+1)*x*p1-l*p0)/(l+1); best = max(best, abs((w*f*p1).sum()))
    ns.append(2*np.pi*best)
e, el = fit(hh, ns); print(f"{'(2) one 2-sphere, d=3':42s} e = {e:.3f} (last pair {el:.3f})  total exponent {-1.5+1+e:.3f} (last {-1.5+1+el:.3f})", flush=True)
# (4b) two orthogonal 2-spheres in R^3: see t5b_orth_spheres.py (low-memory version)
