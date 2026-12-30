"""Lemma 9.5(a) in the degenerate direction for large L: local decay exponent of N(m) should tend to -1/4 (bound sharp), never slower."""
import numpy as np
from t2_blocks import cells
from t2_gain_util import refl, rot, DS
from scipy.sparse.linalg import eigsh, LinearOperator

def ring_cells(center, side, L, c0, r, fac):
    s = side/L
    g = (np.arange(L)+.5)*s-side/2
    out = []
    for i in range(L):
        x = center[0]+g[i]; y = center[1]+g
        d = abs(np.hypot(x-c0[0], y-c0[1])-r)
        k = np.nonzero(d <= fac*s)[0]
        if len(k): out.append(np.stack([np.full(len(k), x), y[k]], 1))
    return np.concatenate(out), s

x0 = np.array([0., 0.]); y0 = np.array([0.9, 0.35]); w = x0-y0
prev = None
for L in (64, 128, 256, 512, 1024, 2048):
    a = 2**-2; bp = 1/L; ap = a/L; b = bp/L; r = a; rp = 3.
    nu = rot(np.array([1., 0.]), 0.7); c0 = x0+r*nu
    nup = rot(refl(w)@nu, np.pi/2); c1 = y0+rp*nup
    Ac, _ = ring_cells(x0, a, L, c0, r, 1.0); Bc, _ = ring_cells(y0, bp, L, c1, rp, 1.0)
    q = 5; off, _ = cells((0, 0), ap, q); T = 3/(a*b); wgt = (ap/q)**2
    G = np.zeros((len(Bc), len(Bc)), complex)
    ch = max(1, 4000000//(q*q*len(Bc)))
    for s in range(0, len(Ac), ch):
        x = (Ac[s:s+ch][:, None, :]+off[None]).reshape(-1, 2)
        # subtract the phase at y0 to keep accuracy
        d2 = (x[:, None, 0]-Bc[None, :, 0])**2+(x[:, None, 1]-Bc[None, :, 1])**2
        e2 = ((x-y0)**2).sum(1)
        E = np.exp(1j*T*.5*np.log(d2/e2[:, None]))
        G += wgt*(E.conj().T@E)
    lam = np.linalg.eigvalsh(G)[-1]; n = np.sqrt(lam/a**2)
    bound = (ap/(a*a*DS(c0, r, y0)))**.25
    print(f"L={L:5d} #A'={len(Ac)} #B={len(Bc)} N={n:.4f} N/bound={n/bound:.3f}", "" if prev is None else f"local exponent {np.log2(n/prev):.3f}", flush=True)
    prev = n
