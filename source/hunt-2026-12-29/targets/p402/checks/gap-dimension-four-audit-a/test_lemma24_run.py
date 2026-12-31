"""The backward construction of Lemma 2.4 executed on finite examples in d=2 (all sets are polygons).
Purpose: check of the bookkeeping (order of the factors, transposes, sections, inclusions (2.7)-(2.10), the constant),
for the construction of the text and for the second derivation of the audit.  Floating point; no part of any proof."""
import numpy as np, itertools, sys
from shapely.geometry import Polygon, MultiPoint
from shapely.affinity import affine_transform
rng = np.random.default_rng(5)

def lin(P, g):  # image of polygon under matrix g
    return affine_transform(P, [g[0, 0], g[0, 1], g[1, 0], g[1, 1], 0, 0])
def verts(P): return np.array(P.exterior.coords)[:-1]
def ball(r, n=64):
    t = 2*np.pi*np.arange(n)/n
    return Polygon(np.c_[r*np.cos(t), r*np.sin(t)])
def hull(pts): return MultiPoint(pts).convex_hull
def msum(P, Q):
    a, b = verts(P), verts(Q)
    return hull((a[:, None, :]+b[None, :, :]).reshape(-1, 2))
def halfplanes(P):
    v = verts(P); w = np.roll(v, -1, axis=0); e = w-v
    n = np.c_[e[:, 1], -e[:, 0]]; L = np.linalg.norm(n, axis=1); ok = L > 1e-14
    n = n[ok]/L[ok][:, None]; h = (n*v[ok]).sum(1); s = np.sign(h); s[s == 0] = 1
    return n*s[:, None], h*s
def gauge(pts, P):  # smallest lambda with pts in lambda P (P symmetric, contains 0 in the interior)
    n, h = halfplanes(P)
    return float(((np.atleast_2d(pts) @ n.T)/h).max())
def box(r1, r2): return np.array([[r1, r2], [r1, -r2], [-r1, r2], [-r1, -r2]])

def laws(ell, N, rho, kind):
    Xs = []
    for j in range(ell):
        L = []
        for a in range(N):
            t = rng.uniform(0.6, 1.6); u = rng.uniform()
            th = rho*rng.uniform(-1, 1); s = rng.choice([-1, 1])
            if kind == "axes":
                if u < .55: pass
                elif u < .8: th += np.pi/2
                else: th = rng.uniform(0, 2*np.pi)
            elif kind == "axes-clean":
                th += (np.pi/2)*rng.integers(0, 2)
            c, d = np.cos(th), np.sin(th)
            L.append(t*np.array([[c, -d], [d, c]]) @ np.diag([1, s]))
        Xs.append(np.array(L))
    return Xs

def products(Xs):
    """all products: Gs[i][x_1..x_i]=X_i^T...X_1^T,  Ys[i][x_{i+1}..x_l]=X_{i+1}...X_l"""
    ell = len(Xs); I = np.eye(2)
    Gs = [I.reshape(1, 2, 2)]; shp = [()]
    for i in range(ell):
        g = np.transpose(Xs[i], (0, 2, 1))
        Gs.append(np.einsum('nab,mbc->mnac', g, Gs[-1].reshape(-1, 2, 2)).reshape(-1, 2, 2))
    return Gs

def run(kind, ell, N, rho, B, Bt, theta, version):
    Xs = laws(ell, N, rho, kind)
    Gs = products(Xs)
    # <zeta, X_1...X_l u> = <G_l zeta, u>
    F = np.einsum('za,nba,ub->nzu', B, Gs[ell], Bt)
    tau = 4*rho
    E = np.abs(F).max(axis=(1, 2)) <= tau
    if E.sum() == 0: return None
    E = E.reshape((N,)*ell)
    R = 3*max(np.linalg.norm(G, 2) for G in Gs[ell][:2000])*np.abs(B).max()*2+3
    big, small = ball(R), ball(rho)
    idx = lambda S: np.flatnonzero(S.reshape(-1))
    g = [np.transpose(x, (0, 2, 1)) for x in Xs]      # g_{j+1}=X_{j+1}^T, 0-based list
    cal, Z, c, GG, P = [None]*(ell+1), [None]*(ell+1), [None]*(ell+1), [None]*ell, [None]*(ell+1)
    cal[ell] = E; P[ell] = E.mean()
    def W(S, i):    # hull of the differences of the values of G_i b on S, plus the small ball
        pts = np.einsum('nab,zb->nza', Gs[i][idx(S)], B)
        per_b = [pts[:, k]-pts[0, k] for k in range(4)]
        H = [verts(h) if h.geom_type == 'Polygon' else np.array(h.coords) for h in (hull(q) for q in per_b)]
        D = np.vstack([(q[:, None]-q[None, :]).reshape(-1, 2) for q in H])
        return hull(np.vstack([D, verts(small)]))
    c[ell] = Gs[ell][idx(E)[0]]
    if version == "text":
        # Z(1)={|<z,u>|<=rho, u in Bt}; 2 tau/rho in the place of 2 rho^{-e}
        n = Bt/np.linalg.norm(Bt, axis=1)[:, None]; h = 2*tau/np.linalg.norm(Bt, axis=1)
        Q = big
        for k in range(4):
            t = np.array([-n[k, 1], n[k, 0]])
            strip = Polygon([n[k]*h[k]+9*R*t, n[k]*h[k]-9*R*t, -n[k]*h[k]-9*R*t, -n[k]*h[k]+9*R*t]); Q = Q.intersection(strip)
        Z[ell] = msum(Q, small).intersection(big)
    else: Z[ell] = W(E, ell)
    worst = dict(c1=0, c2=0, c8=0, c9=0)
    for i in range(ell-1, -1, -1):
        up = cal[i+1].reshape((N**i, N)); pup = P[i+1]      # up[x,(g)]
        S = up.mean(1) >= pup/2-1e-15
        K = big; m = 0; used = []
        def GGof(S): return [a for a in range(N) if (S & up[:, a]).mean() >= pup/4*S.mean()-1e-15]
        def cut(K, S, a):
            if version == "text": return K.intersection(lin(Z[i+1], np.linalg.inv(g[i][a])))
            return W(S & up[:, a], i)
        if version != "text": K = W(S, i)
        first = True
        while True:
            G0 = GGof(S); assert len(G0) > 0
            pick = None
            if first and version != "text": pick = G0[0]
            else:
                for a in G0:
                    if cut(K, S, a).area < theta*K.area: pick = a; break
                if pick is None and m == 0: pick = G0[0]
            if pick is None: break
            K = cut(K, S, pick); S = S & up[:, pick]; m += 1; first = False
        cal[i] = S.reshape((N,)*i) if i else S.reshape(1); P[i] = S.mean(); GG[i] = G0
        Z[i] = msum(lin(K, 2*np.eye(2)), small).intersection(big) if version == "text" else K
        vals = Gs[i][idx(S)]; c[i] = vals[0]
        # (2.7) first part
        worst['c1'] = max(worst['c1'], gauge(np.einsum('nab,zb->nza', vals-c[i], B).reshape(-1, 2), Z[i]))
        # (2.8)  g Z_i in (C/theta) Z_{i+1}
        worst['c8'] = max(worst['c8'], max(gauge(verts(Z[i]) @ g[i][a].T, Z[i+1]) for a in G0)*theta)
        # (2.9) second part: a common value G with g G in c_{i+1}+Hom(B,Z_{i+1})
        for a in G0:
            common = idx(S & up[:, a]); assert len(common) > 0
            G = Gs[i][common[0]]
            worst['c9'] = max(worst['c9'], gauge((g[i][a] @ G-c[i+1]) @ B.T and None if False else ((g[i][a] @ G-c[i+1]) @ B.T).T, Z[i+1]))
        assert Z[i].area <= 60*Z[i+1].area, "volume"
    # (2.7) second part along chains, sampled
    lam = 0
    for i in range(ell):
        for _ in range(200):
            Y = np.eye(2)
            for j in range(ell-1, i-1, -1): Y = Xs[j][rng.choice(GG[j])] @ Y
            lam = max(lam, np.abs(verts(Z[i]) @ Y @ Bt.T).max()/(2*tau+rho*np.abs(Bt).max()*2)*theta**(ell-i)/6.**(ell-i))
    worst['c2'] = lam
    # stable step
    ratio = [Z[i+1].area/Z[i].area for i in range(ell)]
    i = int(np.argmin(ratio)); q = ratio[i]
    L1 = max(gauge(verts(Z[i+1]) @ np.linalg.inv(g[i][a]).T, Z[i]) for a in GG[i])
    L2 = max(gauge(verts(Z[i]) @ g[i][a].T, Z[i+1]) for a in GG[i]); L = max(L1, L2, 1)
    nrm = [np.linalg.norm(g[i][a], 2) for a in GG[i]]
    a, b = GG[i][int(np.argmin(nrm))], GG[i][int(np.argmax(nrm))]
    h = np.linalg.inv(g[i][a]) @ g[i][b]; T = np.eye(2)-h; r0 = abs(1-np.linalg.norm(h, 2))
    lamG = gauge((c[i] @ B.T).T, Z[i])
    inner = gauge((T @ c[i] @ B.T).T, Z[i])
    assert inner <= 4*L*L+1e-6, ("(1-h)G_* in Hom(B,4L^2 Z)", inner, L)
    assert gauge(verts(Z[i]) @ h.T, Z[i]) <= L*L+1e-6
    CH = 4*L*L*(2*L*L+abs(np.trace(T)))/abs(np.linalg.det(T))        # Cayley-Hamilton bound for d=2: T^{-1}=(tr T - T)/det T
    assert lamG <= CH+1e-6, ("constant", lamG, CH)
    # final statement on the product event
    ok = 0; fin = 0
    vi = Gs[i][idx(cal[i])]
    for _ in range(3000):
        Y = np.eye(2)
        for j in range(ell-1, i-1, -1): Y = Xs[j][rng.choice(GG[j])] @ Y
        G = vi[rng.integers(len(vi))]
        fin = max(fin, np.abs((G @ B.T).T @ Y @ Bt.T).max())
    prob = P[i]*np.prod([len(GG[j])/N for j in range(i, ell)])
    return dict(PE=round(float(P[ell]), 4), i=i, ratio=round(q, 2), L=round(L, 2), r0=round(r0, 3), c1=round(worst['c1'], 3), c8=round(worst['c8'], 3),
                c9=round(worst['c9'], 3), chain=round(worst['c2'], 4), lamG=round(lamG, 2), CHbound=round(CH, 1), final_over_rho=round(fin/rho, 2), prob=float('%.3g' % prob))

if __name__ == "__main__":
    for rho in (1e-3, 1e-5):
        boxes = {"segments e1|e2": (box(1, rho), box(rho, 1)), "two scales": (box(1, rho**.6), box(rho, rho**.4)), "short": (box(rho**.3, rho), box(rho, rho**.2))}
        for name, (B, Bt) in boxes.items():
            for kind, ell, N in (("axes", 3, 24), ("axes-clean", 4, 12), ("axes", 4, 14)):
                for version in ("text", "second"):
                    res = [run(kind, ell, N, rho, B, Bt, 0.25, version) for _ in range(3)]
                    for r in res:
                        if r is not None: print("rho=%.0e %-15s %-10s l=%d %-6s" % (rho, name, kind, ell, version), r)
