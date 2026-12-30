#!/usr/bin/env python3
"""Numerical test of Lemma 4.4: winding number w(xi) = 1 - S(xi) with S = b/2-(M-m), and
F(s) = -int g0 w dxi - int_{dD} 2 p.n/(1+2|p|^2) dsigma, on random waves and non-circular analytic curves."""
import numpy as np
rng = np.random.default_rng(3)

def make(nw):
    th = rng.uniform(0, 2*np.pi, nw); ph = rng.uniform(0, 2*np.pi, nw); c = rng.normal(size=nw)
    k = np.stack([np.cos(th), np.sin(th)], 1)
    def jet(X):
        a = X@k.T + ph
        C, S = np.cos(a)*c, np.sin(a)*c
        u = C.sum(1); g = -(S[:, :, None]*k[None]).sum(1)
        h = -(C[:, :, None, None]*(k[:, :, None]*k[:, None, :])[None]).sum(1)
        return u, g, h
    return jet

def curve(mu, s, e, N):
    t = np.arange(N)*2*np.pi/N
    z = s*np.exp(1j*t)
    F = mu*(z + e*z**2/2 + 0.1*z**3)
    dF = mu*(1 + e*z + 0.3*z**2)*1j*z     # dF/dt
    sp = np.abs(dF)
    T = np.stack([dF.real, dF.imag], 1)/sp[:, None]
    n = np.stack([T[:, 1], -T[:, 0]], 1)
    X = np.stack([F.real, F.imag], 1)
    return t, X, T, n, sp

def test(mu, s, e, nw, N=400000, nxi=400):
    jet = make(nw)
    t, X, T, n, sp = curve(mu, s, e, N)
    u, g, H = jet(X)
    W = u**2 + 2*(g**2).sum(1)
    gradW = 2*u[:, None]*g + 4*np.einsum('nij,nj->ni', H, g)
    flux = np.sum(np.einsum('ni,ni->n', gradW, n)/W*sp)*2*np.pi/N
    corr = np.sum(-2*np.einsum('ni,ni->n', g*u[:, None], n)/W*sp)*2*np.pi/N        # -2 p.n/(1+2p^2) = -2 u g.n/W
    b = np.sum(np.sign(u) != np.sign(np.roll(u, -1)))
    # sample xi from density g0/(4 pi): |xi|^2 = s, P(|xi|^2<s)=1-1/(1+2s)
    U = rng.uniform(size=nxi); rr = np.sqrt((1/(1-U)-1)/2); aa = rng.uniform(0, 2*np.pi, nxi)
    ww = []; bad = 0
    for r, a in zip(rr, aa):
        xi = np.array([r*np.cos(a), r*np.sin(a)])
        # q = grad log v = p - xi  ; use the vector (g - u xi) which has direction sign(u)*(p-xi)
        q = (g - u[:, None]*xi)*np.sign(u)[:, None]
        # winding of p-xi on arcs of {u != 0}
        ang = np.arctan2(q[:, 1], q[:, 0])
        d = np.roll(ang, -1) - ang
        d = (d + np.pi) % (2*np.pi) - np.pi
        same = np.sign(u) == np.sign(np.roll(u, -1))
        w = np.sum(d[same])/(2*np.pi)       # pieces next to zeros are negligible for fine grids
        qt = np.einsum('ni,ni->n', q, T); qn = np.einsum('ni,ni->n', q, n)
        cr = same & (np.sign(qt) != np.sign(np.roll(qt, -1)))
        ma = np.sum(cr & (qt > 0) & (qn < 0)); mi = np.sum(cr & (qt < 0) & (qn < 0))
        S = b/2 - (ma - mi)
        if abs(w - (1 - S)) > 0.02: bad += 1
        ww.append(1 - S)
    ww = np.array(ww)
    est = -4*np.pi*ww.mean(); err = 4*np.pi*ww.std()/np.sqrt(nxi)
    L = sp.sum()*2*np.pi/N
    print(f"mu={mu} s={s} e={e} waves={nw}: b={b}, winding=1-S violated: {bad}/{nxi};  F={flux:.3f}  -int g0 w + corr = {est+corr:.3f} +- {err:.3f};  |dD|={L:.1f}, |corr|={abs(corr):.2f}")

for mu, s, e, nw in [(6, .8, .5, 5), (10, .7, .6, 9), (15, .9, .3, 30), (3, .5, .2, 3), (20, .8, .5, 50), (1.0, .5, 0., 4)]:
    test(mu, s, e, nw)
