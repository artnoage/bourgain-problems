"""Lemma 3.3 by linear programming: v_2 = 0, window [-h,h]*3 (W = [-h-t, 2h-t]), hat b in [0,4/3].
For a prescribed omega the admissible weights are d = 1-hat b 1_W with int_{|v|<=r}|d| <= 2 omega r (r<=h).
Maximise Re(e^{-i th} Phi) subject to D <= D0, for a family of D0, th; report sup |E(F-F(z))|^2/E|F-F(z)|^2
relative to omega + sqrt(w/h).  zeta includes points extremely close to the real axis."""
import numpy as np
from scipy.optimize import linprog
import sys, itertools
rng = np.random.default_rng(1)

def grid(h, w, xi, eta, W):
    pts = [np.array([W[0], W[1], 0.0, -h, h])]
    for c, s in ((0.0, w), (xi, max(eta, 1e-7*h))):
        t = np.concatenate([[0], np.geomspace(s*1e-2, 4*h, 70)])
        pts += [c+t, c-t]
    g = np.unique(np.concatenate(pts))
    g = g[(g >= W[0]) & (g <= W[1])]
    return g

def cell_int(F, a, b):
    # exact integral of antiderivative
    return F(b)-F(a)

def ratio(om, w, h, xi, eta):
    W = (-1.37*h, 1.63*h)
    g = grid(h, w, xi, eta, W)
    a, b = g[:-1], g[1:]
    L = b-a
    zeta = xi+1j*eta*(1.0001 if (xi==0 and abs(eta-w)<1e-12) else 1)
    iw = 1j*w
    # integrals over each cell (hat b const on cells)
    def lg(z, x): return np.log(x-z)    # branch: x real, z in upper half plane -> continuous
    I1 = (lg(zeta, b)-lg(zeta, a)-(lg(iw, b)-lg(iw, a)))/(zeta-iw)      # 1/((v-iw)(v-zeta))
    I2 = (np.angle(b-zeta)-np.angle(a-zeta))/eta                        # 1/|v-zeta|^2 : arg increases? sign fixed below
    I2 = np.abs(I2)
    n = len(L)
    # variables bh (n), t (n) >= |1-bh|
    # constraint for r at grid radii: sum_{cells in [-r,r]} t L <= 2 om r
    radii = np.unique(np.abs(g)); radii = radii[(radii > 0) & (radii <= h*(1+1e-12))]
    rows = []; rhs = []
    for r in radii:
        inside = (a >= -r-1e-15) & (b <= r+1e-15)
        if inside.any():
            rows.append(np.concatenate([np.zeros(n), np.where(inside, L, 0)])); rhs.append(2*om*r)
    I = np.eye(n)
    A = np.vstack([np.array(rows), np.hstack([I, -I]), np.hstack([-I, -I])])
    B = np.concatenate([rhs, np.ones(n), -np.ones(n)])
    bounds = [(0, 4/3)]*n+[(0, 1)]*n
    best = 0
    # range of D
    c0 = np.concatenate([I2, np.zeros(n)])
    rmin = linprog(c0, A_ub=A, b_ub=B, bounds=bounds, method='highs')
    if rmin.status != 0: return None
    Dmin = rmin.fun
    Dmax = linprog(-c0, A_ub=A, b_ub=B, bounds=bounds, method='highs').fun*-1
    for D0 in np.geomspace(max(Dmin, 1e-12)*1.0001, Dmax, 7):
        for th in np.linspace(0, 2*np.pi, 9)[:-1]:
            c = -np.concatenate([np.real(np.exp(-1j*th)*I1), np.zeros(n)])
            r = linprog(c, A_ub=np.vstack([A, c0]), b_ub=np.concatenate([B, [D0]]), bounds=bounds, method='highs')
            if r.status == 0:
                bh = r.x[:n]
                Phi = np.sum(bh*I1); D = np.sum(bh*I2)
                Zp = np.sum(bh*(np.arctan(b/w)-np.arctan(a/w)))/np.pi
                val = (w/(np.pi*Zp))*abs(Phi)**2/D
                best = max(best, val)
    return best

res = []
for om in (0.01, 0.003):
    for wh in (1/16, 1e-2, 1e-3, 1e-4):
        h = 1.0; w = wh*h
        for xi in (0.0, 0.3*w, w, 10*w, 0.1*h, 0.2*h, 0.9*h, 1.5*h, 3*h):
            for eta in (1e-6*h, 0.1*om*(abs(xi)+w), om*(abs(xi)+w), w, 0.1*h, 2*h):
                r = ratio(om, w, h, xi, eta)
                if r is None: continue
                res.append((r/(om+np.sqrt(wh)), om, wh, xi, eta, r))
res.sort(reverse=True)
print('cases', len(res))
for r in res[:8]: print(['%.3g' % x for x in r])
