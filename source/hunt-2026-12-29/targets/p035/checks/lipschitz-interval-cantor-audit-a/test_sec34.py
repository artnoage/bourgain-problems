"""Sections 3 and 4.1 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md on small instances (floating point LPs):
(1.3)/(1.4) for random functionals, (3.2), (3.3) for sums of extreme admissible functions,
Lemma 4.1 (duality), (4.3), (4.4), m_J <= val_J/eta."""
import random, sys, itertools
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
from model import Tree, Windows, dist

seed = int(sys.argv[1]); runs = int(sys.argv[2])
rng = random.Random(seed); nrng = np.random.default_rng(seed)
mx = defaultdict(float)
TOL = 1e-6
OPT = dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10)


def served_sets(T, R, Np, lams, H):
    """arbitrary busy/active sets -> Sigma, N u C as in Section 2"""
    m, N = T.m, T.N
    q = len(lams)
    nstar = max(lams)
    busy, start, active, WWs = [], [], [], []
    for k in range(q):
        w = Windows(T, R, Np, lams[k], nstar)
        par = {}
        for x in w.W:
            for y in w.children_rule(x):
                par[y] = x
        order = sorted(w.W, key=lambda x: (x[0], -len(x[2])))
        p0, p1 = rng.choice([0.05, 0.2, 0.5]), rng.choice([0.3, 0.7, 0.95])
        B, S = {}, {}
        for x in order:
            if x not in par:
                B[x] = False; continue
            y = par[x]
            B[x] = (B[y] and rng.random() < p1) if y[0] == x[0] else rng.random() < (p1 if B[y] else p0)
            if B[x]:
                S[x] = S[y] if B[y] else x
        A = {x for x in order if len(x[2]) > 1 and x[0] == T.rk[x[2]] - lams[k] and (B[x] or rng.random() < 0.1)}
        busy.append(B); start.append(S); active.append(A); WWs.append(w)

    def conf(k, W):
        s, a, b = W
        for j in range(q):
            if j == k:
                continue
            for V, v in busy[j].items():
                if v and V[0] <= s and (V[2] & b) and abs(V[1] - a // R ** (s - V[0])) <= 5:
                    if (j < k and V[0] == s - 1) or (j > k and V[0] >= s - (lams[j] - lams[k])):
                        return True
        return False
    Sig = [set() for _ in range(q)]; NC = [set() for _ in range(q)]
    U = []
    for k in range(q):
        w = WWs[k]
        cf = {W: conf(k, W) for W in set(start[k].values())}
        for V, W in start[k].items():
            if cf[W]:
                continue
            n, a, b = V
            if len(b) == 1 and n == Np:
                Sig[k].add((a, b))
            if len(b) > 1 and n == T.rk[b] - lams[k]:
                L = w.length(n)
                for at in range(max(0, (a - 2) * L), min(H, (a + 3) * L)):
                    NC[k].add((at, b))
        UU = defaultdict(list)
        for x in sorted(active[k], key=lambda x: x[1]):
            L = w.length(x[0]); s, e = (x[1] - 2) * L, (x[1] + 3) * L
            c = UU[x[2]]
            if c and s <= c[-1][1]:
                c[-1][1] = max(e, c[-1][1])
            else:
                c.append([s, e])
        U.append(UU)
    for k in range(q):
        for b, comp in U[k].items():
            for s, e in comp:
                if not any(s2 <= s <= e2 for j in range(q) if j != k for s2, e2 in U[j].get(b, ())):
                    for at in range(max(0, s), min(H, e)):
                        NC[k].add((at, b))
    return Sig, NC


def run():
    m, R, N, Np = rng.choice([(2, 2, 2, 3), (2, 2, 1, 2), (3, 2, 1, 2), (2, 3, 1, 2), (2, 2, 2, 4), (3, 2, 2, 3), (2, 2, 3, 4)])
    T = Tree(m, N, rng)
    H = R ** Np; h = 1.0 / H
    q = rng.choice([1, 2, 3])
    lams = sorted(rng.choice([1, 1, 2, 3]) for _ in range(q))
    Sig, NC = served_sets(T, R, Np, lams, H)
    eta = [rng.choice([0.5, 0.25, 0.1]) / q for _ in range(q)]
    nodes = [b for b in T.nodes]
    strands = [frozenset([c]) for c in T.strands]
    inner = [b for b in nodes if len(b) > 1]
    idx = {}
    for t in range(H + 1):
        for b in nodes:
            idx[t, b] = len(idx)
    nv = len(idx)
    r = {b: float(R) ** (-T.rk[b]) for b in inner}
    # random functional (1.3)
    v = nrng.normal(size=(H, len(strands))) * (nrng.random((H, len(strands))) < 0.5)
    G = {}
    for t in range(H + 1):
        for c, d in itertools.permutations(range(len(strands)), 2):
            if rng.random() < 0.3:
                G[t, c, d] = rng.gauss(0, 1)
    tot = h * np.abs(v).sum() + sum(h * R ** (-dist(T.strands[c], T.strands[d])) * abs(x) for (t, c, d), x in G.items())
    v = v / tot
    g = np.zeros((H + 1, len(strands)))
    for (t, c, d), x in G.items():
        g[t, c] += x / tot; g[t, d] -= x / tot
    gb = {(t, b): sum(g[t, i] for i, s in enumerate(strands) if s <= b) for t in range(H + 1) for b in nodes}
    # (1.4)
    C14 = 2 * (m - 1) * R / (R - 1)
    s14 = sum(h * r[b] * abs(gb[t, be]) for t in range(H + 1) for b in inner for be in T.children[b])
    assert s14 <= C14 + TOL
    mx['(1.4)/C'] = max(mx['(1.4)/C'], s14 / C14)
    # the functional as a vector on node values (only strands enter)
    y = np.zeros(nv)
    for i, s in enumerate(strands):
        for a in range(H):
            y[idx[a + 1, s]] += v[a, i]; y[idx[a, s]] -= v[a, i]
        for t in range(H + 1):
            y[idx[t, s]] += h * g[t, i]
    # (3.2)
    F = nrng.normal(size=nv)
    lhs = sum(F[idx[t, s]] * g[t, i] for t in range(H + 1) for i, s in enumerate(strands))
    rhs = sum((F[idx[t, be]] - F[idx[t, b]]) * gb[t, be] for t in range(H + 1) for b in inner for be in T.children[b])
    assert abs(lhs - rhs) < 1e-9
    # rows of the operator T
    Phi = np.zeros(nv)
    for k in range(q):
        rows, kind = [], []
        for a in range(H):
            for i, s in enumerate(strands):
                row = np.zeros(nv); row[idx[a + 1, s]] = 1 / h; row[idx[a, s]] = -1 / h
                u = 1.0 if (a, s) in Sig[k] else eta[k]
                rows.append(row / u); kind.append(('phi', a, i, u))
        for t in range(H + 1):
            jt = max(t - 1, 0)
            for b in inner:
                for be in T.children[b]:
                    row = np.zeros(nv); row[idx[t, be]] = 1; row[idx[t, b]] = -1
                    wJ = 1.0 if (jt, b) in NC[k] else eta[k]
                    rows.append(row / (wJ * r[b])); kind.append(('D', t, be, wJ, b))
        A = np.array(rows)
        # primal: max y F, |A F| <= 1
        cvec = y if rng.random() < 0.6 else sum(rng.gauss(0, 1) * A[rng.randrange(len(A))] for _ in range(6))
        res = linprog(-cvec, A_ub=np.vstack([A, -A]), b_ub=np.ones(2 * len(A)), bounds=(None, None), method='highs', options=OPT)
        assert res.status == 0, res.message
        Fk = res.x
        Phi += Fk
        res = linprog(-y, A_ub=np.vstack([A, -A]), b_ub=np.ones(2 * len(A)), bounds=(None, None), method='highs', options=OPT)
        val = -res.fun
        # dual: y = A^T a with sum |a| = val
        nA = len(A)
        d = linprog(np.ones(2 * nA), A_eq=np.hstack([A.T, -A.T]), b_eq=y, bounds=(0, None), method='highs', options=OPT)
        assert d.status == 0
        assert abs(d.fun - val) < 1e-6 * max(1, val), (d.fun, val)
        al = d.x[:nA] - d.x[nA:]
        phi = np.zeros((H + 2, len(strands)))      # index a+1, zero outside
        D = {}
        for x, kd in zip(al, kind):
            if kd[0] == 'phi':
                _, a, i, u = kd; phi[a + 1, i] = x / (h * u)
            else:
                _, t, be, wJ, b = kd; D[t, be] = x / (h * wJ * r[b])
        # (4.1)
        for _ in range(3):
            F = nrng.normal(size=nv)
            L = y @ F
            Rr = sum(h * (F[idx[a + 1, s]] - F[idx[a, s]]) / h * phi[a + 1, i] for a in range(H) for i, s in enumerate(strands))
            Rr += sum(h * (F[idx[t, be]] - F[idx[t, b]]) * D[t, be] for t in range(H + 1) for b in inner for be in T.children[b])
            assert abs(L - Rr) < 1e-6, (L, Rr)
        # (4.3)
        vv = np.zeros((H + 2, len(strands))); vv[1:H + 1] = v
        TJ = vv - phi
        Tb = {b: TJ[:, [i for i, s in enumerate(strands) if s <= b]].sum(axis=1) for b in nodes}
        assert np.abs(Tb[T.root]).max() < 1e-6
        for t in range(H + 1):
            for b in inner:
                for be in T.children[b]:
                    assert abs((Tb[be][t + 1] - Tb[be][t]) - h * (gb[t, be] - D[t, be])) < 1e-6
        mJ = h * np.abs(phi).sum() + sum(h * r[b] * abs(D[t, be]) for t in range(H + 1) for b in inner for be in T.children[b])
        assert mJ <= d.fun / eta[k] * (1 + 1e-9) + 1e-9, (mJ, d.fun, eta[k])
        assert d.fun <= val * (1 + 1e-6) + 1e-7
        # (4.4)
        assert h * np.abs(TJ).sum() <= 1 + mJ + 1e-6
        s2 = sum(r[b] * abs(Tb[be][t + 1] - Tb[be][t]) for t in range(H + 1) for b in inner for be in T.children[b])
        assert s2 <= C14 + mJ + 1e-6
    # (3.3) for the sum of admissible functions
    se = sum(eta)
    for i, s in enumerate(strands):
        for a in range(H):
            sl = abs(Phi[idx[a + 1, s]] - Phi[idx[a, s]]) / h
            assert sl <= 1 + se + 1e-6
            mx['slope'] = max(mx['slope'], sl)
    for i, j in itertools.combinations(range(len(strands)), 2):
        dd = float(R) ** (-dist(T.strands[i], T.strands[j]))
        for t in range(H + 1):
            x = abs(Phi[idx[t, strands[i]]] - Phi[idx[t, strands[j]]]) / dd
            assert x <= (2 + se) * C14 + 1e-6
            mx['diff/bound'] = max(mx['diff/bound'], x / ((2 + se) * C14))


for _ in range(runs):
    run()
print('seed', seed, 'ok', dict(mx))
