"""Numerical test (no proof) of Section 3 of NOTE-LAW-FOR-RARE-LABELS.md: (G.6), (G.7), Lemma G4 (a)-(c), (G.9), Lemma G5 (i)-(iv).
Own implementation.  Upsilon = int_0^infty E min(s, N(u)) du,  N(u) = #{j : sigma_j r_j > u}  (Poisson-binomial law).
Hessian of Upsilon:  d_j d_m Ups = - int u^2/(r_j^2 r_m^2) f(u/r_j) f(u/r_m) P(exactly s-1 of the others exceed u) du  (j != m),
d_j^2 Ups = sum_{m != j} int u^2/(r_j^3 r_m) f(u/r_j) f(u/r_m) P(exactly s-1 of the others exceed u) du ."""
import sys, time
import numpy as np
from numpy.polynomial import chebyshev as Ch
from numba import njit

# ---------- density f in C_c^infty((1,2)) and its distribution function ----------------------------------------
xg, wg = np.polynomial.legendre.leggauss(400)
def fraw(w):
    w = np.asarray(w, float); out = np.zeros_like(w); ok = (w > 1) & (w < 2)
    out[ok] = np.exp(-1.0 / ((w[ok] - 1) * (2 - w[ok])))
    return out
NORM = 0.5 * np.sum(wg * fraw(1.5 + 0.5 * xg))
NT = 200001
wt = np.linspace(1, 2, NT)
ft = fraw(wt) / NORM
# cumulative integral with Simpson on half steps
Ft_raw_note = "distribution function normalised to end at exactly 1"
hm = fraw(0.5 * (wt[1:] + wt[:-1])) / NORM
Ft = np.concatenate([[0], np.cumsum((ft[1:] + ft[:-1] + 4 * hm) * (wt[1] - wt[0]) / 6)])
Ft = np.minimum(Ft / Ft[-1], 1.0)
ESIG = 0.5 * np.sum(wg * (1.5 + 0.5 * xg) * fraw(1.5 + 0.5 * xg)) / NORM
# ---------- rho^0, rho^1 (even, second derivatives in [0,2]) : tables of (rho'', rho', rho) on [0,2] --------------
def step(x):                                   # C^infty step 0 -> 1 on [0,1]
    x = np.clip(x, 0, 1); a = np.zeros_like(x); b = np.zeros_like(x)
    a[x > 0] = np.exp(-1 / x[x > 0]); b[x < 1] = np.exp(-1 / (1 - x[x < 1]))
    return a / (a + b)
zt = np.linspace(0, 2, NT); dz = zt[1] - zt[0]
def table(dd):
    y2 = dd(zt); ym = dd(0.5 * (zt[1:] + zt[:-1]))
    y1 = np.concatenate([[0], np.cumsum((y2[1:] + y2[:-1] + 4 * ym) * dz / 6)])
    y0 = np.concatenate([[0], np.cumsum((y1[1:] + y1[:-1]) * dz / 2 - (y2[1:] - y2[:-1]) * dz ** 2 / 12)])
    return y0, y1, y2
R0 = table(lambda z: 2.0 * (1 - step(z - 1.0)))                       # =2 on [0,1], 0 from 2 on
R1 = table(lambda z: 1.0 * step(2 * z - 1.0) + 0.7 * step(z - 1.0))   # 0 on [0,1/2], 1 at z=1, then up to 1.7
def rho(tab, z):
    """value, first and second derivative of rho at z (vectorised); beyond 2 rho'' is constant = tab2[-1]"""
    az = np.abs(z); sg = np.sign(z)
    x = np.minimum(az, 2.0) / dz; i = np.minimum(x.astype(int), NT - 2); fr = x - i
    v = [t[i] * (1 - fr) + t[i + 1] * fr for t in tab]
    ex = np.maximum(az - 2.0, 0.0)
    v0 = v[0] + v[1] * ex + 0.5 * v[2] * ex ** 2; v1 = v[1] + v[2] * ex
    return v0, sg * v1, v[2]
RHO11 = rho(R1, np.array([1.0]))[0][0]

@njit(cache=True)
def interp(tab, w):
    if w <= 1.0: return tab[0]
    if w >= 2.0: return tab[-1]
    x = (w - 1.0) * (tab.shape[0] - 1); i = int(x)
    if i >= tab.shape[0] - 1: return tab[-1]
    return tab[i] * (1 - (x - i)) + tab[i + 1] * (x - i)

@njit(cache=True)
def pexact(r, u, s, j, m, Ft, out):
    """probabilities P(N = 0..s-1) for the variables i != j, m (N = number of sigma_i r_i > u)"""
    for a in range(s): out[a] = 0.0
    out[0] = 1.0
    for i in range(r.shape[0]):
        if i == j or i == m or r[i] <= 1e-70: continue
        p = 1.0 - interp(Ft, u / r[i])
        if p == 0.0: continue
        for a in range(s - 1, 0, -1): out[a] = out[a] * (1 - p) + out[a - 1] * p
        out[0] *= (1 - p)

@njit(cache=True)
def ups_all(r, s, ft, Ft, xg, wg):
    """r contains the s entries t_0 first.  Returns value, gradient, Hessian."""
    n = r.shape[0]; P = np.empty(s)
    # value: integrate E min(s,N(u)) over sorted break points
    br = np.sort(np.concatenate((r[r > 0], 2 * r[r > 0], np.zeros(1))))
    val = 0.0
    for k in range(br.shape[0] - 1):
        a = br[k]; b = br[k + 1]
        if b - a <= 0: continue
        for q in range(xg.shape[0]):
            u = 0.5 * (a + b) + 0.5 * (b - a) * xg[q]
            pexact(r, u, s, -1, -1, Ft, P)
            e = 0.0; tot = 0.0
            for c in range(s): e += c * P[c]; tot += P[c]
            val += 0.5 * (b - a) * wg[q] * (e + s * (1 - tot))
    gr = np.zeros(n); He = np.zeros((n, n))
    for j in range(n):
        if r[j] <= 1e-70: continue
        g = 0.0
        for q in range(xg.shape[0]):
            w = 1.5 + 0.5 * xg[q]
            pexact(r, r[j] * w, s, j, -1, Ft, P)
            g += 0.5 * wg[q] * w * interp(ft, w) * P.sum()
        gr[j] = g
        for m in range(n):
            if m == j or r[m] <= 1e-70: continue
            a = max(r[j], r[m]); b = 2 * min(r[j], r[m])
            if b <= a: continue
            I = 0.0
            for q in range(xg.shape[0]):
                u = 0.5 * (a + b) + 0.5 * (b - a) * xg[q]
                pexact(r, u, s, j, m, Ft, P)
                I += 0.5 * (b - a) * wg[q] * u * u * interp(ft, u / r[j]) * interp(ft, u / r[m]) * P[s - 1]
            He[j, m] = -I / (r[j] ** 2 * r[m] ** 2)
            He[j, j] += I / (r[j] ** 3 * r[m])
    return val, gr, He

xq, wq = np.polynomial.legendre.leggauss(48)
xq8, wq8 = np.polynomial.legendre.leggauss(24)

def setup(rng, q, kind):
    if kind == 0: eta = 10.0 ** rng.uniform(-12, 0, q)
    elif kind == 1: eta = np.full(q, 1.0)
    else: eta = 10.0 ** rng.uniform(-1, 0, q)
    eb = np.sqrt(eta).sum(); target = 10.0 ** rng.uniform(-3, 0)
    eta = eta * (target / eb) ** 2; eb = np.sqrt(eta).sum()
    t = np.sqrt(eta) / (16 * eb)
    t0 = min(eb ** 2, 0.5 * RHO11 * (t.min()) ** 2)
    return eta, eb, t, t0

def phi_all(z, t, t0, s, quad=(xq, wq)):
    r0 = rho(R0, z / t); r1 = rho(R1, z / t)
    r = t ** 2 * r1[0]
    R = np.concatenate([np.full(s, t0), r])
    val, gr, He = ups_all(R, s, ft, Ft, *quad)
    d0 = t * r0[1]; d1 = t * r1[1]
    Phi = (t ** 2 * r0[0]).sum() + val
    dPhi = d0 + gr[s:] * d1
    H = np.diag(r0[2] + gr[s:] * r1[2]) + He[s:, s:] * np.outer(d1, d1)
    return Phi, dPhi, H, r, val, gr[s:], He[s:, s:], (r0[2], r1[2], d0, d1, t ** 2 * r0[0])

if __name__ == '__main__':
    t00 = time.time()
    print('E sigma = %.6f, rho^1(1) = %.6f, int f = %.12f' % (ESIG, RHO11, Ft[-1]))
    # (G.7) on a fine grid
    z = np.linspace(-3, 3, 60001); a0, a1, a2 = rho(R0, z); b0, b1, b2 = rho(R1, z)
    print('(G.7): max rho0-z^2 %.1e, rho1-z^2 %.1e, |rho0\'|-4 %.1e, rho0-4|z| %.1e, (rho1\')^2-4rho1 %.1e, min rho1\'\' for |z|>=1 %.4f'
          % ((a0 - z * z).max(), (b0 - z * z).max(), np.abs(a1).max() - 4, (a0 - 4 * abs(z)).max(), (b1 ** 2 - 4 * b0).max(), b2[abs(z) >= 1].min()))
    rng = np.random.default_rng(1)
    # finite differences: value -> gradient -> Hessian of Upsilon
    worst = [0, 0]
    for trial in range(60):
        s = int(rng.integers(1, 4)); n = int(rng.integers(1, 8)); t0 = 1.0
        r = np.concatenate([np.full(s, t0), rng.uniform(0.3, 6, n)])
        v, g, H = ups_all(r, s, ft, Ft, xq, wq)
        e = 1e-3
        for j in range(s, s + n):
            rp = r.copy(); rp[j] += e; rm = r.copy(); rm[j] -= e
            vp, gp, _ = ups_all(rp, s, ft, Ft, xq, wq); vm, gm, _ = ups_all(rm, s, ft, Ft, xq, wq)
            worst[0] = max(worst[0], abs((vp - vm) / (2 * e) - g[j]))
            worst[1] = max(worst[1], np.abs((gp - gm)[s:] / (2 * e) - H[j, s:]).max())
    print('finite differences: gradient %.1e, Hessian %.1e (Upsilon\'\' is of size up to %.1f)' % (worst[0], worst[1], np.abs(H).max()))
    # Monte Carlo for the value itself
    for s in (1, 2, 3):
        n = 6; r = np.concatenate([np.full(s, 0.7), rng.uniform(0.3, 3, n)])
        U = rng.random((400000, s + n)); sig = np.interp(U, Ft, wt)
        srt = np.sort(sig * r, axis=1)[:, -s:].sum(1)
        v, g, H = ups_all(r, s, ft, Ft, xq, wq)
        print('s=%d: Upsilon quadrature %.5f, Monte Carlo %.5f +- %.5f' % (s, v, srt.mean(), srt.std() / 400000 ** .5))
    # Lemma G4, G5
    for s in (1, 2, 3):
        st = dict(a1=-9, a2=-9, a3=-9, a4=-9, b=9, cm=0, cd=0, i1=-9, i2=-9, ii1=-9, ii2=0, iiilo=9, iiiup=0, iv=0, hmin=9, sym=0, conv=0)
        Ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
        for trial in range(Ntr):
            q = int(rng.integers(1, 31)); kind = int(rng.integers(0, 3)); eta, eb, t, t0 = setup(rng, q, kind)
            mode = int(rng.integers(0, 5)); sg = rng.choice([-1, 1], q)
            if mode == 0: z = sg * np.minimum(1, t * 10.0 ** rng.uniform(-1, 3, q))
            elif mode == 1:                                     # many labels with nearly equal rho^1_m(z_m)
                lev = 10.0 ** rng.uniform(-3, 0); z = sg * np.minimum(1, lev * rng.uniform(0.7, 1.4, q))
            elif mode == 2: z = sg * np.minimum(1, t * rng.uniform(0.4, 2.2, q))
            elif mode == 3:                                     # only few excited
                z = sg * t * rng.uniform(0, .5, q); k = rng.choice(q, min(q, int(rng.integers(1, 5))), replace=False)
                lev = 10.0 ** rng.uniform(-3, 0); z[k] = sg[k] * np.minimum(1, lev * rng.uniform(0.6, 1.6, len(k)))
            else: z = sg * rng.uniform(0, 1, q)
            Sset = rng.choice(q, min(q, int(rng.integers(0, s + 1))), replace=False)
            Phi, dPhi, H, r, val, gr, He, aux = phi_all(z, t, t0, s, (xq8, wq8))
            zS = np.zeros(q); zS[Sset] = z[Sset]
            PhiS, dPhiS, HS, rS, valS, grS, HeS, auxS = phi_all(zS, t, t0, s, (xq8, wq8))
            st['a1'] = max(st['a1'], val / (2 * (s * t0 + r.sum()))); st['a2'] = max(st['a2'], val / (2 * s * max(t0, r.max())))
            st['a3'] = max(st['a3'], gr.max() / 2); st['a4'] = max(st['a4'], gr.sum() / (2 * s))
            for j in range(q):                                  # (b) at the point z_S and at z
                for rr, gg in ((r, gr), (rS, grS)):
                    if rr[j] >= 2 * t0 and (np.delete(rr, j) > 0).sum() <= s - 1: st['b'] = min(st['b'], gg[j] / ESIG)
            pos = r > 0
            if pos.any():
                rp = r[pos]; hp = He[np.ix_(pos, pos)]; w = np.sqrt(np.outer(rp, rp)) * np.abs(hp)
                st['cd'] = max(st['cd'], np.diag(w).max()); st['hmin'] = min(st['hmin'], np.diag(hp).min())
                st['cm'] = max(st['cm'], (w - np.diag(np.diag(w))).max())
                sc = np.sqrt(rp); st['conv'] = min(st['conv'], np.linalg.eigvalsh(hp * np.outer(sc, sc)).min())
            st['i1'] = max(st['i1'], Phi / (2 * s + 1)); st['i2'] = max(st['i2'], Phi / (2 * s * t0 + 3 * (z ** 2).sum()))
            st['ii1'] = max(st['ii1'], np.abs(dPhi).sum() / (4 * s + 1)); st['ii2'] = max(st['ii2'], (np.abs(dPhi) / (6 * np.abs(z) + 1e-300)).max())
            if len(Sset):
                ev = np.linalg.eigvalsh(HS[np.ix_(Sset, Sset)]); st['iiilo'] = min(st['iiilo'], ev.min()); st['iiiup'] = max(st['iiiup'], ev.max())
            exc = np.abs(z) > 0.5 * t; out = np.ones(q, bool); out[Sset] = False
            nexc = int((exc & out).sum()); HSS = np.zeros((q, q)); HSS[np.ix_(Sset, Sset)] = HS[np.ix_(Sset, Sset)]
            M = H - HSS; E = np.where(exc & out)[0]; E = np.concatenate([np.array(Sset, int), E])
            rest = np.setdiff1d(np.arange(q), E)
            assert np.abs(M[np.ix_(rest, E)]).max(initial=0) == 0 and np.abs(M[np.ix_(rest, rest)] - np.diag(np.diag(M)[rest])).max(initial=0) == 0
            assert (np.diag(M)[rest] <= 2 + 1e-12).all() and (np.diag(M)[rest] >= 0).all()
            if nexc == 0:
                assert len(Sset) == 0 or np.abs(M[np.ix_(Sset, Sset)]).max() < 1e-9
            else:
                P2 = np.diag(2.0 * out[E]); ME = M[np.ix_(E, E)]
                st['iv'] = max(st['iv'], np.linalg.eigvalsh(ME - P2).max() / (1 + nexc), np.linalg.eigvalsh(-ME - P2).max() / (1 + nexc))
        print('s=%d (%d trials)' % (s, Ntr))
        print('  G4(a) quotients (must be <=1): %.4f %.4f %.4f %.4f;  (b) min d_jUps/E sigma (must be 1): %.6f' % (st['a1'], st['a2'], st['a3'], st['a4'], st['b']))
        print('  G4(c) sup |d_jd_m Ups| (r_j r_m)^{1/2} = %.2f, sup r_j d_j^2 Ups = %.2f, min d_j^2 Ups = %.1e; min eigenvalue of scaled Ups\'\' = %.1e' % (st['cm'], st['cd'], st['hmin'], st['conv']))
        print('  G5(i) %.4f %.4f; (ii) %.4f %.4f; (iii) eigenvalues of Phi\'\'(z_S) on R^S in [%.4f, %.2f]; (iv) constant C needed: %.3f' % (st['i1'], st['i2'], st['ii1'], st['ii2'], st['iiilo'], st['iiiup'], st['iv']), flush=True)
    print('time %.0f s' % (time.time() - t00))
