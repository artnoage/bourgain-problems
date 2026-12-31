"""Second derivation of Lemma 3.1 / 3.2.  At a point M where the active set is locally constant the KKT equations give
   D2V(M)[xi,xi] = || h_xi - g ||^2_{L2(nu_M)} (variance) + delta * sum_{chi in Act/+-} r_chi * thetadot_chi^2  >= dist(h_xi, span{1, chi, conj chi})^2
                 >= || h_xi - E_M h_xi ||^2 .
Compare: finite differences of V, the KKT formula, the distance to the linear span, the conditional expectation.
Also the trace over the basis (e_a, i e_a) against |A|(1 - omega(M)), i.e. the inequality u' >= (kappa^2/2) ell (1 - E omega)."""
import numpy as np
from lib3 import *

rng = np.random.default_rng(11)


def kkt(G, nu, lam, delta, hx):
    """returns the KKT value of D2V[xi,xi] ; lam: dual variables, density ~ exp(h - Re sum lam chi)"""
    sup = [k for k in range(G.n) if abs(lam[k]) > 1e-9]
    if not sup:
        f = hx - (nu * hx).sum()
        return (nu * f * f).sum(), 0.0
    # use one of chi, -chi: combine (Re(lam chi) for chi and -chi are functions of the same two real functions)
    rep, r, th = [], [], []
    seen = set()
    for k in sup:
        if k in seen:
            continue
        seen |= {k, int(G.neg[k])}
        l = lam[k] + (np.conj(lam[G.neg[k]]) if G.neg[k] != k else 0)
        if G.neg[k] == k:
            l = l.real + 0j
        rep.append(k)
        r.append(abs(l))
        th.append(np.angle(l))
    rad = [(np.exp(1j * t) * G.T[k]).real for k, t in zip(rep, th)]         # radial functions
    tan = [(1j * np.exp(1j * t) * G.T[k]).real for k, t in zip(rep, th)]    # tangential
    cov = lambda a, b: (nu * a * b).sum() - (nu * a).sum() * (nu * b).sum()
    s = len(rep)
    F = rad + [t for t, k in zip(tan, rep) if G.neg[k] != k]
    ti = [i for i, k in enumerate(rep) if G.neg[k] != k]
    m = len(F)
    C = np.array([[cov(a, b) for b in F] for a in F])
    b = np.array([cov(a, hx) for a in F])
    # unknown: x = (rdot_i, r_i thetadot_i);  Cov(rad_i, h - g) = 0,  Cov(tan_i, h - g) = delta * thetadot_i = (delta/r_i) x
    P = np.zeros((m, m))
    for j, i in enumerate(ti):
        P[s + j, s + j] = delta / r[i]
    x = np.linalg.lstsq(C + P, b, rcond=None)[0]
    g = sum(xx * f for xx, f in zip(x, F))
    d = hx - g
    return cov(d, d) + sum(delta / r[i] * x[s + j] ** 2 for j, i in enumerate(ti)), m


print('group, delta: max rel. error KKT vs finite differences, min D2V/dist^2, min dist^2/cond^2, min trace/|A|(1-omega), tests')
for mods, delta in [((2, 2, 2), .3), ((2, 2, 2, 2), .25), ((3, 3), .3), ((5,), .3), ((6,), .3), ((4, 2), .3), ((9,), .25),
                    ((3, 3, 2), .2), ((12,), .25)]:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    err, r1, r2, r3, cnt = 0, np.inf, np.inf, np.inf, 0
    for rep in range(25):
        A = sorted(rng.choice(nz, size=rng.integers(2, len(nz) + 1), replace=False))
        M = rng.choice([1., 2.]) * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))) / np.sqrt(len(A))
        TA = G.T[A]
        h = (M @ TA).real
        nu, lo, up, lam = V(G, h, delta)
        c = np.abs(G.hat(nu))
        act = [k for k in nz if c[k] >= delta - 1e-8]
        lm = [abs(lam[k] + (np.conj(lam[G.neg[k]]) if G.neg[k] != k else 0)) for k in act]
        gapA = min([1.] + [delta - c[k] for k in nz if k not in act] + lm)
        if gapA < 1e-2:
            continue                       # too near to a change of the active set for finite differences
        U = G.gen(act)
        tr = 0
        for a in A:
            for hx in (G.T[a].real, -G.T[a].imag):
                tr += kkt(G, nu, lam, delta, hx)[0]
        EA, _ = cond_exp(G, nu, U, TA)
        om = (nu * np.abs(EA) ** 2).sum() / len(A)
        if len(A) * (1 - om) > 1e-6:
            r3 = min(r3, tr / (len(A) * (1 - om)))
        for _ in range(3):
            xi = rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))
            xi /= np.abs(xi).sum()
            hx = (xi @ TA).real
            s = 2e-3
            a = V(G, h + s * hx, delta)
            b = V(G, h - s * hx, delta)
            fd = (a[2] + b[2] - 2 * up) / s ** 2
            q, m = kkt(G, nu, lam, delta, hx)
            err = max(err, abs(fd - q) / max(q, 1e-3))
            B = np.array([np.ones(G.n)] + [f for k in act for f in (G.T[k].real, G.T[k].imag)])
            w = np.sqrt(nu)
            co = np.linalg.lstsq((B * w).T, hx * w, rcond=None)[0]
            dist = (nu * (hx - co @ B) ** 2).sum()
            E1, _ = cond_exp(G, nu, U, hx[None, :].astype(complex))
            ce = (nu * (hx - E1[0].real) ** 2).sum()
            if dist > 1e-5:
                r1 = min(r1, q / dist)
            if ce > 1e-5:
                r2 = min(r2, dist / ce)
            cnt += 1
    print(mods, delta, f'{err:.1e}  {r1:.5f}  {r2:.5f}  {r3:.5f}  {cnt}')
