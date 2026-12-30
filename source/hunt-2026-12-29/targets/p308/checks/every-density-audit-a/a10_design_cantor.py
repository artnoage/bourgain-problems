# Sections 7.2-7.4 on an explicit nowhere dense set of positive measure (fat Cantor set D in (-3.4,3.4), depth 22), E = 0, 0.4, 3.9:
# (i) find odd q and a in D with G_q(a) in D; (ii) all different functions v0_x(nu,u) (found by enumeration of a box);
# (iii) fraction of (nu,u) in [0,t]x[-t,t] with some value outside D: must tend to 0 for t -> 0 (Lemma 7.3);
# (iv) with nu fixed: smallest singular values of A0 on V°* for the admissible u (the set U of 7.4), L = 100 is out of reach here, L = 12, 16.
import numpy as np, math, sys
import scipy.sparse as sp, scipy.sparse.linalg as sla
from geom import Shape, nb, CORN
rng = np.random.default_rng(11)
def cantor(depth, lo=-3.4, hi=3.4):
    g = [0.45*0.55**(n) for n in range(depth)]
    return lo, hi, g
def member(y, C):
    lo0, hi0, g = C
    y = np.asarray(y, float); lo = np.full(y.shape, lo0); hi = np.full(y.shape, hi0); ok = (y >= lo0) & (y <= hi0)
    for gn in g:
        mid = (lo+hi)/2; h = gn*(hi-lo)/2
        ok &= abs(y-mid) >= h
        left = y < mid
        hi = np.where(left, mid-h, hi); lo = np.where(left, lo, mid+h)
    return ok
C = cantor(22)
meas = 6.8*np.prod([1-g for g in C[2]])
print('Cantor set of measure %.3f in (-3.4,3.4)' % meas)
def dens(y, r, n=4000): return member(y+rng.uniform(-r, r, n), C).mean()
for E in (0.0, 0.4, 3.9):
    lo, hi = max(-3.4, E-4+1e-3), min(3.4, E+4-1e-3)
    found = None
    for q in range(3, 400, 2):
        a = rng.uniform(lo, hi, 20000); a = a[member(a, C)]
        th = np.arccos((E-a)/4); G = a-4*np.sin(th)*np.tan(q*th/2)
        k = member(G, C) & (abs(a-E) > 0.05)
        cand = [(min(dens(x, 1e-3), dens(y, 1e-3), dens(x, 1e-5), dens(y, 1e-5)), x, y) for x, y in list(zip(a[k], G[k]))[:200]]
        cand = [z for z in cand if z[0] > 0.97]
        if cand:
            cos = [min(abs(math.cos(math.acos((E-x)/4)*(j-q/2))) for j in range(q+1)) for _, x, y in cand]
            i = int(np.argmax(cos)); found = (q, cand[i][1], cand[i][2], cos[i], cand[i][0]); break
    q, a, a2, mc, dn = found
    th = math.acos((E-a)/4); Cj = np.array([math.cos(th*(j-q/2)) for j in range(q)])
    s = [np.sign(Cj[j]*Cj[(j+1) % q]) for j in range(q)]
    f = np.array([0.5*sum((-1)**i*s[(j+i) % q] for i in range(q)) for j in range(q)])
    types = set()
    for x in [(i, j) for i in range(-3*q-4, 3*q+5) for j in range(-3*q-4, 3*q+5)]:
        j = (x[0]+x[1]+1) % q; r = max(abs(x[0]), abs(x[1]))
        types.add((j,)+tuple(max(abs(y[0]), abs(y[1]))-r for y in nb(x)))
    types = sorted(types)
    def val(tp, nu, u):
        j = tp[0]; out = 0
        for d, dj in zip(tp[1:], [y[0]+y[1] for y in nb((0, 0))]):
            jj = (j+dj) % q
            out = out-np.exp(-nu*d)*Cj[jj]/Cj[j]*np.exp(u*(f[jj]-f[j]))
        return E+out
    v00 = np.array([val(tp, 0.0, 0.0) for tp in types])
    assert np.all(np.minimum(abs(v00-a), abs(v00-a2)) < 1e-9)
    fr = []
    for t in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        nu, u = rng.uniform(0, t, 20000), rng.uniform(-t, t, 20000); ok = np.ones(20000, bool)
        for tp in types: ok &= member(val(tp, nu, u), C)
        fr.append(1-ok.mean())
    print('E %.1f: q %d a %.6f G_q(a) %.6f (density >= %.3f at 1e-3, 1e-5) min|C_j| %.3f; %d types (bound %d); fraction of (nu,u) with a value outside D, t=1e-1..1e-6: %s'
          % (E, q, a, a2, dn, mc, len(types), 81*q, ' '.join('%.3f' % z for z in fr)))
