"""T7b: does the Sobolev block norm saturate?  Predicted limit: sup of the symbol.  In the model the block operator is
(v_B) -> sum_B e^{i phi_B} v_B with (a' d)^k acting as multiplication by (i a' phi_B')^k up to O(1/L), so for large L
norm^2 ~ sup_{x,B} sum_k |a' phi_B'(x)|^{2k} * (local L^2 norm of the lattice sum)^2 / (norm of v_B).
Also: the same operator with every derivative of the output divided by its symbol size, which must stay O(1)."""
import numpy as np, time
from numpy.polynomial import legendre as Lg
from t7_util import leg_table
from math import comb
def run(a, bp, L, p, q, xA=0.0, yB=0.8, kmax=3):
    ap, b = a/L, bp/L; T = 3/(a*b)
    g, w = Lg.leggauss(q)
    x = ((xA-a/2+ap*(np.arange(L)+.5))[:, None]+ap/2*g[None]).ravel(); wx = np.tile(w*ap/2, L)
    P = leg_table((x-xA)/(a/2), p, 3); yb = yB-bp/2+b*(np.arange(L)+.5)
    gg, ww = Lg.leggauss(p+4); PA = leg_table(gg, p, 3)
    G = sum((2.0**k)**2*(PA[:, k]*ww*a/2)@PA[:, k].T for k in range(4)); Ci = np.linalg.inv(np.linalg.cholesky(G))
    PP = np.einsum('rs,skx->rkx', Ci, P)
    H = [np.zeros((L*p, L*p), complex) for _ in range(4)]
    cols = [np.empty((len(x), L*p), complex) for _ in range(4)]
    symb = 0
    for i, y in enumerate(yb):
        phi = T*(np.log(abs(x-y))-np.log(abs(x-yB)))
        d = [T*((-1)**(k-1))*[1, 1, 2][k-1]*((x-y)**-float(k)-(x-yB)**-float(k))*ap**k for k in (1, 2, 3)]
        i1, i2, i3 = 1j*d[0], 1j*d[1], 1j*d[2]; e = np.exp(1j*phi)
        Q = [np.ones_like(e), i1, i1**2+i2, i1**3+3*i1*i2+i3]
        symb = max(symb, np.sqrt(sum(abs(Q[k])**2 for k in range(4))).max())
        for k in range(4):
            S = sum(comb(k, l)*Q[k-l][None]*(PP[:, l]*(2/a*ap)**l) for l in range(k+1))*e[None]*np.sqrt(wx)[None]
            cols[k][:, i*p:(i+1)*p] = S.T
    tot = np.zeros((L*p, L*p), complex); parts = []
    for k in range(4):
        H = cols[k].conj().T@cols[k]; tot += H; parts.append(np.sqrt(np.linalg.eigvalsh(H)[-1]) if L*p <= 2100 else float('nan'))
    return np.sqrt(np.linalg.eigvalsh(tot)[-1]), parts, symb
for (a, bp) in ((2**-6, 2**-2), (2**-2, 2**-6)):
    for L in (16, 32, 64, 128, 256):
        t = time.time(); n, parts, s = run(a, bp, L, 12, 8)
        print(f"a={a:.4f} b'={bp:.4f} L={L:4d}: norm {n:.3f}, L2-part {parts[0]:.3f}, k=1,2,3: {parts[1]:.2f} {parts[2]:.2f} {parts[3]:.2f}; sup of the symbol {s:.2f}; norm/symbol {n/s:.3f}  [{time.time()-t:.0f}s]", flush=True)
