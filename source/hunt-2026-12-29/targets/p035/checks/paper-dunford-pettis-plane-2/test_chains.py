#!/usr/bin/env python3
"""Own test of the reduction to strands (main text, Section 1; Appendix R, Lemma 1).
Part 1: the cutting of a closed polygon into chains, for these curves: thin rectangle, a segment which is
        traversed many times forth and back, a spiral, a curve which fills a square, zigzags at all scales, random polygons.
        Checked are (i)-(iv) of Lemma 1.
Part 2: small random systems (labels in q groups, all J, exact sums over J): (1.1), (1.2), Lemma 1.1 with random g_J and the
        final inequality in the proof of Proposition 1.2 for U_J = A0-Lipschitz functions, random sets G_J.
"""
import numpy as np, itertools, sys, math
EPS = 1/8

def solve_quad(a, b, c):
    if abs(a) < 1e-300: return [] if abs(b) < 1e-300 else [-c/b]
    D = b*b-4*a*c
    if D < 0: return []
    r = math.sqrt(D); q = -(b+math.copysign(r, b))/2
    return [q/a]+([c/q] if q != 0 else [])

class Poly:
    """closed polygon with vertices V[0..n-1] and a tag for every edge"""
    def __init__(s, V, tags):
        s.V = [np.array(v, float) for v in V]; s.tags = list(tags); s.clean()
    def clean(s):
        n = len(s.V); L = [np.hypot(*(s.V[(i+1) % n]-s.V[i])) for i in range(n)]
        keep = [i for i in range(n) if L[i] > 0]
        s.V = [s.V[i] for i in keep]; s.tags = [s.tags[i] for i in keep]; s.l = np.array([L[i] for i in keep])
        s.a = np.concatenate([[0], np.cumsum(s.l)]); s.L = s.a[-1]
        n = len(s.V); s.u = [(s.V[(i+1) % n]-s.V[i])/s.l[i] for i in range(n)]
    def pos(s, t):
        t = t % s.L; i = min(int(np.searchsorted(s.a, t, side='right'))-1, len(s.V)-1); return s.V[i]+(t-s.a[i])*s.u[i]
    def minimal_pair(s, h0):
        """smallest d in [h0, L/2] such that |G(t+d)-G(t)| <= EPS d for some t"""
        n = len(s.V); best = (np.inf, None); L = s.L
        if h0 > L/2: return best
        for i in range(n):
            for jj in range(i, i+n+1):
                j = jj % n; sh = L*(jj//n)
                lo2, hi2 = s.a[j]+sh, s.a[j+1]+sh                 # range of t+d
                lo1, hi1 = s.a[i], s.a[i+1]
                dmin, dmax = max(h0, lo2-hi1), min(L/2, hi2-lo1)
                if dmin > dmax or dmin >= best[0]: continue
                u, v = s.u[i], s.u[j]
                # G(t+d)-G(t) = X + t (v-u) + d v
                X = s.V[j]-(lo2)*v-s.V[i]+lo1*u; w = v-u
                def g(t, d): z = X+t*w+d*v; return z@z-(EPS*d)**2
                cand = []
                def tryd(d, t):
                    if d < dmin-1e-12 or d > dmax+1e-12: return
                    d = min(max(d, dmin), dmax); lo, hi = max(lo1, lo2-d), min(hi1, hi2-d)
                    if lo > hi+1e-12: return
                    t = min(max(t, lo), hi)
                    if g(t, d) <= 1e-13*(1+d*d): cand.append((d, t))
                ww = w@w
                # d = dmin: best t
                def tbest(d): return -(X+d*v)@w/ww if ww > 1e-30 else lo1
                tryd(dmin, tbest(dmin))
                for t0 in (lo1, hi1):                          # t fixed
                    Y = X+t0*w
                    for d in solve_quad(1-EPS**2, 2*(Y@v), Y@Y): tryd(d, t0)
                for r0 in (lo2, hi2):                          # t+d = r0
                    Y = X+r0*w                                 # t = r0-d: z = X+r0 w + d(v-w) = Y + d u
                    for d in solve_quad(1-EPS**2, 2*(Y@u), Y@Y): tryd(d, r0-d)
                if ww > 1e-30:                                 # interior critical point
                    e = w/math.sqrt(ww); f = np.array([-e[1], e[0]])   # component orthogonal to w remains
                    a, b = X@f, v@f
                    for d in solve_quad(b*b-EPS**2, 2*a*b, a*a): tryd(d, tbest(d))
                for c in cand:
                    if c[0] < best[0]: best = c
        return best
    def sub(s, t, d):
        """vertices and tags of the part [t, t+d]"""
        P = [s.pos(t)]; T = []; x = t; n = len(s.V)
        i = min(int(np.searchsorted(s.a, t % s.L, side='right'))-1, n-1); base = t-(t % s.L)
        while True:
            e = base+s.a[i+1]
            if e >= t+d-1e-15*s.L:
                P.append(s.pos(t+d)); T.append((s.tags[i], x, t+d)); return P, T
            if e > x: P.append(s.V[(i+1) % n].copy()); T.append((s.tags[i], x, e)); x = e
            i += 1
            if i == n: i = 0; base += s.L

def seglen(P): return sum(np.hypot(*(P[i+1]-P[i])) for i in range(len(P)-1))

def cut(V, tags, h0):
    """[R], Lemma 1.  returns chains: list of (list of arcs (vertices, tags), gap)"""
    G = Poly(V, tags); chains = []; steps = 0
    while True:
        d, t = G.minimal_pair(h0)
        if not np.isfinite(d): break
        A, TA = G.sub(t, d); B, TB = G.sub(t+d, G.L-d); gap = np.hypot(*(A[-1]-A[0]))
        chains.append(([(A, [x[0] for x in TA])], gap)); steps += 1
        if G.L-d+gap < 1e-12: return chains
        G = Poly(B[:-1]+([B[-1]] if gap > 0 else []), [x[0] for x in TB]+(['mu'] if gap > 0 else []))
        if len(G.V) < 2: return chains
    q = G.L/4
    if G.L > 0: chains.append(([(lambda r: (r[0], [x[0] for x in r[1]]))(G.sub(m*q, q)) for m in range(4)], 0.0))
    return chains

def check(V, tags, h0, name, rng):
    L = sum(np.hypot(*(np.subtract(V[(i+1) % len(V)], V[i]))) for i in range(len(V)))
    ch = cut(V, tags, h0); add = 0; gaps = 0; worst = np.inf; tot = 0
    for arcs, gap in ch:
        gaps += gap; lens = [seglen(P) for P, _ in arcs]; assert max(lens)-min(lens) < 1e-9*L; rho = lens[0]
        pts = np.array([p for P, _ in arcs for p in P]); diam = max(np.hypot(*(pts-p).T).max() for p in pts); assert diam <= 4*rho*(1+1e-9)
        for P, T in arcs:
            tot += rho; l = np.array([np.hypot(*(P[i+1]-P[i])) for i in range(len(P)-1)]); a = np.concatenate([[0], np.cumsum(l)])
            add += sum(x for x, tg in zip(l, T) if tg == 'mu')
            s = np.concatenate([a, np.sort(rng.uniform(0, rho, 200))]); P_ = np.array(P)
            X = np.stack([np.interp(s, a, P_[:, 0]), np.interp(s, a, P_[:, 1])], 1)
            ds = np.abs(s[:, None]-s[None]); dx = np.hypot(X[:, None, 0]-X[None, :, 0], X[:, None, 1]-X[None, :, 1])
            ok = ds > h0*(1+1e-9)
            if ok.any(): worst = min(worst, (dx[ok]/ds[ok]).min())
    assert worst >= EPS*(1-1e-6), (name, worst); assert gaps <= 2*EPS*L*(1+1e-9); assert add <= 2*EPS*L*(1+1e-9)
    assert abs(tot-add-L) < 1e-6*L+2*EPS*L*0, (name, tot, add, L)
    le = sorted((seglen(c[0][0][0]) for c in ch), reverse=True)
    print(f'{name:34s} L={L:9.4g} chains={len(ch):4d} longest arcs={np.round(le[:4],3)} shortest={le[-1]:.3g} '
          f'gaps/L={gaps/L:.3g} added/L={add/L:.3g} chord/arc>={worst:.4f}')
    return ch

def hilbert(n):
    def h(x0, y0, xi, xj, yi, yj, n):
        if n <= 0: return [(x0+(xi+yi)/2, y0+(xj+yj)/2)]
        return h(x0, y0, yi/2, yj/2, xi/2, xj/2, n-1)+h(x0+xi/2, y0+xj/2, xi/2, xj/2, yi/2, yj/2, n-1) + \
            h(x0+xi/2+yi/2, y0+xj/2+yj/2, xi/2, xj/2, yi/2, yj/2, n-1)+h(x0+xi/2+yi, y0+xj/2+yj, -yi/2, -yj/2, -xi/2, -xj/2, n-1)
    return h(0, 0, 1, 0, 0, 1, n)

def part1(rng):
    for h in (.3, .03, .003): check([(0, 0), (1, 0), (1, h), (0, h)], [1, 'side', 2, 'side'], 1e-4, f'thin rectangle h={h}', rng)
    m = 6; V = []
    for r in range(m): V += [(0, 0), (1, 0)]
    check(V, sum([[f'a{r}', f'b{r}'] for r in range(m)], []), 1e-3, 'segment, 6 times forth and back', rng)
    V = [(0, 0), (1, 0), (.2, 0), (1, 0), (.5, 0), (.9, 0)]; check(V, range(6), 1e-3, 'segment, irregular', rng)
    t = np.linspace(0, 10*np.pi, 160); r = .02+.03*t; check(list(zip(r*np.cos(t), r*np.sin(t))), range(160), 1e-3, 'spiral (5 turns), closed', rng)
    check(hilbert(3), range(64), 1e-3, 'Hilbert polygon, generation 3', rng)
    V = [(0., 0.), (1., 0.)]
    for g in range(4):                                         # zigzags at all scales
        W = []
        for i in range(len(V)-1):
            a, b = np.array(V[i]), np.array(V[i+1]); n = np.array([-(b-a)[1], (b-a)[0]]); W += [a, a+.4*(b-a)+.25*n, a+.6*(b-a)-.25*n]
        V = W+[V[-1]]
    check(V+[(1., -1.), (0., -1.)], range(len(V)+2), 1e-4, 'zigzags at all scales, 4 gen.', rng)
    x = 0; V = []
    for g in range(12): V += [(1-2.**-g, 0), (1-2.**-g, 2.**-g*.05), (1-1.5*2.**-g/1, .0)]
    check(V, range(len(V)), 1e-3, 'back and forth at all scales', rng)
    for r in range(12):
        n = rng.integers(4, 14); check(rng.uniform(0, 1, (n, 2)), range(n), 1e-3, f'random polygon {r}', rng)

# ---------------------------------------------------------------- part 2
def transport(y, pts):
    """optimal transport for a finitely supported measure y (dict point index -> mass) of total mass 0"""
    from scipy.optimize import linprog
    P = [k for k, v in y.items() if v > 1e-14]; N = [k for k, v in y.items() if v < -1e-14]
    if not P: return [], 0.
    c = np.array([np.hypot(*(pts[a]-pts[b])) for a in P for b in N]); A = np.zeros((len(P)+len(N), len(c))); b = np.zeros(len(P)+len(N))
    for i, a in enumerate(P): A[i, i*len(N):(i+1)*len(N)] = 1; b[i] = y[a]
    for j, a in enumerate(N): A[len(P)+j, j::len(N)] = 1; b[len(P)+j] = -y[a]
    r = linprog(c, A_eq=A[:-1], b_eq=b[:-1], bounds=(0, None), method='highs'); assert r.status == 0
    return [((N[j], P[i]), r.x[i*len(N)+j]) for i in range(len(P)) for j in range(len(N)) if r.x[i*len(N)+j] > 1e-13], r.fun  # edges from N to P

def cycles(E):
    """E: list [tail, head, weight, tag]; decomposition into directed cycles"""
    E = [list(e) for e in E]; out = []
    while True:
        E = [e for e in E if e[2] > 1e-12]
        if not E: return out
        path = [0]; seen = {E[0][0]: 0}
        while True:
            h = E[path[-1]][1]
            if h in seen: cyc = path[seen[h]:]; break
            seen[h] = len(path); nx = [i for i, e in enumerate(E) if e[0] == h]; assert nx, 'unbalanced'
            path.append(max(nx, key=lambda i: E[i][2]))
        w = min(E[i][2] for i in cyc); out.append((w, [(E[i][0], E[i][1], E[i][3]) for i in cyc]))
        for i in cyc: E[i][2] -= w

def part2(rng, q=3, n=2, npts=9, h0=1e-3, kap=.1, A0=2.0):
    pts = rng.uniform(0, 1, (npts, 2)); I = [[(k, i) for i in range(1, n+1)] for k in range(q)]
    pik = [rng.dirichlet(np.ones(n)) for _ in range(q)]; c = rng.dirichlet(np.ones(q)*3)
    S = {}; f = {}
    for k in range(q):
        for l in I[k]:
            m = rng.integers(1, 4); e = []
            for _ in range(m): a, b = rng.choice(npts, 2, replace=False); e.append((a, b))
            w = rng.dirichlet(np.ones(m)); S[l] = [(a, b, w[r]/np.hypot(*(pts[a]-pts[b]))) for r, (a, b) in enumerate(e)]
            cen = rng.uniform(0, 1, (3, 2)); sg = rng.choice([-1, 1]); f[l] = lambda x, cen=cen, sg=sg: sg*np.min(np.hypot(x[..., None, 0]-cen[:, 0], x[..., None, 1]-cen[:, 1]), axis=-1)
    Js = list(itertools.product(*[[0]+I[k] for k in range(q)])); P = {J: np.prod([.5 if l == 0 else .5*pik[k][l[1]-1] for k, l in enumerate(J)]) for J in Js}
    arcs = []; cost = {}; chains = {}
    for J in Js:
        y = {}; E = []
        for k, l in enumerate(J):
            if l == 0: continue
            for r, (a, b, w) in enumerate(S[l]): E.append([a, b, c[k]*w, (l, r)]); y[b] = y.get(b, 0)+c[k]*w; y[a] = y.get(a, 0)-c[k]*w
        T, co = transport({a: -v for a, v in y.items()}, pts); cost[J] = co
        E += [[a, b, w, 'mu'] for (a, b), w in T]; chains[J] = []
        for w, cy in cycles(E):
            for ar, gap in cut([pts[a] for a, b, t in cy], [t for a, b, t in cy], h0):
                ids = []
                for Pp, Tt in ar: ids.append(len(arcs)); arcs.append((J, w, Pp, Tt, seglen(Pp)))
                chains[J].append((w, ids, gap))
    # pieces of arcs on the edges of the system: (label, edge) -> list of (J, w, |A|, interval on the edge, arc id, orientation is that of the edge)
    on = {}; muw = {J: 0. for J in Js}; tot = {J: 0. for J in Js}
    for ai, (J, w, Pp, Tt, ln) in enumerate(arcs):
        for m, tg in enumerate(Tt):
            l_ = np.hypot(*(Pp[m+1]-Pp[m])); tot[J] += w*l_
            if tg == 'mu': muw[J] += w*l_; continue
            (l, r) = tg; a, b, _ = S[l][r]; u = pts[b]-pts[a]; u = u/np.hypot(*u); s0, s1 = (Pp[m]-pts[a])@u, (Pp[m+1]-pts[a])@u
            assert s1 > s0-1e-12 and abs((Pp[m]-pts[a])[0]*u[1]-(Pp[m]-pts[a])[1]*u[0]) < 1e-9; on.setdefault((l, r), []).append((J, w, ln, s0, s1, ai))
    for J in Js:                                               # (1.2), with the cost of -y^J in the place of 2 eps_0
        assert muw[J] <= cost[J]+2*EPS*(1+cost[J])+1e-9; assert sum(w*g for w, _, g in chains[J]) <= 2*EPS*(1+cost[J])+1e-9
    lhs = rhs = 0; bP2 = bP3 = 0; main = 0; offG = offG_ = onG = 0; n11 = 0
    U = {}
    for J in Js: # U_J: inf-convolution of f_J with A0|.| on a grid
        g = np.stack(np.meshgrid(np.linspace(-.2, 1.2, 40), np.linspace(-.2, 1.2, 40)), -1).reshape(-1, 2); fg = sum(f[l](g) for l in J if l != 0)+0*g[:, 0]
        U[J] = lambda x, g=g, fg=fg: np.min(fg+A0*np.hypot(x[..., None, 0]-g[:, 0], x[..., None, 1]-g[:, 1]), axis=-1)
    keepset = {}
    for (l, r), L in on.items():
        k = l[0]; a, b, wt = S[l][r]; u = pts[b]-pts[a]; le = np.hypot(*u); u = u/le; Pi = .5*pik[k][l[1]-1]
        cutp = np.unique(np.round(np.concatenate([[0, le]]+[[x[3], x[4]] for x in L]), 11))
        for s0, s1 in zip(cutp[:-1], cutp[1:]):
            if s1-s0 < 1e-8: continue
            mid = (s0+s1)/2; T = [x for x in L if x[3] < mid < x[4]]
            for J in Js:
                if J[k] == l: assert abs(sum(x[1] for x in T if x[0] == J)-c[k]*wt) < 1e-8; n11 += 1      # (1.1)
            Lam = np.array([P[x[0]]*x[1] for x in T]); R = np.array([x[2] for x in T]); tl = Lam.sum(); assert abs(tl-Pi*c[k]*wt) < 1e-8
            F = lambda rr: Lam[R >= rr*(1-1e-12)].sum()/tl
            rs = max(rr for rr in R if F(rr) >= kap); Z = R >= rs*(1-1e-12); assert Lam[Z].sum() >= kap*tl*(1-1e-9); assert Lam[R > rs*(1+1e-12)].sum() <= kap*tl*(1+1e-9)
            vz = Lam*Z/(Lam*Z).sum()
            xm = pts[a]+mid*u; h = (s1-s0)/50; slope = lambda fn: (fn(xm+h*u)-fn(xm-h*u))/(2*h)
            for J in Js:
                if J[k] != l: continue
                g_ = rng.exponential(size=len(T)); lhs += P[J]*c[k]*wt*(s1-s0)*(g_@vz); rhs += P[J]/Pi*((Lam*Z)@g_)*(s1-s0)          # Lemma 1.1
                G = rng.random(len(T)) < .97; du = float(slope(U[J])); df = float(slope(f[l]))
                bP2 += P[J]/Pi*((Lam*Z*G).sum())*abs(du-df)*(s1-s0); bP3 += P[J]/Pi*((Lam*Z*~G).sum())*(s1-s0)
                good = (vz*G).sum() >= .5; W = np.array([x[1] if x[0] == J else 0 for x in T]); inG = (R <= rs*(1+1e-12))*good
                main += P[J]*W.sum()*df*(s1-s0); onG += P[J]*(W*inG).sum()*abs(du-df)*(s1-s0); offG += P[J]*(W*~inG.astype(bool)).sum()*(s1-s0)
    assert lhs <= rhs/kap*(1+1e-9); assert onG <= 2*bP2/kap*(1+1e-9)+1e-12; assert offG <= kap+2*bP3/kap+1e-9
    pair = sum(P[J]*sum(c[k]*sum(w*(f[l](pts[b])-f[l](pts[a])) for a, b, w in S[l]) for k, l in enumerate(J) if l != 0) for J in Js)
    return dict(J=len(Js), arcs=len(arcs), c11=n11, lem11=lhs/(rhs/kap), onG=onG/(2*bP2/kap+1e-300), offG=offG/(kap+2*bP3/kap), pair=pair, main=main,
                cost=max(cost.values()))

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    if len(sys.argv) < 3: part1(rng)
    for r in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3):
        d = part2(np.random.default_rng(100+r), h0=1e-2, kap=[.1, .02, .4][r % 3], A0=[2., 5., 1.][r % 3]); print('system', r, {k: (round(float(v), 4) if isinstance(v, float) or isinstance(v, np.floating) else v) for k, v in d.items()}, flush=True)
