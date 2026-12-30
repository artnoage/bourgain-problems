"""Lemma 9.2(a): exact enumeration of i.i.d. two-valued beta on Z_3^2 (2^9 configurations):
A^(1..3) constant matrices; kernel of A^(4) at x != 0 equals v^2 K(x)K(-x)K(x).  Also: complex contrast identities (sharp)."""
import numpy as np, itertools
N = 3; d = 2
sites = list(itertools.product(range(N), repeat=d)); n = len(sites); idx = {s: i for i, s in enumerate(sites)}
ps = [tuple(2*np.pi*k/N for k in s) for s in sites]
xi = lambda p: np.exp(1j*np.array(p)) - 1
def Ks(p):
    v = xi(p); a = np.sum(np.abs(v)**2)
    return np.zeros((d, d)) if a < 1e-14 else np.outer(v, v.conj())/a
Kx = {x: sum(Ks(p)*np.exp(1j*np.dot(p, x)) for p in ps)/n for x in sites}
assert max(np.abs(Kx[x].imag).max() for x in sites) < 1e-12
K = np.zeros((n*d, n*d))
for i, x in enumerate(sites):
    for j, y in enumerate(sites):
        z = tuple((np.array(x)-np.array(y)) % N); K[i*d:(i+1)*d, j*d:(j+1)*d] = Kx[z].real
vals = np.array([0.1, 0.9]); pr = np.array([0.3, 0.7])
mean = (vals*pr).sum(); v = (vals**2*pr).sum() - mean**2
conf = np.array(list(itertools.product([0, 1], repeat=n)))
w = np.prod(pr[conf], axis=1); beta = vals[conf]          # (512, 9)
bb = np.repeat(beta, d, axis=1)                            # (512, 18)
Qf = lambda h: h - (w[:, None]*h).sum(0)
def Ak(k):
    M = np.zeros((n*d, n*d))
    for j in range(n*d):
        g = np.zeros((len(w), n*d)); g[:, j] = 1
        h = bb*g
        for _ in range(k-1): h = bb*(Qf(h) @ K.T)
        M[:, j] = (w[:, None]*h).sum(0)
    return M
for k in (1, 2, 3, 4, 5):
    M = Ak(k)
    off = 0; dev = 0
    for i, x in enumerate(sites):
        for j, y in enumerate(sites):
            z = tuple((np.array(x)-np.array(y)) % N); mz = tuple((-np.array(z)) % N)
            blk = M[i*d:(i+1)*d, j*d:(j+1)*d]
            if i != j:
                off = max(off, np.abs(blk).max()); dev = max(dev, np.abs(blk - v**2*Kx[z].real@Kx[mz].real@Kx[z].real).max())
    print(f"k={k}: max offdiagonal block {off:.3e}; deviation from v^2 K(x)K(-x)K(x): {dev:.3e}")
