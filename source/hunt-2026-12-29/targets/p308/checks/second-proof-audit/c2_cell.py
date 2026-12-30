"""Lemma 6.1 (6.1)-(6.3), e-line constancy, the pointwise inequality behind (7.5) and my second derivation of (7.5),
on a true lattice cell (ell=5) with random/resonant exteriors.  Uses build() of c_cell.py."""
import numpy as np
from c_cell import build, exterior_entries, inC, E, R0
rng = np.random.default_rng(99)
ell = 5; w = 0.02; v2 = 5.1; z = v2-1j*w
C, phi0, Vflat, Zsh, V0, psi = build(ell)
W = 2*ell+9; lo = -(ell+4); rows = range(lo, lo+W); cols = range(lo-2, lo+W+2)
from c_cell import lattice
idx, A = lattice(list(cols), list(rows), True)
n = len(idx)
def ring(s):
    a, b = abs(s[0]), abs(s[1])
    return (max(a, b) == ell+1 and min(a, b) <= ell) or (max(a, b) == ell+2 and min(a, b) <= ell) or (a == ell+1 and b == ell+1)
Zs = [s for s in idx if ring(s)]
ic = np.array([idx[s] for s in C]); iZ = np.array([idx[s] for s in Zs]); ifl = np.array([idx[s] for s in Vflat])
cell = set(ic) | set(iZ) | set(ifl)
ie = np.array([i for i in range(n) if i not in cell])
out = np.array([i for i in range(n) if i not in set(ic)])
F = np.arange(1, len(C))
sigma = 1e-2
nm = lambda x: np.linalg.norm(x)
e61 = e61q = e63 = e63d = eline = 0; minratio = 1e9; pw = 1e9; tested = 0; dev = dev6 = 0; wh = None
for trial in range(400):
    mode = ['real', 'ports', 'band', 'huge', 'zero'][trial % 5]
    phi = phi0*(1+0.05*rng.uniform(-1, 1, len(C))); phi[0] = 1
    Zp = Zsh@phi; Vc = Zp/phi; c = Zp[0]
    M = np.diag(np.concatenate([[c], Vc[1:]]))-Zsh
    d = np.zeros(n, complex)
    d[ifl] = np.array(list(Vflat.values()))-E
    rev = rng.random(len(iZ)) < rng.choice([0, 0.3, 0.9])
    vz = np.where(rev, v2+w*rng.standard_cauchy(len(iZ)).clip(-10, 10), 0)
    d[iZ] = np.where(rev, vz-E, z-E)
    d[ie] = exterior_entries(ie, rng, mode)
    y = rng.choice(np.where(~rev)[0]); iy = iZ[y]
    AoC = A[np.ix_(out, ic)]; pos = {i: k for k, i in enumerate(out)}
    def env(dd):
        Go = np.linalg.inv((A+np.diag(dd))[np.ix_(out, out)])
        GA = Go@AoC
        return Go, E*np.eye(len(C))-A[np.ix_(ic, ic)]+AoC.T@GA-Zsh, -GA
    Go, Xi, kap = env(d)
    def full(dd):
        L = A+np.diag(dd); L[ic, ic] = np.concatenate([[c-1j*sigma], Vc[1:]])-E
        return np.linalg.inv(L)
    def q_and_tilde(Xi):
        X = M-Xi-1j*sigma*np.outer(np.eye(len(C))[0], np.eye(len(C))[0])
        N = np.zeros((len(C),)*2, complex); N[1:, 1:] = np.linalg.inv(X[1:, 1:])
        ti = phi+N@Xi@phi
        q = -1j*sigma-phi@Xi@phi-(Xi@phi)@N@(Xi@phi)
        return X, N, ti, q
    X, N, ti, q = q_and_tilde(Xi)
    G = full(d)
    Xinv = np.outer(ti, ti)/q+N
    e61 = max(e61, nm(G[np.ix_(ic, ic)]-Xinv)/nm(Xinv)); e61q = max(e61q, abs(q*G[ic[0], ic[0]]-1))
    # (6.2),(6.3) in the variable y
    zeta0 = z-1/Go[pos[iy], pos[iy]]; k = (z-zeta0)*kap[pos[iy]]
    p = (k@ti)**2; b = k@N@k
    beta = nm(k)**2; Dd = z-zeta0
    # e-line: vary phi_e, Xi and kappa fixed; q1 constant
    ph2 = phi.copy(); ph2[1] += 0.03
    eline = max(eline, abs((phi@Xi@phi)-(ph2@Xi@ph2))/(1e-300+nm(Xi)), abs((kap@phi-kap@ph2)).max()/(nm(kap)+1e-300))
    gstar = sigma*G[ic[0], ic[0]]; ustar2 = sigma*abs(G[iy, ic[0]])**2
    for v in v2+w*rng.standard_cauchy(6).clip(-12, 12):
        d2 = d.copy(); d2[iy] = v-E
        Rv = (z-v)/((v-zeta0)*(z-zeta0))
        _, Xi2, _ = env(d2)
        e63 = max(e63, nm(Xi2-Xi-Rv*np.outer(k, k))/max(nm(Xi2), nm(Xi)))
        G2 = full(d2); qv = q-p*Rv/(1-b*Rv)
        e63 = max(e63, abs(qv*G2[ic[0], ic[0]]-1))
        u2 = sigma*abs(G2[iy, ic[0]])**2
        form = sigma*abs(p)/(abs(v-zeta0)**2*abs(1-b*Rv)**2*abs(qv)**2)
        e63d = max(e63d, abs(u2/form-1))
        gv = sigma*G2[ic[0], ic[0]]
        # identity |u_y(v)|^2 = |g(v)-g*|^2/(|v-z|^2 |u*_y|^2)
        rt = u2*abs(v-z)**2*ustar2/abs(gv-gstar)**2; tested += 1
        if abs(rt-1) > dev: dev = abs(rt-1); wh = (rt, abs(gv-gstar)/abs(gstar), nm(Xi2-Xi)/nm(Xi))
        if abs(gv-gstar) > 1e-6*abs(gstar): dev6 = max(dev6, abs(rt-1))
        pw = min(pw, rt)
print('rel. errors: (6.1) %.1e, q %.1e, (6.2)/(6.3) %.1e, |u_y|^2 formula %.1e, e-line %.1e' % (e61, e61q, e63, e63d, eline))
print('min of |u_y|^2|v-z|^2|u*|^2/|g-g*|^2 (should be 1): %.12f' % pw, ' tested', tested)
print('largest deviation of this quotient from 1: %.2e, there |g-g_*|/|g_*| = %.1e (rounding); where |g-g_*| > 1e-6 |g_*|: %.1e' % (dev, wh[1], dev6))
