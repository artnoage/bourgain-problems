"""T7: norm of the block operator T_m of (9.4) between the scaled Sobolev norms (8.12), in the one-dimensional model
(d = 1, H^3 norms, phase T log|x-y|), full mask and random product masks. The norm must stay bounded for L -> infinity,
independently of the position (a, b') as long as a T b = 3."""
import numpy as np
from numpy.polynomial import legendre as Lg
rng = np.random.default_rng(2)
def leg_table(t, p, order):
    out = []
    for r in range(p):
        c = np.zeros(p); c[r] = 1; row = []
        for k in range(order+1): row.append(Lg.legval(t, Lg.legder(c, k) if k else c))
        out.append(row)
    return np.array(out)           # (p, order+1, len t)
def block_norm(a, bp, L, p=24, q=10, m1=None, m2=None, xA=0.0, yB=0.8):
    ap, b = a/L, bp/L; T = 3/(a*b)
    g, w = Lg.leggauss(q)
    x = (xA-a/2+ap*(np.arange(L)+.5))[:, None]+ap/2*g[None]; x = x.ravel(); wx = np.tile(w*ap/2, L)
    P = leg_table((x-xA)/(a/2), p, 3)                     # derivatives in t; d/dx = (2/a) d/dt
    yb = yB-bp/2+b*(np.arange(L)+.5)
    M = np.zeros((4*len(x), L*p), complex)
    for i, y in enumerate(yb):
        if m2 is not None and not m2[i]: continue
        phi = T*(np.log(abs(x-y))-np.log(abs(x-yB)))
        d = [T*((-1)**(k-1))*[1, 1, 2][k-1]*((x-y)**-float(k)-(x-yB)**-float(k))*ap**k for k in (1, 2, 3)]
        e = np.exp(1j*phi); i1, i2, i3 = 1j*d[0], 1j*d[1], 1j*d[2]
        Q = [np.ones_like(e), i1, i1**2+i2, i1**3+3*i1*i2+i3]
        V = [P[:, k]*(2/a*ap)**k for k in range(4)]       # (a' d)^k v
        from math import comb
        for k in range(4):
            S = sum(comb(k, l)*Q[k-l][None]*V[l] for l in range(k+1))*e[None]*np.sqrt(wx)[None]
            if m1 is not None: S = S*np.repeat(m1, q)[None]
            M[k*len(x):(k+1)*len(x), i*p:(i+1)*p] = S.T
    gg, ww = Lg.leggauss(p+4); PA = leg_table(gg, p, 3)
    G = sum((2.0**k)**2*(PA[:, k]*ww*a/2)@PA[:, k].T for k in range(4))   # (a d/dx)^k = 2^k d^k/dt^k
    C = np.linalg.cholesky(G); Ci = np.linalg.inv(C)
    M = (M.reshape(4*len(x), L, p)@Ci.T).reshape(4*len(x), L*p)
    return np.linalg.svd(M, compute_uv=False)[0] if L*p < 900 else np.sqrt(np.linalg.eigvalsh(M.conj().T@M)[-1])
for (a, bp) in ((2**-2, 2**-2), (2**-6, 2**-2), (2**-2, 2**-6)):
    row = []
    for L in (2, 4, 8, 16, 32, 64):
        n1 = block_norm(a, bp, L); n2 = block_norm(a, bp, L, m1=rng.random(L) < .5, m2=rng.random(L) < .5)
        row.append(f"L{L}: {n1:.3f}/{n2:.3f}")
    print(f"a={a:.4f} b'={bp:.4f}  full/random product mask:", "  ".join(row), flush=True)
