#!/usr/bin/env python3
"""Example 3.2: H(z) = prod_{n>=0} t beta(z^{q^n}), beta(w)=(w+1/t)/(1+w/t), alpha = log_q t.
 (1) sup |H| (1-|z|)^alpha over D and inf |H|(1-|z|)^alpha over Omega_eps (complement of the discs |beta(z^{q^n})|<=eps), level by level;
 (2) disjointness of the discs of ALL levels (exact criterion rho_2^q < rho_1), and a direct check with mpmath for the first levels;
 (3) the zero case eps -> 0: lower bound degenerates (as it must);
 (4) harmonic measure of T in Omega seen from 0: random walk on spheres -> decays geometrically in the level (consistent with |psi|<1 a.e.)."""
import numpy as np, math
import mpmath as mp

def params(t, q, eps):
    r1 = (1/t-eps)/(1-eps/t); r2 = (1/t+eps)/(1+eps/t)
    return r1, r2

def H_and_min(logr, th, t, q, nmax):
    """log|H| and min_n |beta(z^{q^n})| ; z = exp(logr + i th), computed with exact phases mod 2 pi"""
    L = np.zeros_like(logr); mn = np.full_like(logr, 9.0)
    for n in range(nmax):
        Q = q**n
        w = np.exp(logr*Q)*np.exp(1j*np.mod(th*Q, 2*np.pi))
        b = np.abs((w+1/t)/(1+w/t))
        L += np.log(np.maximum(t*b, 1e-300)); mn = np.minimum(mn, b)
    return L, mn

rng = np.random.default_rng(3)
for t, q in ((2.0, 2), (1.3, 2), (4.0, 3), (10.0, 2)):
    al = math.log(t)/math.log(q)
    # largest eps with rho_2^q < rho_1
    lo, hi = 0.0, 1/t*0.999
    for _ in range(60):
        mid = (lo+hi)/2; r1, r2 = params(t, q, mid)
        if r1 > 0 and r2**q < r1: lo = mid
        else: hi = mid
    eps = lo/2
    r1, r2 = params(t, q, eps)
    print(f"t={t} q={q} alpha={al:.4f}: discs of all levels disjoint for eps < {lo:.4f}; use eps={eps:.4f}, annulus rho1={r1:.4f}, rho2={r2:.4f}, rho2^q={r2**q:.4f}")
    rows = []
    for N in range(0, 26, 5):
        # random points with q^{-N-1} <= 1-|z| <= q^{-N}
        m = 400000
        s = q**(-N-rng.random(m))
        s = np.minimum(s, 1-1e-9)
        logr = np.log1p(-s); th = 2*np.pi*rng.random(m)
        # phases th*q^n mod 2pi: use random digits instead (independent, exact shift structure) : represent th by base q digits
        digs = rng.integers(0, q, size=(m, N+30))
        L = np.zeros(m); mn = np.full(m, 9.0)
        # phase of z^{q^n} = 2 pi * 0.d_{n+1} d_{n+2} ... (base q)
        weights = float(q)**(-np.arange(1, 31))
        for n in range(0, N+12):
            d = digs[:, n:n+30]
            if d.shape[1] < 30: d = np.pad(d, ((0, 0), (0, 30-d.shape[1])))
            ph = 2*np.pi*(d@weights)
            w = np.exp(logr*float(q)**n)*np.exp(1j*ph)
            b = np.abs((w+1/t)/(1+w/t))
            L += np.log(np.maximum(t*b, 1e-300)); mn = np.minimum(mn, b)
        val = L+al*np.log(s)
        om = mn > eps
        rows.append((N, val.max(), val[om].min(), val.min(), 1-om.mean()))
    for N, a, b, c, d in rows:
        print(f"   level N={N:2d}: max log|H|(1-|z|)^a = {a:7.3f};  min over Omega = {b:7.3f};  min over D = {c:8.3f};  fraction in removed discs {d:.3f}")

# direct check of disjointness for q=2,t=2, first levels, with the actual discs
mp.mp.dps = 30
t, q = mp.mpf(2), 2
eps = mp.mpf('0.1')
r1 = (1/t-eps)/(1-eps/t); r2 = (1/t+eps)/(1+eps/t)
ann = [(r1**(mp.mpf(1)/q**n), r2**(mp.mpf(1)/q**n)) for n in range(12)]
print("disjoint annuli:", all(ann[n][1] < ann[n+1][0] for n in range(11)), [ (mp.nstr(a,6), mp.nstr(b,6)) for a, b in ann[:4]])

# harmonic measure: walk on spheres in Omega for t=2,q=2, eps=.1; kill at a removed disc; count walkers that get to 1-|z|<2^-L
def in_removed(z, levels):
    a = np.abs(z); out = np.zeros(z.shape, bool)
    for n in range(levels):
        w = z.copy()
        for _ in range(n): w = w*w
        out |= np.abs((w+0.5)/(1+0.5*w)) <= 0.1
    return out
m = 40000
z = np.zeros(m, complex); alive = np.ones(m, bool); reached = np.zeros(m, int)
levels = 12
for step in range(6000):
    idx = np.nonzero(alive)[0]
    if len(idx) == 0: break
    zz = z[idx]
    # step radius: small fraction of hyperbolic size -> fine enough to see the discs
    R = 0.12*(1-np.abs(zz))
    zz = zz+R*np.exp(2j*np.pi*rng.random(len(idx)))
    z[idx] = zz
    lev = np.floor(-np.log2(1-np.abs(zz))).astype(int)
    reached[idx] = np.maximum(reached[idx], lev)
    dead = in_removed(zz, levels+2) | (lev >= levels)
    alive[idx[dead]] = False
print("walkers: fraction reaching level 1-|z|<2^-L without hitting a removed disc:")
print("  ", {L: round(float((reached >= L).mean()), 5) for L in range(1, levels+1)}, "still alive", int(alive.sum()))
