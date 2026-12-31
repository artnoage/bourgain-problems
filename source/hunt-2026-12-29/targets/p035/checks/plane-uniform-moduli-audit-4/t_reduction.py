"""Numerical test of [R], Lemma 1, Section 3 ((3.1), (3.2), r^*, Prop. 3), Prop. 4 (the inequality in its proof) and of
(1.1), (1.2) in [P].  Small systems: N labels, all n-subsets J, optimal transport by linear programming, cycle decomposition,
cutting of closed polygons as in the proof of Lemma 1 on a fine mesh."""
import sys, math, itertools
import numpy as np
from scipy.optimize import linprog

EPS = 1/8

def transport(meas):
    """meas: dict point->mass with total mass 0. returns list (weight, p, q) with sum w (delta_q - delta_p) = meas, optimal"""
    pts = [p for p in meas if abs(meas[p]) > 1e-12]
    pos = [p for p in pts if meas[p] > 0]; neg = [p for p in pts if meas[p] < 0]
    if not pos: return []
    c = [math.dist(p, q) for p in neg for q in pos]
    A = []; b = []
    for i, p in enumerate(neg):
        r = np.zeros(len(neg)*len(pos)); r[i*len(pos):(i+1)*len(pos)] = 1; A.append(r); b.append(-meas[p])
    for j, q in enumerate(pos):
        r = np.zeros(len(neg)*len(pos)); r[j::len(pos)] = 1; A.append(r); b.append(meas[q])
    res = linprog(c, A_eq=np.array(A), b_eq=np.array(b), method='highs')
    assert res.status == 0
    out = []
    for i, p in enumerate(neg):
        for j, q in enumerate(pos):
            w = res.x[i*len(pos)+j]
            if w > 1e-11: out.append((w, p, q))
    return out

def cycles(edges):
    """edges: list [w, p, q, tag]. decompose the circulation into simple directed cycles"""
    E = [[w, p, q, t] for (w, p, q, t) in edges]
    out = []
    while True:
        E = [e for e in E if e[0] > 1e-10]
        if not E: break
        adj = {}
        for i, e in enumerate(E): adj.setdefault(e[1], []).append(i)
        path = [0]; seen = {E[0][1]: 0}; v = E[0][2]
        while v not in seen:
            seen[v] = len(path)
            if v not in adj: raise RuntimeError('not a circulation')
            i = max(adj[v], key=lambda i: E[i][0]); path.append(i); v = E[i][2]
        cyc = path[seen[v]:]
        w = min(E[i][0] for i in cyc)
        out.append((w, [(E[i][1], E[i][2], E[i][3]) for i in cyc]))
        for i in cyc: E[i][0] -= w
    return out

def subdivide(p, q, tag, mesh, x0=0.0, x1=None):
    """small edges: (P, Q, tag, x-parameter at P, at Q). tag None = additional segment"""
    L = math.dist(p, q)
    if L == 0: return []
    if x1 is None: x1 = L
    m = max(1, int(math.ceil(L/mesh)))
    pts = [(p[0]+(q[0]-p[0])*i/m, p[1]+(q[1]-p[1])*i/m) for i in range(m+1)]
    return [(pts[i], pts[i+1], tag, x0+(x1-x0)*i/m, x0+(x1-x0)*(i+1)/m) for i in range(m)]

def lemma1(cyc, h0, mesh, ep):
    G = []
    for (p, q, t) in cyc: G += subdivide(p, q, t, mesh)
    L0 = sum(math.dist(e[0], e[1]) for e in G)
    chains = []; addl = 0.0; gaps = 0.0; steps = 0
    while True:
        ln = np.array([math.dist(e[0], e[1]) for e in G]); s = np.concatenate([[0], np.cumsum(ln)]); Lj = s[-1]; s = s[:-1]
        V = np.array([e[0] for e in G])
        dif = np.abs(s[:, None]-s[None, :]); d = np.minimum(dif, Lj-dif)
        dist = np.sqrt(((V[:, None]-V[None])**2).sum(-1))
        ok = (d >= h0-1e-12) & (dist <= ep*d)
        if not ok.any(): break
        dd = np.where(ok, d, np.inf); i, j = np.unravel_index(np.argmin(dd), dd.shape)
        l = d[i, j]
        if i > j: i, j = j, i
        if abs((s[j]-s[i])-l) < 1e-9: arc = G[i:j]; rest = G[j:]+G[:i]; closing = (V[i], V[j])
        else: arc = G[j:]+G[:i]; rest = G[i:j]; closing = (V[j], V[i])
        # arc runs from closing[0] to closing[1]; the rest is closed by the segment from closing[0] to closing[1]
        g = math.dist(closing[0], closing[1])
        chains.append(([arc], g)); gaps += g; addl += g; steps += 1
        G = rest+subdivide(tuple(closing[0]), tuple(closing[1]), None, mesh)
        assert steps < 100000
    # four arcs of equal length
    ln = np.array([math.dist(e[0], e[1]) for e in G]); Lm = ln.sum()
    arcs = [[], [], [], []]; acc = 0.0
    for e, le in zip(G, ln):
        # split e at the multiples of Lm/4
        a = acc; b = acc+le; cuts = [a]+[c*Lm/4 for c in (1, 2, 3) if a+1e-12 < c*Lm/4 < b-1e-12]+[b]
        for u, v in zip(cuts[:-1], cuts[1:]):
            f0 = (u-a)/le; f1 = (v-a)/le
            P = (e[0][0]+f0*(e[1][0]-e[0][0]), e[0][1]+f0*(e[1][1]-e[0][1])); Q = (e[0][0]+f1*(e[1][0]-e[0][0]), e[0][1]+f1*(e[1][1]-e[0][1]))
            arcs[min(3, int(((u+v)/2)/(Lm/4)))].append((P, Q, e[2], e[3]+f0*(e[4]-e[3]), e[3]+f1*(e[4]-e[3])))
        acc = b
    chains.append((arcs, 0.0))
    return chains, dict(L=L0, steps=steps, addl=addl, gaps=gaps, Lm=Lm)

def arclen(a): return sum(math.dist(e[0], e[1]) for e in a)

def check_arc(a, h0, ep, mesh):
    P = np.array([e[0] for e in a]+[a[-1][1]]); ln = np.array([math.dist(e[0], e[1]) for e in a]); s = np.concatenate([[0], np.cumsum(ln)])
    # continuity of the arc
    for e, f in zip(a[:-1], a[1:]): assert math.dist(e[1], f[0]) < 1e-9
    d = np.abs(s[:, None]-s[None]); dist = np.sqrt(((P[:, None]-P[None])**2).sum(-1))
    m = d > h0+1e-12
    return float((dist-ep*d)[m].min()) if m.any() else 0.0   # must be >= -2 mesh

def main(seed, N, n, h0, npts, nmol):
    g = np.random.default_rng(seed); mesh = h0/6
    pts = [tuple(np.round(g.uniform(0, 1, 2), 3)) for _ in range(npts)]
    ys = []
    for l in range(N):
        me = {}
        for _ in range(nmol):
            i, j = g.choice(npts, 2, replace=False); w = g.uniform(0.2, 1)
            me[pts[i]] = me.get(pts[i], 0)-w; me[pts[j]] = me.get(pts[j], 0)+w
        tr = transport(me); nm = sum(w*math.dist(p, q) for w, p, q in tr)
        ys.append([(w/nm, p, q) for w, p, q in tr])
    # test functions f_l: f_l(x) = random 1-Lipschitz (max of cones), exact values
    fs = []
    for l in range(N):
        c = g.uniform(0, 1, (6, 2)); h = g.uniform(-0.3, 0.3, 6)
        fs.append(lambda x, c=c, h=h: float(np.min(h+np.sqrt(((np.array(x)-c)**2).sum(-1)))))
    Js = list(itertools.combinations(range(N), n)); PJ = 1/len(Js)
    allarcs = []   # (J index, weight w_J, length, arc)
    tot_err = 0; worst = 0; nu = []
    lhs4 = 0; rhs_gap = 0; rhs_mu = 0; bterm = 0; cterm = 0; A0 = 2.0
    for jx, J in enumerate(Js):
        me = {}
        for l in J:
            for w, p, q in ys[l]:
                me[p] = me.get(p, 0)+w/n; me[q] = me.get(q, 0)-w/n      # minus the average
        kap = transport(me); nuJ = sum(w*math.dist(p, q) for w, p, q in kap); nu.append(nuJ)
        ed = [[w/n, p, q, (l, i)] for l in J for i, (w, p, q) in enumerate(ys[l])]+[[w, p, q, None] for w, p, q in kap]
        cyc = cycles(ed)
        totlen = 0; mu = 0; gap = 0
        cover = {}
        for w, c in cyc:
            ch, st = lemma1(c, h0, mesh, EPS)
            assert st['addl'] <= EPS*st['L']/(1-EPS)+1e-9 and st['steps'] <= 2*st['L']/h0+1
            assert abs(sum(arclen(a) for arcs, _ in ch for a in arcs)-(st['L']+st['addl'])) < 1e-6
            for arcs, gp in ch:
                lens = [arclen(a) for a in arcs]
                assert max(lens)-min(lens) < 1e-7
                # gap of the chain, computed from the definition
                gg = sum(math.dist(arcs[i][-1][1], arcs[(i+1) % len(arcs)][0][0]) for i in range(len(arcs)))
                assert abs(gg-gp) < 1e-7
                gap += w*gp
                # a random A0-Lipschitz function on the chain
                cc = g.uniform(0, 1, (3, 2)); hh = g.uniform(-0.2, 0.2, 3)
                Psi = lambda x: A0*float(np.min(hh+np.sqrt(((np.array(x)-cc)**2).sum(-1))))
                for a, la in zip(arcs, lens):
                    worst = min(worst, check_arc(a, h0, EPS, mesh))
                    totlen += w*la
                    allarcs.append((jx, w, la, a))
                    for e in a:
                        le = math.dist(e[0], e[1])
                        if e[2] is None: mu += w*le
                        else:
                            cover.setdefault(e[2], []).append((e[3], e[4], w))
                            l = e[2][0]; df = fs[l](e[1])-fs[l](e[0]); dP = Psi(e[1])-Psi(e[0])
                            lhs4 += PJ*w*df
                            if g.uniform() < 0.7: bterm += PJ*w*abs(df-dP)
                            else: cterm += PJ*w*le
        rhs_gap += PJ*A0*gap; rhs_mu += PJ*A0*mu
        # (3.2)
        base = 1+nuJ
        assert totlen <= base*(1+EPS/(1-EPS))+1e-6 and gap <= 2*EPS*base+1e-9 and mu <= nuJ+2*EPS*base+1e-9
        # (3.1): every sigma is covered with the total weight pi/n at every point
        for l in J:
            for i, (w, p, q) in enumerate(ys[l]):
                iv = cover[(l, i)]
                ends = sorted({round(x, 9) for v in iv for x in v[:2]})
                assert all(v[0] < v[1]+1e-12 for v in iv)       # orientation of sigma is kept
                for u, v in zip(ends[:-1], ends[1:]):
                    if v-u < 1e-7: continue
                    m = (u+v)/2; s = sum(x[2] for x in iv if x[0] < m < x[1])
                    tot_err = max(tot_err, abs(s-w/n)/(w/n))
    # E_J (1/n) sum <f_l,y_l> = lhs4 (this is (3.1) for the derivatives)
    direct = sum(sum(w*(fs[l](q)-fs[l](p)) for w, p, q in ys[l]) for l in range(N))/N
    assert abs(direct-lhs4) < 1e-6, (direct, lhs4)
    # the inequality in the proof of Prop. 4 (with the sums as they are)
    assert lhs4 <= rhs_gap+rhs_mu+bterm+(A0+1)*cterm+1e-6
    # r^*, Prop. 3, (1.1), (1.2)
    res3 = 0
    eta = float(g.choice([0.05, 0.2, 0.5]))
    byS = {}
    for ai, (jx, w, la, a) in enumerate(allarcs):
        for e in a:
            if e[2] is not None: byS.setdefault(e[2], []).append((e[3], e[4], jx, w, round(la, 9), ai))
    rat = []; L12 = 0; R12 = 0
    gJ = {}
    for (l, i), iv in byS.items():
        w0 = ys[l][i][0]
        ends = sorted({round(x, 9) for v in iv for x in v[:2]})
        for u, v in zip(ends[:-1], ends[1:]):
            if v-u < 1e-7: continue
            m = (u+v)/2; act = [x for x in iv if x[0] < m < x[1]]
            js = [jx for jx, J in enumerate(Js) if l in J]
            def F(R): return sum(sum(x[3] for x in act if x[2] == jx and x[4] >= R)/(w0/n) for jx in js)/len(js)
            lens = sorted({x[4] for x in act}); rs = max(R for R in lens if F(R) >= eta-1e-9)
            above = sum(sum(x[3] for x in act if x[2] == jx and x[4] > rs)/(w0/n) for jx in js)/len(js)
            assert above <= eta+1e-7
            LamStar = sum(PJ*x[3] for x in act if x[4] >= rs)
            rat.append(LamStar/(eta*w0/N))       # must be >= 1:  this is (1.1)
            # (1.2) with a random g_J(zeta) >= 0
            st = [x for x in act if x[4] >= rs]; tw = sum(x[3] for x in st)
            for jx in js:
                for x in st:
                    val = gJ.setdefault((x[5], jx), float(g.exponential()))
                    L12 += PJ/n*w0*(v-u)*(x[3]/tw)*val
                    R12 += (1/eta)*(PJ*x[3])*(v-u)*val/len(js)
    assert min(rat) >= 1-1e-6
    assert L12 <= R12+1e-9
    # Prop 3 total length
    TL = sum(PJ*w*la for jx, w, la, a in allarcs)
    return dict(seed=seed, arcs=len(allarcs), chord=round(worst/mesh, 3), cover_err=tot_err, nu=(round(min(nu), 3), round(max(nu), 3)),
                minratio=round(min(rat), 4), L12=round(L12, 4), R12=round(R12, 4), totlen=round(TL, 4), eta=eta)

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    W = 0; mr = 9
    for seed in range(a, b):
        g = np.random.default_rng(777+seed)
        N = int(g.integers(4, 7)); n = int(g.integers(2, min(4, N)))
        r = main(seed, N, n, h0=float(g.choice([0.06, 0.1, 0.2])), npts=int(g.integers(4, 9)), nmol=int(g.integers(1, 4)))
        W = min(W, r['chord']); mr = min(mr, r['minratio'])
        print(r, flush=True)
    print('RESULT worst chord-arc defect / mesh', W, ' min ratio in (1.1)', mr)
