"""Book-keeping test for (1.1), (1.2) of [Q] and for the short proof in the list of corrections, Q-17.

Random groups of weighted segments (the plans of y_{i_k}, weights c_k pi(sigma)) are closed by the plan of -y^J (label mu).
The weighted directed multigraph is decomposed into directed cycles, every cycle is cut by the procedure in the proof
of [R], Lemma 1 (pairs of parameters are taken from a fine finite set, so the chord-arc property (i) is only approximate
here; (ii), (iii) and the weights do not depend on that).  Checked:
 (a) weight of every edge = sum of the weights of the cycles through it;
 (b) every edge point is covered by the arcs with total weight c_k pi(sigma)            -> (1.1);
 (c) additional segments <= 2 eps' L and gaps <= 2 eps' L for every cycle               -> [R], Lemma 1(ii),(iii);
 (d) the three inequalities (1.2);
 (e) the arcs of a chain have the same length rho, two points of the chain have a distance <= 4 rho (used in Prop. 1.2).
This proves nothing; it is a check of the formulas.
"""
import numpy as np
from scipy.optimize import linprog


def plan(supply_pts, supply, demand_pts, demand):
    """optimal transport from supply (start points p) to demand (end points q)"""
    n, m = len(supply), len(demand)
    c = np.linalg.norm(supply_pts[:, None] - demand_pts[None], axis=2).ravel()
    A = np.zeros((n + m, n * m))
    for i in range(n):
        A[i, i * m:(i + 1) * m] = 1
    for j in range(m):
        A[n + j, j::m] = 1
    r = linprog(c, A_eq=A[:-1], b_eq=np.concatenate([supply, demand])[:-1], method='highs')
    x = r.x.reshape(n, m)
    return [(i, j, x[i, j]) for i in range(n) for j in range(m) if x[i, j] > 1e-12], r.fun


def cycles(edges):
    """edges: list of [start node, end node, weight]; decomposition of the circulation into directed cycles"""
    w = np.array([e[2] for e in edges]); out = {}
    for a, e in enumerate(edges):
        out.setdefault(e[0], []).append(a)
    res = []
    while True:
        act = np.where(w > 1e-9)[0]
        if len(act) == 0:
            return res, w
        a = act[0]; path = [a]; seen = {edges[a][0]: 0}
        while True:
            v = edges[path[-1]][1]
            if v in seen:
                cyc = path[seen[v]:]; break
            seen[v] = len(path)
            nxt = [b for b in out[v] if w[b] > 1e-9]
            if not nxt:           # rounding
                w[path[-1]] = 0; cyc = None; break
            path.append(nxt[0])
        if cyc:
            mu = min(w[b] for b in cyc)
            for b in cyc:
                w[b] -= mu
            res.append((mu, cyc))


def cut(poly, eps, h0, ds):
    """poly: list of (P, Q, tag) with straight pieces; returns chains = lists of arcs, arcs = lists of pieces"""
    chains = []; added = 0.0; gaps = 0.0
    cur = list(poly)
    while True:
        ln = np.array([np.linalg.norm(Q - P) for P, Q, _ in cur]); L = ln.sum(); cum = np.concatenate([[0], np.cumsum(ln)])
        def pos(s):
            i = min(np.searchsorted(cum, s, 'right') - 1, len(cur) - 1)
            P, Q, _ = cur[i]
            return P + (Q - P) * (s - cum[i]) / max(ln[i], 1e-300)
        def part(a, b):
            """pieces of the polygon between the parameters a < b"""
            out = []
            for i in range(len(cur)):
                lo, hi = max(a, cum[i]), min(b, cum[i + 1])
                if hi - lo > 1e-13:
                    P, Q, tag = cur[i]; u = (Q - P) / ln[i]
                    if tag[0] == 'e':
                        t = ('e', tag[1], tag[2] + lo - cum[i])        # edge number, parameter of the beginning
                    else:
                        t = tag
                    out.append((P + u * (lo - cum[i]), P + u * (hi - cum[i]), t))
            return out
        n = max(8, int(L / ds)); s = np.arange(n) * L / n
        X = np.array([pos(a) for a in s])
        d = np.abs(s[:, None] - s[None]); d = np.minimum(d, L - d)
        dist = np.linalg.norm(X[:, None] - X[None], axis=2)
        bad = (d >= h0) & (dist <= eps * d)
        if not bad.any():
            q = L / 4
            chains.append([part(a * q, (a + 1) * q) for a in range(4)])
            return chains, added, gaps
        dd = np.where(bad, d, np.inf); a, b = np.unravel_index(dd.argmin(), dd.shape)
        a, b = min(a, b), max(a, b); sa, sb = s[a], s[b]
        inner = part(sa, sb); outer = part(sb, L) + part(0, sa)
        if sb - sa <= L / 2 + 1e-12:
            arc, rest, beg, end = inner, outer, X[b], X[a]     # the rest runs from b to a and is closed by [a -> b]
        else:
            arc, rest, beg, end = outer, inner, X[a], X[b]
        g = np.linalg.norm(X[a] - X[b])
        chains.append([arc]); gaps += g; added += g
        cur = rest + ([(end, beg, ('m',))] if g > 1e-13 else [])


rng = np.random.default_rng(5)
worst = dict(cover=0.0, mu=0.0, total=0.0, gap=0.0, add=0.0, len=0.0, diam=0.0)
ncyc = nchain = 0
for trial in range(40):
    eps = rng.choice([1 / 8, 1 / 16]); h0 = rng.choice([0.02, 0.1]); q = rng.integers(1, 5)
    c = rng.dirichlet(np.ones(q)); nodes = []; edges = []
    pts = rng.uniform(0, 1, (14, 2)) * rng.choice([0.3, 1.0])
    def node(P):
        for a, Qn in enumerate(nodes):
            if np.linalg.norm(Qn - P) < 1e-12:
                return a
        nodes.append(P); return len(nodes) - 1
    for k in range(q):
        ns = rng.integers(1, 6); E = [rng.choice(14, 2, replace=False) for _ in range(ns)]
        pi = rng.uniform(0.2, 1, ns); pi /= sum(pi[a] * np.linalg.norm(pts[E[a][0]] - pts[E[a][1]]) for a in range(ns))
        for a in range(ns):
            edges.append([node(pts[E[a][0]]), node(pts[E[a][1]]), c[k] * pi[a], k])
    div = np.zeros(len(nodes))                       # y^J = sum w (delta_end - delta_start)
    for a, b, w, k in edges:
        div[b] += w; div[a] -= w
    P = np.array(nodes); pos_, neg_ = np.where(div > 1e-12)[0], np.where(div < -1e-12)[0]
    cost = 0.0; nreal = len(edges)
    if len(pos_):                                    # -y^J: start at the positive part of y^J, end at the negative part
        pl, cost = plan(P[pos_], div[pos_], P[neg_], -div[neg_])
        for i, j, x in pl:
            edges.append([pos_[i], neg_[j], x, 'mu'])
    cyc, left = cycles(edges); assert left.max() < 1e-7
    cov = np.zeros(len(edges))
    for m, cy in cyc:
        cov[cy] += m
    assert np.abs(cov - np.array([e[2] for e in edges])).max() < 1e-6          # (a)
    elen = np.array([np.linalg.norm(P[e[1]] - P[e[0]]) for e in edges])
    smp = [rng.uniform(0, 1, 5) * elen[a] for a in range(len(edges))]           # sample points on every edge
    W = [np.zeros(5) for _ in edges]
    tot_mu = tot = tot_gap = 0.0; Lw = 0.0
    for m, cy in cyc:
        ncyc += 1
        poly = [(P[edges[a][0]], P[edges[a][1]], ('e', a, 0.0)) for a in cy]; L = elen[cy].sum(); Lw += m * L
        ch, add, gap = cut(poly, eps, h0, max(h0 / 6, L / 400)); nchain += len(ch)
        worst['add'] = max(worst['add'], add / (2 * eps * L)); worst['gap'] = max(worst['gap'], gap / (2 * eps * L))
        tot_gap += m * gap
        for chain in ch:
            lens = [sum(np.linalg.norm(Q - A) for A, Q, _ in arc) for arc in chain]
            rho = lens[0]; worst['len'] = max(worst['len'], (max(lens) - min(lens)) / rho)
            V = np.array([x for arc in chain for A, Q, _ in arc for x in (A, Q)])
            worst['diam'] = max(worst['diam'], np.linalg.norm(V[:, None] - V[None], axis=2).max() / rho)
            for arc in chain:
                for A, Q, tag in arc:
                    l = np.linalg.norm(Q - A); tot += m * l
                    if tag[0] == 'm':
                        tot_mu += m * l
                    else:
                        if edges[tag[1]][3] == 'mu':
                            tot_mu += m * l
                        W[tag[1]] += m * ((smp[tag[1]] > tag[2]) & (smp[tag[1]] <= tag[2] + l))
                        u = (Q - A) / l; e = edges[tag[1]]
                        assert np.dot(u, (P[e[1]] - P[e[0]]) / elen[tag[1]]) > 1 - 1e-6         # orientation of the edge
    for a in range(nreal):                                                       # (b)
        worst['cover'] = max(worst['cover'], np.abs(W[a] - edges[a][2]).max())
    # (1.2) with cost in the place of 2 eps_0:  total length of the cycles is <= 1 + cost
    assert Lw <= 1 + cost + 1e-6
    worst['mu'] = max(worst['mu'], tot_mu / (cost + 2 * eps * (1 + cost)))
    worst['total'] = max(worst['total'], tot / ((1 + cost) * (1 + 2 * eps)))
print('cycles', ncyc, 'chains', nchain)
print('(b) largest error of the weight through a point:', worst['cover'])
print('(c) additional segments / (2 eps L):', round(worst['add'], 4), '  gaps / (2 eps L):', round(worst['gap'], 4))
print('(d) mu-part / (cost + 2 eps (1+cost)):', round(worst['mu'], 4), '  total length / ((1+cost)(1+2 eps)):', round(worst['total'], 4))
print('(e) relative difference of the lengths in a chain:', worst['len'], '  largest distance / rho:', round(worst['diam'], 4))
