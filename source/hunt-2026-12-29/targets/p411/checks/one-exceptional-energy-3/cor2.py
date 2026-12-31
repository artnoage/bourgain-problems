"""Corollary 2: v = 2a cos/(1-b cos). For energies of the spectrum (box eigenvalues with
eigenvectors away from the edges) compare L(e) with the bound of 10.3, and compute the slope of L(e,.)."""
import sys
import numpy as np
from lyap import lyap, box_spectrum, GOLD

def run(a, b, w, n=20000):
    v = lambda z: 2*a*np.cos(2*np.pi*z)/(1-b*np.cos(2*np.pi*z))
    y0 = np.arccosh(1/abs(b))/(2*np.pi)
    E, V, c, edge = box_spectrum(v, w=w, N=900)
    ok = edge < 1e-12
    E = E[ok]
    idx = np.unique(np.linspace(0, E.size-1, 25).astype(int))
    e = E[idx]
    y1 = min(0.02, y0/5)
    L0, s0 = lyap(v, e, 0.0, w=w, n=n)
    L1, s1 = lyap(v, e, y1, w=w, n=n)
    L2, s2 = lyap(v, e, 2*y1, w=w, n=n)
    cc = b*e + 2*a
    bound = np.log((abs(cc) + np.sqrt(np.maximum(cc**2-4*b*b, 0)))/(2+2*np.sqrt(1-b*b)))
    print(f"a={a} b={b} threshold={(1-b*b)/(1-2*abs(b)):.4f} y0={y0:.4f}  min|c|={abs(cc).min():.4f}")
    print("   max |L-bound| over energies with |c|>2: %.2e" % np.max(np.abs(L0-bound)[abs(cc) > 2.05]) if (abs(cc) > 2.05).any() else "   none")
    print("   slopes/(2pi) in (0,y1): min %.4f max %.4f ; in (y1,2y1): min %.4f max %.4f" % (
        ((L1-L0)/(2*np.pi*y1)).min(), ((L1-L0)/(2*np.pi*y1)).max(),
        ((L2-L1)/(2*np.pi*y1)).min(), ((L2-L1)/(2*np.pi*y1)).max()))
    print("   min L on spectrum %.4f, statistical error %.1e" % (L0.min(), s0.max()))
    return e, L0, bound, cc

for a, b in [(1.9, 0.25), (4.3, 0.4), (-4.3, 0.4), (2.0, -0.25), (30.0, 0.45), (1.3, 0.25), (2.0, 0.6)]:
    e, L0, bd, cc = run(a, b, GOLD)
    if (a, b) in [(1.3, 0.25), (2.0, 0.6)]:
        for x in zip(e, L0, bd, abs(cc)):
            print("      e=%.4f L=%.5f bound=%.5f |c|=%.3f" % x)
