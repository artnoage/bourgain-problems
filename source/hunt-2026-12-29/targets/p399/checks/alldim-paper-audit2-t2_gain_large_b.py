"""Lemma 9.5(a) with rho = 4 and Lemma 9.5(b) with rho = 1, 4, degenerate direction, large L (thin masks: distance <= side)."""
import numpy as np
from t2_blocks import cells
from t2_gain_util import refl, rot, DS
from t2_gain_large_util import ring_cells
x0 = np.array([0., 0.]); y0 = np.array([0.9, 0.35]); w = x0-y0
def run(case, rho, L, q=5):
    if case == 'a': a, bp = 2**-2, 1/L; r, rp = rho*a, 3.
    else: a, bp = 1/L, 2**-2; r, rp = 3., rho*bp
    ap, b = a/L, bp/L
    nu = rot(np.array([1., 0.]), 0.7); c0 = x0+r*nu; nup = rot(refl(w)@nu, np.pi/2); c1 = y0+rp*nup
    Ac, _ = ring_cells(x0, a, L, c0, r, 1.0); Bc, _ = ring_cells(y0, bp, L, c1, rp, 1.0)
    off, _ = cells((0, 0), ap, q); T = 3/(a*b); wgt = (ap/q)**2; G = np.zeros((len(Bc), len(Bc)), complex)
    ch = max(1, 4000000//(q*q*len(Bc)))
    for s in range(0, len(Ac), ch):
        x = (Ac[s:s+ch][:, None, :]+off[None]).reshape(-1, 2)
        d2 = (x[:, None, 0]-Bc[None, :, 0])**2+(x[:, None, 1]-Bc[None, :, 1])**2; e2 = ((x-y0)**2).sum(1)
        E = np.exp(1j*T*.5*np.log(d2/e2[:, None])); G += wgt*(E.conj().T@E)
    n = np.sqrt(np.linalg.eigvalsh(G)[-1]/a**2)
    bound = (ap/(a*a*DS(c0, r, y0)))**.25 if case == 'a' else (b/(bp*bp*DS(c1, rp, x0)))**.25
    return n, bound
for case, rho in (('b', 1.), ('b', 4.), ('a', 4.)):
    prev = None
    for L in (64, 128, 256, 512, 1024):
        n, bd = run(case, rho, L)
        print(f"({case}) rho={rho:.0f} L={L:5d} N={n:.4f} N/bound={n/bd:.3f}", "" if prev is None else f"local exponent {np.log2(n/prev):.3f}", flush=True); prev = n
