"""
Experiment F.  Windows at energies inside gaps.  For e in a gap, zeros of the cluster function are at Re theta_s(e) +- i l(e)/2pi, so
max_x loss_{W_0}(x,e) should be about  log(2 pi/l(e)) + O(1)  (one zero, n0=1) or  2 log(2 pi/l(e)) + O(1) (two zeros, n0=2, resonant site inside the window),
and the maximum must sit at Re theta_s(e) + k omega with |k| small.
"""
import numpy as np, sys
sys.path.insert(0, '.')
from expA import *
lam, eps, phi = 2.0, 0.15, 0.9
q, p = F[15], F[14]; nth = 24
evs = []
for j in range(nth):
    th = (j+0.5)/nth/q
    H = np.diag(v(th+np.arange(q)*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1; evs.append(np.linalg.eigvalsh(H))
evs = np.array(evs); lo, hi = evs.min(0), evs.max(0); gaps = lo[1:]-hi[:-1]
def loss(e, m, xs, L):
    a = np.ones_like(xs); b = np.zeros_like(xs); c = np.zeros_like(xs); d = np.ones_like(xs); lg = np.zeros_like(xs)
    for k in range(-m, m+1):
        T = e-v(xs+k*om); a, c = T*a-c, a; b, d = T*b-d, b
        s = np.maximum(np.maximum(abs(a), abs(b)), np.maximum(abs(c), abs(d))); a, b, c, d = a/s, b/s, c/s, d/s; lg += np.log(s)
    fro = a*a+b*b+c*c+d*d; det = np.exp(-2*lg); nrm = np.sqrt((fro+np.sqrt(np.maximum(fro**2-4*det**2, 0)))/2)
    return (2*m+1)*L-(lg+np.log(nrm))
dist = lambda t: np.minimum(t % 1, 1-t % 1)
Eg = np.linspace(ev0 := lo[0]-0.2, hi[-1]+0.2, 6001); w, _ = W(Eg, 0.1, nx=512); aa = np.unwrap(w.imag)/tp
aa = aa-np.round(aa[0]-0)  # normalisation as in expA: c_+ = c_- = 0
m = 20
print(" label k  gap length   l(e)/2pi    log(2pi/l)   max loss (m=20)   |x_max-(+-)(N-1)/2-a-j om| (best j)")
idx = np.where(gaps > 3e-6)[0]; idx = idx[np.argsort(-gaps[idx])]
for i in idx[[0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]]:
    e = (hi[i]+lo[i+1])/2; NN = (i+1)/q
    k = min(range(-60, 61), key=lambda k: dist(np.array(NN-k*om)))
    L = lyap(e, 0.0, n=400, nx=600); l = L-(lyap(e, 0.1, n=300, nx=400)-tp*0.1)
    xs = np.linspace(0, 1, 40001)[:-1]; ls = loss(e, m, xs, L); x0 = xs[ls.argmax()]
    for r in (1e-4, 1e-6, 1e-8):
        xx = x0+np.linspace(-r, r, 2001); lx = loss(e, m, xx, L); x0 = xx[lx.argmax()]
    a = np.interp(e, Eg, aa)
    cand = [(float(dist(np.array(x0-s*(NN-1)/2-a-j*om))), s, j) for s in (1, -1) for j in range(-25, 26)]; bestc = min(cand)
    print("%6d   %.3e   %.3e   %8.2f     %8.2f          %.1e  (type %+d, j=%d)" % (k, gaps[i], l/tp, np.log(tp/l) if l > 0 else np.nan, lx.max(), bestc[0], bestc[1], bestc[2]))
