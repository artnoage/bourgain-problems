"""Tests for Step 3 of Prop. 18 and for its dual version, in random words of Moebius maps (double precision; all recursions used are contracting).
(A) angle transport at y_i (text) and at x_i (dual proof): exact, no factor 1/r per step;
(B) noisy backward induction: at each step the space is replaced by one whose direction at y_i (resp. x_i) is changed by at most eta; the
    total angle error must stay <= (m-i) eta although every letter has norm ||e~|| ||e~^-1|| ~ r^-2;
(C) transversality: Sigma containing F(y,n^perp) and nearly v(x): dist(D_y n, Sigma) >= c(|x-y|)  (formula: s = a D_y n + b v(y), b/a = 2<z,n>);
(D) a naive propagation (only y_i in L'^[eps] instead of v(y_i) in L') loses a factor ~1/r per step."""
import numpy as np
from moeb import *
rng = np.random.default_rng(5)
B = np.zeros((5, 5)); B[3, 4] = B[4, 3] = 1.; B[:3, :3] = -2*np.eye(3)          # the form
def unit(v): return v/np.linalg.norm(v)
def tilde(g):
    """linear map of R^5 with g~ v(x) = |g'(x)|^-1 v(g x): determined by 5 points"""
    P = [g.q+v for v in (np.array([1., 0, 0]), np.array([0, 1., 0]), np.array([0, 0, 1.]), np.array([-1., 0, 0]), np.array([.3, -.5, .8]))]
    A = np.array([V(x) for x in P]).T; Bm = np.array([V(g(x))*((x-g.q)@(x-g.q))/g.lam for x in P]).T
    return Bm@np.linalg.inv(A)
def orthb(M):
    u, s, _ = np.linalg.svd(np.array(M).T, full_matrices=False); return u[:, s > 1e-13*s[0]]
def dirn(L, x):
    """direction of the 3-space L (orthonormal columns, v(x) in L) at x"""
    f = L.T@(B@V(x)); u, s, vt = np.linalg.svd(f[None, :]); K = L@vt[1:].T        # kernel of B(v(x),.) in L, contains v(x)
    # K = R v(x) + D_x R e : the last coordinate removes v(x)
    c = K[4]; w = K@np.array([-c[1], c[0]]) if np.abs(c).max() > 1e-14 else K[:, 0]
    return unit(w[:3])
def space(y, n, x): return orthb([V(y), D(y, n), V(x)])
def dpm(a, b): return min(np.linalg.norm(a-b), np.linalg.norm(a+b))
def dist(w, L): return np.linalg.norm(w-L@(L.T@w))
worst = dict(A1=0, A2=0, B1=0, B2=0, C=9e9)
naive = []
for trial in range(300):
    r = 10**rng.uniform(-2.5, -1.5); m = 14
    # letters with random p, q in the unit ball, word condition |p_{i+1}-q_i| >= .4
    let = []
    while len(let) < m:
        p, q = rng.uniform(-1, 1, 3), rng.uniform(-1, 1, 3)
        if let and np.linalg.norm(p-let[-1].q) < .4: continue
        let.append(Mob(p, r*rng.uniform(.5, 2), orth(rng), q))
    y = [None]*(m+1); n = [None]*(m+1); x = [None]*(m+1)
    while True:
        y0 = rng.uniform(-1, 1, 3)
        if np.linalg.norm(y0-let[0].p) > .4: break
    y[0] = y0; n[0] = unit(rng.normal(size=3))
    for i in range(m):
        e = let[i]; y[i+1] = e.inv()(y[i]); n[i+1] = e.O.T@(R(e.p-y[i])@n[i])
    while True:
        xx = rng.uniform(-1, 1, 3)
        if np.linalg.norm(xx-y[m]) > .4: break
    x[m] = xx
    for i in range(m-1, -1, -1): x[i] = let[i](x[i+1])
    Ls = [space(y[i], n[i], x[i]) for i in range(m+1)]; d = [R(x[i]-y[i])@n[i] for i in range(m+1)]
    for i in range(m):
        e = let[i]; te = tilde(e)
        f = unit(rng.normal(size=3)); L = space(y[i+1], f, rng.uniform(-1, 1, 3)); Lt = orthb((te@L).T)
        worst['A1'] = max(worst['A1'], abs(dpm(dirn(Lt, y[i]), n[i])-dpm(f, n[i+1])))
        L = space(x[i+1], f, rng.uniform(-1, 1, 3)); Lt = orthb((te@L).T)
        worst['A2'] = max(worst['A2'], abs(dpm(dirn(Lt, x[i]), d[i])-dpm(f, d[i+1])))
    # (B) noisy induction
    eta = 1e-5; f = n[m]; g = d[m]
    for i in range(m-1, -1, -1):
        e = let[i]; te = tilde(e)
        L0 = orthb((te@space(y[i+1], f, x[i+1])).T); f = unit(dirn(L0, y[i])+eta*unit(rng.normal(size=3))*rng.uniform())
        worst['B1'] = max(worst['B1'], dpm(f, n[i])/((m-i)*eta))
        L0 = orthb((te@space(x[i+1], g, y[i+1])).T); g = unit(dirn(L0, x[i])+eta*unit(rng.normal(size=3))*rng.uniform())
        worst['B2'] = max(worst['B2'], dpm(g, d[i])/((m-i)*eta))
    # (C)
    for _ in range(50):
        yy, xx = rng.uniform(-1, 1, 3), rng.uniform(-1, 1, 3)
        if np.linalg.norm(xx-yy) < .1: continue
        nn = unit(rng.normal(size=3)); u = np.linalg.svd(nn[None, :])[2][1:]
        S = orthb([V(yy), D(yy, u[0]), D(yy, u[1]), V(xx)+1e-3*rng.normal(size=5)])
        worst['C'] = min(worst['C'], dist(D(yy, nn), S)*(1+1/np.linalg.norm(xx-yy)))
    # (D) naive: move L by a small rotation (not fixing v(y)), push forward, measure dist(v(y_i), L)
    L = Ls[m]; Q_, _ = np.linalg.qr(np.eye(5)+1e-7*rng.normal(size=(5, 5))); L = orthb((Q_@L).T); a = dist(V(y[m]), L)
    fac = []
    for i in range(m-1, m-4, -1):
        L = orthb((tilde(let[i])@L).T); b = dist(V(y[i]), L); fac.append(b/a*r); a = b
        if b > 1e-2: break
    naive.append(fac[0])
print('(A) | |dir(e~L,y_i)-n_i| - |dir(L,y_{i+1})-n_{i+1}| |  max over words:', worst['A1'])
print('    the same at x_i with d_i = R_{x_i-y_i} n_i (dual proof):          ', worst['A2'])
print('(B) max |dir(L_i\',y_i)-n_i| / ((m-i) eta) in the noisy induction:', worst['B1'], '; dual version at x_i:', worst['B2'])
print('(C) min dist(D_y n, Sigma) (1+1/|x-y|):', worst['C'])
print('(D) naive propagation: dist(v(y_i),L_i)/dist(v(y_{i+1}),L_{i+1}) * r: median, 90%:', np.median(naive), np.quantile(naive, .9))
