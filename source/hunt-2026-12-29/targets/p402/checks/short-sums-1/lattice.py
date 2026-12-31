"""Lattice configurations (kappa<1/2).
 1. Phase T z w: z_a in 2 pi T^{-1/2} Z, w_l in T^{-1/2} Z inside windows of size T^{-kappa}: all phases are multiples of 2 pi, so |S|=1.
    So the analogue of Theorem S for the phase T z w is false for kappa<1/2; the proof has to use more than the first jet.
 2. The same lattice points with the phase T log|z-w|, and lattices with other spacings: alpha, beta adapted.
 3. One pair of blocks of radius <= T^{-1/3}: there T log|z-w| = f(z)+h(w)+T dz dw/(z0-w0)^2+small, and a suitable lattice is coherent.
    So the saving in Theorem S must come from coarse scales, as in the proof (cells of size T^{-1/(4k)}).      Evidence only."""
import numpy as np
from schottky import G1
from attack import setup
rng = np.random.default_rng(23)

def adapt(P, mu, nu, starts=12, iters=80):
    """max over |alpha|,|beta|<=1 of |sum mu alpha P nu beta|, P=exp(i phase), alternating maximisation"""
    out = 0
    for s in range(starts):
        be = np.ones(len(nu), complex) if s == 0 else np.exp(2j*np.pi*rng.random(len(nu))); last = 0
        for it in range(iters):
            v = P@(nu*be); al = np.exp(-1j*np.angle(v)); u = (mu*al)@P; be = np.exp(-1j*np.angle(u)); val = (nu*np.abs(u)).sum()
            if val < last*(1+1e-6): break
            last = val
        out = max(out, val, last)
    return out

ka = 0.4
for T in (1e6, 1e7, 1e8, 1e9, 1e10):
    zc, hz, mu, wc, hw, nu = setup(G1, T**-ka, (0, 1), (2, 3)); wc = wc.real
    q = T**-0.5
    m = np.round(zc/(2*np.pi*q)); n = np.round(wc/q)
    zl = 2*np.pi*q*m; wl = q*n
    shift = max(np.abs(zl-zc).max(), np.abs(wl-wc).max())*T**ka
    frac = lambda x: np.exp(2j*np.pi*(x-np.floor(x)))
    # phase T z w at the lattice points is 2 pi m n exactly
    P1 = frac(np.outer(m, n)); P0 = np.exp(1j*T*np.outer(zc, wc)); P2 = np.exp(1j*T*np.log(np.abs(zl[:, None]-wl[None, :]))); P3 = np.exp(1j*T*np.log(np.abs(zc[:, None]-wc[None, :])))
    best = 0
    for lam in 10**(rng.uniform(0, 1, 40)*np.log10(max(1.01, T**(0.5-ka)))):
        z = 2*np.pi*q*lam*np.round(zc/(2*np.pi*q*lam)); w = q*np.round(wc/q)
        best = max(best, adapt(np.exp(1j*T*np.log(np.abs(z[:, None]-w[None, :]))), mu, nu, 4, 40))
    print('kappa=%.1f T=%.0e cells=%d points=%d  max shift=%.2f T^-kappa | phase Tzw: lattice %.4f, centres %.4f | phase T log|z-w|: lattice %.4f, best of 40 lattices %.4f, centres %.4f'
          % (ka, T, len(zc), len(wc), shift, abs((mu[:, None]*P1*nu[None, :]).sum()), adapt(P0, mu, nu), adapt(P2, mu, nu), best, adapt(P3, mu, nu)))

print('one pair of blocks of radius rho; lattices of step (2 pi)^{1/2}|z0-w0| T^{-1/2} in z and in w (all points of the lattice, at most 101)')
for T in (1e9, 1e12, 1e15):
    z0, w0 = -1.3, 2.4; st = np.sqrt(2*np.pi)*abs(z0-w0)*T**-0.5
    for e in (0.25, 0.30, 1/3, 0.36, 0.40):
        rho = T**-e; L = int(rho/st)
        if L < 1: continue
        a = np.arange(-L, L+1); a = a if len(a) <= 101 else np.sort(rng.choice(a, 101, replace=False)); b = np.arange(-L, L+1); b = b if len(b) <= 101 else np.sort(rng.choice(b, 101, replace=False))
        A = np.full(len(a), 1/len(a)); B = np.full(len(b), 1/len(b))
        ph = lambda x, y: np.exp(1j*T*np.log1p((x[:, None]-y[None, :])/(z0-w0)))
        print('  T=%.0e rho=T^-%.2f: %3d x %3d lattice points, alpha,beta adapted: %.4f   (random points: %.4f)' % (T, e, len(a), len(b), adapt(ph(a*st, b*st), A, B),
              adapt(ph(rng.uniform(-rho, rho, len(a)), rng.uniform(-rho, rho, len(b))), A, B)))
