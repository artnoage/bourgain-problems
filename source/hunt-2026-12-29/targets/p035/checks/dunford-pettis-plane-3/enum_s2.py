#!/usr/bin/env python3
"""
End-to-end enumeration of Theorem S in a toy model: ALL J are enumerated, all probabilities are exact sums.

Law: f_{k,i}(t,y) = g_{k,i}(y) (static, 1-Lipschitz, piecewise linear), U_J = int psi(sum g') + bad parts,
     psi = truncation to [-2,2];  bad part of the label (k,i): B_{k,i}(t,y) = h sin(om (t-t0)) chi_{k,i}(y), |h chi'| <= 1,
     slope h*om along the strands in supp chi >> eta_S.   So W_J is bad on supp chi_{k,i} whenever i_k = i, although P(i_k=i) is tiny.
     In some runs chi_{k,i} = 1 everywhere (H_{k,i} is empty).
Then:  S-events, F-events, admissible points, N_{k,i}, K_p(J), d_{k,i}, partition of unity, Ref, kept points, What exactly as in S.0-S.3.
Checks: (S1) for all points and all (k,i); (S2) for all J and all pairs of kept points; (S3) on each T_r;
        K_p(J) subset {k} up to 4 nu3/nu2^2.
"""
import sys, math, itertools
import numpy as np
from lp_s2 import Strand, nrm, TH, I0, I1

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
q = 5
nlab = 3                      # labels 1..3 and 0 in each group
ETAS = TH
KAP = 0.5
nu2, nu3 = 0.05, 2e-4
prob = np.zeros((q, nlab+1)); prob[:, 0] = .5
for k in range(q):
    p = np.array([1.0, 10**rng.uniform(-7, -5), 10**rng.uniform(-7, -5)])      # one common, two very rare labels
    prob[k, 1:] = .5*p/p.sum()
Js = np.array(list(itertools.product(range(nlab+1), repeat=q)))
PJ = np.prod([prob[k, Js[:, k]] for k in range(q)], axis=0)
nJ = len(Js)
index = {tuple(J): n for n, J in enumerate(Js)}
off = np.array([[index[tuple(np.where(np.arange(q) == k, 0, J))] for k in range(q)] for J in Js])

T = np.linspace(I0, I1, 201)
ygrid = np.linspace(-6, 6, 2401)
dy = ygrid[1]-ygrid[0]
# static functions: common labels almost flat, rare labels arbitrary 1-Lipschitz
gp = np.zeros((q, nlab+1, len(ygrid)-1))
for k in range(q):
    gp[k, 1] = 0.02*np.sign(np.sin(rng.uniform(5, 50)*ygrid[:-1]+rng.uniform(0, 6)))
    for i in (2, 3):
        cut = np.sort(rng.uniform(-6, 6, rng.integers(2, 30)))
        sg = rng.choice([-1, 1], len(cut)+1)
        gp[k, i] = sg[np.searchsorted(cut, ygrid[:-1])]
g = np.concatenate([np.zeros((q, nlab+1, 1)), np.cumsum(gp, axis=2)*dy], axis=2)
g -= g[:, :, len(ygrid)//2][:, :, None]

def chi_fun():
    u = rng.random()
    if u < .25:
        return np.ones(len(ygrid)), rng.uniform(.05, .5)      # bad everywhere: H empty
    # bad outside of some gaps (the gaps contain the non exceptional strands)
    c = np.sort(rng.uniform(-5, 5, rng.integers(1, 5))); wid = rng.uniform(.02, .6, len(c)); slope_h = 1.0
    dist = np.min(np.abs(ygrid[:, None]-c[None, :])-wid[None, :], axis=1)
    if u < .6:
        dist = -dist                                           # bad inside of some bands
    h = rng.uniform(.02, .5)
    return np.clip(dist/h, 0, 1), h
bad = {}
for k in range(q):
    for i in (2, 3):
        if rng.random() < .8:
            chi, h = chi_fun()
            bad[(k, i)] = (chi, h, rng.uniform(5, 40), rng.uniform(-5, 5))

strands = []
for _ in range(26):
    strands.append(Strand(rng, rng.uniform(-4.5, 4.5), 0.0, True))
for _ in range(10):                                            # pairs of nearby strands
    s = strands[rng.integers(26)]
    strands.append(Strand(rng, s(0.0)+10**rng.uniform(-3, -1), 0.0, True))
cross = []                                                     # (steep strand, time index)
class Line:
    def __init__(self, t0, y0, b): self.t0, self.y0, self.b = t0, y0, b
    def __call__(self, t): return self.y0+self.b*(t-self.t0)
for (k, i), (chi, h, om, ph) in bad.items():
    z0 = chi == 0
    edge = [a for a in range(1, len(ygrid)-1) if z0[a] and (not z0[a+1] or not z0[a-1]) and abs(ygrid[a]) < 4]
    for a in (rng.choice(edge, min(3, len(edge)), replace=False) if edge else []):
        ta = int(rng.integers(20, len(T)-20))
        strands.append(Line(T[ta], ygrid[a], 0.0))
        cross.append((len(strands)-1, ta, 0))
        for b in (2*TH, -2*TH):
            strands.append(Line(T[ta], ygrid[a], b)); cross.append((len(strands)-1, ta, 1))
nW = len(strands)
YW = np.array([[s(t) for t in T] for s in strands])            # nW x nT
# W_J at the nodes (w,t) of all strands
W = np.zeros((nJ, nW, len(T))); FJ = np.zeros((nJ, nW, len(T)))
gW = np.array([[[np.interp(YW[w], ygrid, g[k, i]) for w in range(nW)] for i in range(nlab+1)] for k in range(q)])   # q x lab x nW x nT
sup_lat = 0
Abar = 0
for n, J in enumerate(Js):
    s = sum(gp[k, J[k]] for k in range(q))
    U = np.concatenate([[0], np.cumsum(np.clip(s, -2, 2))*dy]); U -= U[len(ygrid)//2]
    f = sum(g[k, J[k]] for k in range(q))
    w0 = U-f
    W[n] = np.interp(YW, ygrid, w0)
    lat = np.full(len(ygrid)-1, 0.0)
    for k in range(q):
        if (k, J[k]) in bad:
            chi, h, om, ph = bad[(k, J[k])]
            W[n] += h*np.sin(om*(T[None, :]-ph))*np.interp(YW, ygrid, chi)
            lat += h*np.abs(np.diff(chi))/dy
    Abar = max(Abar, (np.abs(np.clip(s, -2, 2))+lat).max())
    FJ[n] = sum(gW[k, J[k]] for k in range(q))
print('Abar of the toy law =', round(Abar, 3), ' #J =', nJ)

# points
pts = []
for w in range(nW):
    for a in rng.choice(len(T), 6, replace=False):
        pts.append((w, a, 0.0))
    for a in rng.choice(len(T), 4, replace=False):
        pts.append((w, a, 10**rng.uniform(-2, 0)))
for w, a, steep in cross:
    pts.append((w, a, 0.0))
    if steep:
        for _ in range(3): pts.append((w, a, 10**rng.uniform(-2, 0)))
nP = len(pts)
def Sset(z):
    w, a, D = pts[z]
    b = ETAS*np.maximum(np.abs(T-T[a]), D)
    return np.all(np.abs(W[:, w, :]-W[:, w, a][:, None]) <= b[None, :]+1e-12, axis=1)
def Fset(z):
    w, a, D = pts[z]
    b = KAP*np.maximum(np.abs(T-T[a]), D)
    inc = np.abs(gW[:, :, w, :]-gW[:, :, w, a][:, :, None])        # q x lab x nT
    tot = sum(inc[k, Js[:, k]] for k in range(q))                  # nJ x nT
    ok = np.zeros(nJ, bool)
    for k0 in range(q):
        ok |= np.all(tot-inc[k0, Js[:, k0]] <= b[None, :]+1e-12, axis=1)
    return ok
S = np.array([Sset(z) for z in range(nP)]); F = np.array([Fset(z) for z in range(nP)])
cond = np.zeros((q, nlab+1, nJ))
for k in range(q):
    for i in range(nlab+1):
        m = Js[:, k] == i
        cond[k, i, m] = PJ[m]/PJ[m].sum()
PSc = (~S)@PJ
PFc = np.einsum('zj,kij->zki', (~F).astype(float), cond)
adm = (PSc <= nu3) & (PFc.max(axis=(1, 2)) <= nu3)
print('points', nP, 'admissible', adm.sum())
Aset = np.where(adm)[0]
PScond = np.einsum('zj,kij->zki', (~S).astype(float), cond)
Nex = PScond > nu2                                                 # nP x q x lab
Nex[:, :, 0] = False
assert not (PScond[adm][:, :, 0] > 2*nu3+1e-12).any()
XH = np.array([[T[a], YW[w, a]] for w, a, D in pts]); DD = np.array([D for _, _, D in pts])
nn = np.abs(XH[:, None, 1]-XH[None, :, 1])+TH*np.abs(XH[:, None, 0]-XH[None, :, 0])
# A_*
Astar = set(); refs = {}
nemp = 0; nzero = 0; nzero_nocand = 0
for k in range(q):
    for i in range(1, nlab+1):
        N = [z for z in Aset if Nex[z, k, i]]
        H = np.array([z for z in Aset if not Nex[z, k, i]], int)
        if not N:
            continue
        if len(H) == 0:
            nemp += 1
            for p in N: refs[(p, k, i)] = {}
            continue
        dfun = lambda X: np.min(np.maximum(np.abs(X[:, None, 1]-XH[None, H, 1])+TH*np.abs(X[:, None, 0]-XH[None, H, 0]), DD[None, H]), axis=1)
        dN = dfun(XH[N])
        pos = [p for p, dd in zip(N, dN) if dd > 0]
        # one maximal family for the label (k,i): random candidates around all points of N, and these points themselves
        cand = [XH[pos]] if pos else []
        for p, dd in zip(N, dN):
            if dd > 0:
                u = rng.uniform(-1, 1, (150, 2)); u = u[np.abs(u).sum(1) <= 1]
                P = np.stack([XH[p, 0]+u[:, 0]*.4*dd/TH, XH[p, 1]+u[:, 1]*.4*dd], 1)
                cand.append(P[(P[:, 0] >= I0) & (P[:, 0] <= I1)])
        enum = rng.permutation(H)          # the fixed enumeration of the countable dense set H' for THIS (k,i)
        if cand:
            cand = np.concatenate(cand); cand = cand[rng.permutation(len(cand))]
            dc = dfun(cand)
            fx, fd = [], []
            for x, dd in zip(cand, dc):
                if dd <= 0: continue
                if fx:
                    X = np.array(fx); r = np.array(fd)
                    if np.any(np.abs(X[:, 1]-x[1])+TH*np.abs(X[:, 0]-x[0]) <= (r+dd)/20): continue
                fx.append(x); fd.append(dd)
            fx = np.array(fx); fd = np.array(fd)
            za = []
            for x, dd in zip(fx, fd):
                v = np.maximum(np.abs(x[1]-XH[enum, 1])+TH*np.abs(x[0]-XH[enum, 0]), DD[enum])
                za.append(enum[np.argmax(v < 1.5*dd)])
        for p, dd in zip(N, dN):
            if dd > 0:
                psi = np.clip(2-8*(np.abs(fx[:, 1]-XH[p, 1])+TH*np.abs(fx[:, 0]-XH[p, 0]))/fd, 0, 1)
                assert psi.sum() >= 1-1e-9
                phi = psi/psi.sum(); dct = {}
                for a in np.where(phi > 0)[0]:
                    dct[za[a]] = dct.get(za[a], 0)+phi[a]
                refs[(p, k, i)] = dct
            elif DD[p] == 0:
                Astar.add(p)
            else:
                v = np.maximum(np.abs(XH[p, 1]-XH[enum, 1])+TH*np.abs(XH[p, 0]-XH[enum, 0]), DD[enum])
                assert (v < DD[p]).any()
                nzero += 1; nzero_nocand += (len(pos) == 0)
                refs[(p, k, i)] = {enum[np.argmax(v < DD[p])]: 1.0}
assert all(pts[p][2] == 0 for p in Astar)
P = [p for p in Aset if p not in Astar]
print('exceptional triples with d=0, D>0:', nzero, ' of these in the branch hit by the old bug:', nzero_nocand)
# every reference point must be non exceptional for ITS OWN pair (k,i)
assert all(not Nex[z, k, i] for (p, k, i), dct in refs.items() for z in dct)
print('pairs (k,i) with H empty:', nemp, ' #A_* =', len(Astar), ' exceptional triples:', len(refs))
kept = np.zeros((nP, nJ), bool); What = np.full((nP, nJ), np.nan); Kone = np.full((nP, nJ), -1)
for p in P:
    w, a, D = pts[p]
    K = np.array([Nex[p, k, Js[:, k]] for k in range(q)])           # q x nJ
    cnt = K.sum(0)
    m0 = (cnt == 0) & F[p] & S[p]
    kept[p, m0] = True; What[p, m0] = W[m0, w, a]; Kone[p, m0] = -1
    for n in np.where((cnt == 1) & F[p])[0]:
        k = int(np.argmax(K[:, n])); i = Js[n, k]; n0 = off[n, k]
        if not S[p, n0]:
            continue
        R = refs[(p, k, i)]
        if all(S[z, n] and S[z, n0] for z in R):
            kept[p, n] = True; Kone[p, n] = k
            What[p, n] = W[n0, w, a]+sum(c*(W[n, pts[z][0], pts[z][1]]-W[n0, pts[z][0], pts[z][1]]) for z, c in R.items())
disc = np.einsum('zj,kij->zki', (~kept[P]).astype(float), cond)
print('(S1): max_{p,(k,i)} P^{k,i}(p discarded) = %.4g ;  nu2+nu3/nu2^2 = %.4g' % (disc.max(), nu2+nu3/nu2**2))
Kbad = 0
for p in P:
    K = np.array([Nex[p, k, Js[:, k]] for k in range(q)])
    for k in range(q):
        other = K.sum(0)-K[k] > 0
        for i in range(nlab+1):
            Kbad = max(Kbad, cond[k, i]@other)
print('Lemma S1: max P^{k,i}(K_p not in {k}) = %.4g ; bound 4 nu3/nu2^2 = %.4g' % (Kbad, 4*nu3/nu2**2))
# (S2) for all J
Rm = np.maximum(np.sqrt(((XH[:, None]-XH[None])**2).sum(2)), np.maximum(DD[:, None], DD[None]))
worst = 0; cases = {}
VAL = np.array([FJ[:, pts[z][0], pts[z][1]] for z in range(nP)])+What
for n in range(nJ):
    z = np.where(kept[:, n])[0]
    if len(z) < 2: continue
    v = VAL[z, n]; R = Rm[np.ix_(z, z)] + np.eye(len(z))
    r = np.abs(v[:, None]-v[None])/np.maximum(R, 1e-300)
    kk = Kone[z, n]
    for name, mask in (('none', (kk[:, None] < 0) & (kk[None] < 0)), ('one', (kk[:, None] < 0) ^ (kk[None] < 0)),
                       ('same', (kk[:, None] >= 0) & (kk[:, None] == kk[None])), ('two', (kk[:, None] >= 0) & (kk[None] >= 0) & (kk[:, None] != kk[None]))):
        if mask.any():
            c = cases.setdefault(name, [0, 0]); c[0] = max(c[0], r[mask].max()); c[1] += int(mask.sum())
print('(S2): max ratio / (Abar+1) over ALL J:', {a: (round(b[0]/(Abar+1), 3), b[1]) for a, b in cases.items()})
# (S3)
mx = 0
for w in range(nW):
    z = [p for p in P if pts[p][0] == w and pts[p][2] == 0]
    for p, p2 in itertools.combinations(z, 2):
        m = kept[p] & kept[p2] & (Kone[p] == Kone[p2])
        if m.any():
            mx = max(mx, np.abs(What[p, m]-What[p2, m]).max()/abs(T[pts[p][1]]-T[pts[p2][1]]))
print('(S3): max slope/(theta0 (Abar+1)) =', round(mx/TH/(Abar+1), 3))
