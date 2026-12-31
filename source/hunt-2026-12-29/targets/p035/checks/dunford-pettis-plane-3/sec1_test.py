#!/usr/bin/env python3
"""
Independent check of the bookkeeping of Section 1 of [Q] in a small random system, ALL J enumerated:
(1.1), (1.2), chains of [R] Lemma 1 (equal lengths, distances <= 4 rho, gaps), quantile r*(z), the total weight of Lambda above z,
Lemma 1.1 (with random and with adversarial g_J), and the "off G_C" estimate in the proof of Proposition 1.2.
"""
import sys, itertools, math
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
EPS1 = 1/8; KAPV = 0.13; H0 = 1e-3; Q = 3
V = rng.uniform(-1, 1, (7, 2)); nV = len(V)
# groups, labels, segments
c = rng.dirichlet(np.ones(Q)); labels = []; group = {}; segs = {}; pi = {}
prob = {}
lid = 0
for k in range(Q):
    n = rng.integers(1, 4); pr = 10**rng.uniform(-6, 0, n); pr /= pr.sum()     # tiny probabilities are allowed
    for a in range(n):
        lid += 1; group[lid] = k; prob[lid] = .5*pr[a]
        E = []
        for _ in range(rng.integers(1, 4)):
            p, q = rng.choice(nV, 2, replace=False); E.append((int(p), int(q)))
        w = rng.uniform(.2, 1, len(E)); tot = sum(ww*np.linalg.norm(V[p]-V[q]) for ww, (p, q) in zip(w, E))
        segs[lid] = E; pi[lid] = w/tot
I = [[i for i in group if group[i] == k] for k in range(Q)]
Js = list(itertools.product(*[[0]+I[k] for k in range(Q)]))
PJ = {J: np.prod([.5 if J[k] == 0 else prob[J[k]] for k in range(Q)]) for J in Js}
assert abs(sum(PJ.values())-1) < 1e-12

def transport(meas):
    """-meas = sum kappa (delta_q - delta_p), minimal cost"""
    P = [v for v in range(nV) if meas[v] > 1e-14]; N = [v for v in range(nV) if meas[v] < -1e-14]
    if not P: return []
    C = np.array([[np.linalg.norm(V[a]-V[b]) for b in N] for a in P]); m, n = C.shape
    A = []; b = []
    for a in range(m):
        r = np.zeros((m, n)); r[a] = 1; A.append(r.ravel()); b.append(meas[P[a]])
    for a in range(n):
        r = np.zeros((m, n)); r[:, a] = 1; A.append(r.ravel()); b.append(-meas[N[a]])
    res = linprog(C.ravel(), A_eq=np.array(A)[:-1], b_eq=np.array(b)[:-1], method='highs'); assert res.status == 0
    X = res.x.reshape(m, n)
    return [(P[a], N[bb], X[a, bb]) for a in range(m) for bb in range(n) if X[a, bb] > 1e-13]

def cycles(edges):
    """edges: list [tail, head, weight, tag]; returns list of (weight, [edge indices])"""
    w = [e[2] for e in edges]; out = []
    while True:
        st = [a for a in range(len(edges)) if w[a] > 1e-11]
        if not st: return out
        path = []; seen = {}; a = max(st, key=lambda x: w[x]); v = edges[a][0]
        while v not in seen:
            seen[v] = len(path)
            nx = [b for b in range(len(edges)) if edges[b][0] == v and w[b] > 1e-11]
            if not nx: return out                      # rest of rounding size
            b = max(nx, key=lambda x: w[x]); path.append(b); v = edges[b][1]
        cyc = path[seen[v]:]; m = min(w[b] for b in cyc)
        for b in cyc: w[b] -= m
        out.append((m, cyc))

# a piece = (tag, a, b, Pa, Pb): tag=(label, sigma) with parameters a<b on sigma, or None for mu
def plen(pc): return np.linalg.norm(pc[4]-pc[3])
def split(poly, cuts):
    """cut an open list of pieces (total length L) at the increasing positions in cuts; returns the parts"""
    parts = [[]]; pos = 0.0; cuts = list(cuts)
    for pc in poly:
        tag, a, b, Pa, Pb = pc; L = plen(pc); done = 0.0
        while cuts and cuts[0] < pos+L-1e-15:
            u = (cuts[0]-pos)/L; u = min(max(u, 0), 1)
            Pm = Pa*(1-(u-done)/(1-done))+Pb*((u-done)/(1-done)) if done < 1 else Pb
            mm = a+(b-a)*((u-done)/(1-done)) if done < 1 else b
            if u > done: parts[-1].append((tag, a, mm, Pa, Pm))
            parts.append([]); Pa, a, done = Pm, mm, u; cuts.pop(0)
        if done < 1: parts[-1].append((tag, a, b, Pa, Pb))
        pos += L
    while cuts: parts.append([]); cuts.pop(0)
    return parts
def pos_at(poly, S):
    cs = np.concatenate([[0], np.cumsum([plen(p) for p in poly])]); out = []
    for s in S:
        j = min(np.searchsorted(cs, s, side='right')-1, len(poly)-1); L = plen(poly[j])
        u = (s-cs[j])/L if L > 0 else 0; out.append(poly[j][3]*(1-u)+poly[j][4]*u)
    return np.array(out)
def lemma1(poly):
    """[R], Lemma 1 (pairs are searched on a grid; the bookkeeping does not depend on the exact minimality)"""
    chains = []
    while True:
        L = sum(plen(p) for p in poly)
        if L < 1e-9: return chains
        S = np.sort(np.concatenate([np.linspace(0, L, 160, endpoint=False), np.cumsum([plen(p) for p in poly])[:-1]])); X = pos_at(poly, S)
        d = np.abs(S[:, None]-S[None]); d = np.minimum(d, L-d); D = np.linalg.norm(X[:, None]-X[None], axis=2)
        ok = (d >= H0) & (D <= EPS1*d)
        if not ok.any(): break
        dd = np.where(ok, d, np.inf); a, b = np.unravel_index(np.argmin(dd), dd.shape); a, b = min(a, b), max(a, b)
        p0, p1, p2 = split(poly, [S[a], S[b]])
        inner, outer = p1, p2+p0
        if S[b]-S[a] > L/2+1e-12: inner, outer = outer, inner
        chains.append([inner]); g = np.linalg.norm(inner[0][3]-inner[-1][4])
        poly = outer+([(None, 0, g, outer[-1][4], outer[0][3])] if g > 1e-14 else [])
    L = sum(plen(p) for p in poly); chains.append(split(poly, [L/4, L/2, 3*L/4]))
    return chains

arcs = {J: [] for J in Js}           # (w, length, pieces, chain id)
worst = dict(mu=0, tot=0, gap=0, dist=0)
for J in Js:
    meas = np.zeros(nV); edges = []
    for k in range(Q):
        if J[k]:
            for s, (p, q) in enumerate(segs[J[k]]):
                w = c[k]*pi[J[k]][s]; meas[q] += w; meas[p] -= w; edges.append([p, q, w, (J[k], s)])
    T = transport(meas); eJ = sum(kap*np.linalg.norm(V[p]-V[q]) for p, q, kap in T)
    edges += [[p, q, kap, None] for p, q, kap in T]
    mu = tot = gap = 0; nch = 0; LC = 0
    for m, cyc in cycles(edges):
        poly = []
        for b in cyc:
            p, q, _, tag = edges[b]; poly.append((tag, 0.0, float(np.linalg.norm(V[p]-V[q])), V[p], V[q]))
        LC += m*sum(plen(p) for p in poly)
        for ch in lemma1(poly):
            ln = [sum(plen(p) for p in A) for A in ch]; nch += 1
            assert max(ln)-min(ln) < 1e-7                                                   # equal lengths
            pts = np.array([x for A in ch for p in A for x in (p[3], p[4])])
            worst['dist'] = max(worst['dist'], np.linalg.norm(pts[:, None]-pts[None], axis=2).max()/ln[0])
            n = len(ch); gap += m*sum(np.linalg.norm(ch[a][-1][4]-ch[(a+1) % n][0][3]) for a in range(n))
            for A, l in zip(ch, ln):
                arcs[J].append((m, l, A)); tot += m*l; mu += m*sum(plen(p) for p in A if p[0] is None)
    assert LC <= 1+eJ+1e-9
    worst['mu'] = max(worst['mu'], mu-(eJ+2*EPS1*LC)); worst['tot'] = max(worst['tot'], tot-LC*(1+2*EPS1)); worst['gap'] = max(worst['gap'], gap-2*EPS1*LC)
print('chains: max distance / rho = %.3f (claim <= 4);  (1.2): excess of mu-part, total, gap over the bounds:' % worst['dist'], {k: float(round(v, 6)) for k, v in worst.items() if k != 'dist'})

# all points z: elementary intervals on every sigma
err11 = 0; ratios = []; minF = 9; maxP = 0; LHS = {}; RHS = {}
offmean = 0.0
gfun = {}
def g(J, a, iv, mode):
    key = (J, a, iv, mode)
    if key not in gfun:
        gfun[key] = rng.exponential() if mode == 0 else (1.0 if rng.random() < .05 else 0.0)
    return gfun[key]
tl = [0.0, 0.0]; tr = [0.0, 0.0]; Ltot = sum(PJ[J]*w*l for J in Js for w, l, A in arcs[J])
for i in group:
    k = group[i]; JJ = [J for J in Js if J[k] == i]; Pi = sum(PJ[J] for J in JJ)
    for s in range(len(segs[i])):
        cover = [(pc[1], pc[2], J, n) for J in JJ for n, (w, l, A) in enumerate(arcs[J]) for pc in A if pc[0] == (i, s)]
        Ls = float(np.linalg.norm(V[segs[i][s][0]]-V[segs[i][s][1]]))
        br = np.unique(np.round([0, Ls]+[x for t in cover for x in t[:2]], 11))
        for a, b in zip(br[:-1], br[1:]):
            if b-a < 1e-7: continue
            mid = (a+b)/2; cv = [(J, n) for x, y, J, n in cover if x < mid < y]
            W = {J: 0.0 for J in JJ}
            for J, n in cv: W[J] += arcs[J][n][0]
            ck = c[k]*pi[i][s]
            err11 = max(err11, max(abs(W[J]-ck)/ck for J in JJ))                             # (1.1)
            F = lambda R: sum(PJ[J]*arcs[J][n][0]/W[J] for J, n in cv if arcs[J][n][1] >= R)/Pi
            r = max(R for R in set(arcs[J][n][1] for J, n in cv) if F(R) >= KAPV)
            above = sum(PJ[J]*arcs[J][n][0]/W[J] for J, n in cv if arcs[J][n][1] > r)/Pi
            minF = min(minF, F(r)); maxP = max(maxP, above); offmean += c[k]*Pi*pi[i][s]*(b-a)*above
            Z = [(J, n) for J, n in cv if arcs[J][n][1] >= r]; M = sum(PJ[J]*arcs[J][n][0] for J, n in Z)
            assert abs(M/(Pi*ck*F(r))-1) < 1e-6                                              # total Lambda-weight above z
            for mode in (0, 1):
                iv = (i, s, round(float(a), 9))
                # E^{k,i} g_J(zeta) for zeta=(A,s), A an arc of J0:  g_J depends on J and on zeta
                Eg = {z: sum(PJ[J]*g((J,)+z[0], z[1], iv, mode) for J in JJ)/Pi for z in Z}
                tl[mode] += Pi*c[k]*pi[i][s]*(b-a)*sum(PJ[z[0]]*arcs[z[0]][z[1]][0]*Eg[z] for z in Z)/M
                tr[mode] += (b-a)*sum(PJ[z[0]]*arcs[z[0]][z[1]][0]*Eg[z] for z in Z)/KAPV
print('(1.1): max relative error of the covering weight = %.1e' % err11)
print('F_z(r*) >= kappa: min F_z(r*) = %.4f, kappa = %.3f;  max P^{k,i}(|A|>r*) = %.4f' % (minF, KAPV, maxP))
print('mean weighted length with |A|>r*: %.4f <= kappa;  total Lambda-length %.4f' % (offmean, Ltot))
print('Lemma 1.1: left/right = %.4f (random g), %.4f (sparse g);  claim <= 1' % (tl[0]/tr[0], tl[1]/tr[1]), ' #J =', len(Js), ' smallest P(i_k=i) = %.1e' % min(prob.values()))
