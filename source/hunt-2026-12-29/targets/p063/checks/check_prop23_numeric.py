"""Prop. 2.3 in a finite model (illustration only).
Z_N as a grid of a circle of length 8; y in [0,1); alpha(y) = a y + phi(y) (grid valued), phi constant on 2^c cells.
For a FIXED bounded F (|F|<=1 on the circle) maximise |Lambda_{w'}(F,G,H)| over |w'|<=1, |G|<=1, ||H||_2=1
(alternating maximisation, exact in each step => lower bounds for the sup).
Values are normalised so that a single character F with phi=0 gives about 1.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
rng = np.random.default_rng(11)
n1 = 256; N = 8*n1             # n1 grid points per unit length
x = np.arange(N)[:, None]; y = np.arange(n1)[None, :]
phs = lambda z: np.where(np.abs(z) > 1e-14, np.conj(z)/np.maximum(np.abs(z), 1e-300), 1)

def sup(F, a, phi, starts=6, iters=60):
    iF = (x+a*y+phi[None, :]) % N; iG = (x+y) % N
    FF = F[iF]
    # localise: x in [0,1) (as in Step 0 of the proof)
    mask = (np.arange(N) < n1)
    best = 0
    for st in range(starts):
        G = np.exp(2j*np.pi*rng.random(N)) if st % 2 else np.exp(2j*np.pi*(-a*np.arange(N)/N*rng.integers(-N//4, N//4)))
        w = np.exp(2j*np.pi*rng.random(n1)); old = 0
        for it in range(iters):
            GG = G[iG]
            T = (FF*GG)@w
            T = T*mask
            val = np.linalg.norm(T)/np.sqrt(n1)/n1
            H = np.conj(T)/max(np.linalg.norm(T), 1e-300)
            w = phs((FF*GG*H[:, None]).sum(0))
            D = FF*w[None, :]*H[:, None]
            g = np.bincount(iG.ravel(), D.real.ravel(), N)+1j*np.bincount(iG.ravel(), D.imag.ravel(), N)
            G = phs(g)
            if val-old < 1e-7: break
            old = val
        best = max(best, val)
    return best

u = np.arange(N)/n1
def heavy(F, width):          # largest mass of |hat F|^2 in a frequency window of given width (F restricted to [0,4])
    f = F*(u < 4); s = np.abs(np.fft.fft(f))**2; s /= s.sum()
    c = np.cumsum(np.concatenate([s, s])); W = int(width*N/n1)
    return max(c[W:W+N]-c[:N])

for a in (2, -1, 3):
    print("slope", a)
    for name, F in [("character e(20u)", np.exp(2j*np.pi*20*u)),
                    ("chirp e(8u^2)", np.exp(2j*np.pi*8*u**2)), ("chirp e(20u^2)", np.exp(2j*np.pi*20*u**2)),
                    ("cubic e(4u^3)", np.exp(2j*np.pi*4*u**3)),
                    ("random signs", np.repeat(rng.choice([-1., 1.], N//4), 4)+0j)]:
        res = []
        for cells in (0, 16, 64):
            phi = np.zeros(n1, int) if cells == 0 else np.repeat(rng.integers(0, n1, cells), n1//cells)
            res.append(sup(F, a, phi))
        print(f"  {name:18s} heaviest window (width 4): {heavy(F,4):.3f} | phi=0: {res[0]:.3f} | phi random on 16 cells: {res[1]:.3f} | on 64 cells: {res[2]:.3f}", flush=True)
