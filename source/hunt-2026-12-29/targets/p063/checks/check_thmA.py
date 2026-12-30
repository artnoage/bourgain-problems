"""Numerical illustration for Theorem A (not a proof).
Trilinear form Lambda(F,G,H) = int int u(y) F(x+a y+phi(y)) G(x+y) H(x) dx dy, y in [0,1], |u|=1 (u = e(n phi) after
the reduction to low frequencies), functions periodic with period L.  Frequencies kappa,sigma in (1/L)Z.
Norm on the window |kappa|<=W, |sigma|<=(2+|a|)W by alternating maximisation (gives LOWER bounds for the norm).
Compared with w = sup_kappa (sum_sigma |b|^2/L)^{1/2}  and with  s = sup |b|.
"""
import numpy as np
rng = np.random.default_rng(3)

def bmatrix(u, phi, a, W, L, sub=1):
    """u, phi: values on M equal cells of [0,1]."""
    M = len(u)
    kap = np.arange(-int(W*L), int(W*L)+1)/L
    sg = np.arange(-int((2+abs(a))*W*L), int((2+abs(a))*W*L)+1)/L
    y0 = np.arange(M)/M
    # int_cell e((a kap+sg) y) dy = e(nu y0) * (e(nu/M)-1)/(2 pi i nu)
    b = np.empty((len(kap), len(sg)), complex)
    for i, k in enumerate(kap):
        nu = a*k+sg
        c = np.where(np.abs(nu) < 1e-12, 1/M, (np.exp(2j*np.pi*nu/M)-1)/(2j*np.pi*np.where(np.abs(nu) < 1e-12, 1, nu)))
        v = u*np.exp(2j*np.pi*k*phi)
        b[i] = c*(np.exp(2j*np.pi*np.outer(nu, y0)) @ v)
    return kap, sg, b

def norm(b, L, starts=12, iters=400, seeds=None):
    nk, ns = b.shape
    ik = np.arange(nk)[:, None]; js = np.arange(ns)[None, :]
    m = (ik+js).ravel(); nm = nk+ns-1
    best = 0; bx = None
    for st in range(starts):
        if seeds is not None and st < len(seeds): X, Y = seeds[st]
        elif st % 3 == 0:
            X = rng.normal(size=nk)+1j*rng.normal(size=nk); Y = rng.normal(size=ns)+1j*rng.normal(size=ns)
        elif st % 3 == 1:    # chirps
            c1 = rng.uniform(0, 3); c2 = rng.uniform(0, 3)
            X = np.exp(2j*np.pi*c1*(np.arange(nk)-nk/2)**2/nk); Y = np.exp(-2j*np.pi*c2*(np.arange(ns)-ns/2)**2/ns)
        else:                # single atoms
            X = np.zeros(nk, complex); Y = np.zeros(ns, complex); X[rng.integers(nk)] = 1
            i = np.argmax(np.abs(X)); Y[np.argmax(np.abs(b[i]))] = 1
        X = X/np.linalg.norm(X); Y = Y/np.linalg.norm(Y); old = 0
        for it in range(iters):
            A = b*X[:, None]
            P = (A*Y[None, :]).ravel()
            T = np.bincount(m, P.real, nm)+1j*np.bincount(m, P.imag, nm)
            val = np.linalg.norm(T); Z = T.conj()/val
            ZZ = Z[(ik+js)]
            Y = (A*ZZ).sum(0).conj(); Y /= np.linalg.norm(Y)
            X = ((b*ZZ)@Y).conj(); X /= np.linalg.norm(X)
            if abs(val-old) < 1e-9: break
            old = val
        if val > best: best = val; bx = (X, Y)
    return best/np.sqrt(L), bx

def run(name, u, phi, a, W, L=None):
    L = L or int(np.ceil(2*(1+abs(a))+2))
    kap, sg, b = bmatrix(u, phi, a, W, L)
    s = np.abs(b).max(); w = np.sqrt((np.abs(b)**2).sum(1).max()/L)
    B, (X, Y) = norm(b, L)
    print(f"{name:46s} a={a:5.2f} W={W:3d}: s=sup|b|={s:.3f}  w={w:.3f}  norm>={B:.3f}  max|X|^2={np.abs(X).max()**2:.2f}", flush=True)
    return B

if __name__ == "__main__":
    M = 256; y = (np.arange(M)+.5)/M
    print("1. chirp weight u = e(Q y^2): phi = 0 ((*)_a false) against phi with values spread over [0,1]")
    for a in (2., -1., 0.5):
        for Q in (8, 16, 32):
            u = np.exp(2j*np.pi*Q*y**2)
            W = 2*Q
            run(f"chirp Q={Q}, phi=0", u, 0*y, a, W)
            run(f"chirp Q={Q}, phi random in [0,1]", u, rng.random(M), a, W)
            run(f"chirp Q={Q}, phi=y^3-type increasing", u, y**3, a, W)
    print("2. random phases at 2^j cells, phi random digits (type alpha_+)")
    for a in (2., -1., 0.5, 1.1, 0.9, 0.1):
        for j in (3, 4, 5):
            cells = 2**j
            u = np.repeat(np.exp(2j*np.pi*rng.random(cells)), M//cells)
            phi = np.repeat(rng.random(8), M//8)
            run(f"random u on 2^{j} cells", u, phi, a, 2*cells)
