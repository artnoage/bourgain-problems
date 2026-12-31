"""Corollary 3: v0 = cos 2 pi x + c cos 4 pi x + s sin 4 pi x (four critical points for c = 1/2).
Acceleration (slope of L(e,.)/2pi just above 0) for energies of the spectrum of lambda v0,
as a function of e/lambda; compare with the number of zeros of v0-E'."""
import numpy as np
from lyap import lyap, box_spectrum, GOLD

def study(lam, c, s, w=GOLD, npts=60, n=40000):
    v0 = lambda z: np.cos(2*np.pi*z) + c*np.cos(4*np.pi*z) + s*np.sin(4*np.pi*z)
    v = lambda z: lam*v0(z)
    x = np.linspace(0, 1, 200001)
    f = np.real(v0(x+0j))
    d = np.diff(f)
    crit = [(x[i+1], f[i+1]) for i in range(len(d)-1) if d[i]*d[i+1] < 0]
    print(f"lambda={lam} c={c} s={s}: max {f.max():.4f} min {f.min():.4f}; critical (x,v0):",
          [(round(a, 4), round(b, 4)) for a, b in crit])
    E, V, cc, edge = box_spectrum(v, w=w, N=1500)
    E = E[edge < 1e-12]
    e = E[np.unique(np.linspace(0, E.size-1, npts).astype(int))]
    ys = np.array([0.0, 0.0005, 0.001, 0.002, 0.004, 0.02, 0.05])
    L = np.array([lyap(v, e, y, w=w, n=n, nph=32)[0] for y in ys])
    sl = np.diff(L, axis=0)/(2*np.pi*np.diff(ys)[:, None])
    print("   e/lambda   zeros   L(e)     slopes/(2pi) on the successive y-intervals", list(ys))
    for j in range(e.size):
        g = f - e[j]/lam
        nz = int((g[:-1]*g[1:] < 0).sum())
        print("   %8.4f   %d   %.4f   " % (e[j]/lam, nz, L[0, j]) + " ".join("%6.3f" % t for t in sl[:, j]))

study(8.0, 0.5, 0.0)
study(20.0, 0.5, 0.3)
