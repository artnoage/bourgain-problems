"""Monte Carlo look at Lemma 5: coefficients  E[ y^b prod_{x in I} psi(S_x)^(+-) ]  for systems with partially overlapping petals.
Also checks my alternative bound for b != 0:  |E[...]| <= |I|/sqrt(d')  (psi is 1-Lipschitz, each y_v occurs in <= 1 petal of P'_x)."""
import numpy as np
rng = np.random.default_rng(1)
def psi(s): return s/np.maximum(1, np.abs(s))

def system(kind, d, m, rng):
    """returns list of m petal families (each: list of d disjoint tuples of vertices) and signs eps (m x d), petals of size <=2 (j=3)"""
    P = []
    if kind == 'same':            # all families equal (Case B), petals = single vertices/pairs mixed
        base = [(2*i, 2*i+1) if i % 2 else (2*i,) for i in range(d)]
        P = [list(base) for _ in range(m)]
    elif kind == 'chain':         # P_1: {0,1},{2,3},... P_2: {1,2},{3,4},... partial overlaps only, long components
        for x in range(m):
            P.append([(2*i+x % 2 + 0, 2*i+1+x % 2) if x < 2 else (2*i, 2*i+1+2*(x-1)) for i in range(d)])
        # make third family disjoint petals: (2i, 2i+1+2(x-1)) are pairwise disjoint since first coords even distinct, second odd distinct
    elif kind == 'half':          # half of the petals common, half new
        base = [(2*i, 2*i+1) for i in range(d//2)]
        for x in range(m):
            P.append(base+[(10**6*(x+1)+2*i, 10**6*(x+1)+2*i+1) for i in range(d-d//2)])
    eps = np.exp(2j*np.pi*rng.random((m, d)))
    return P, eps

def simulate(P, eps, terms, nsamp=400000, batch=20000):
    verts = sorted({v for fam in P for p in fam for v in p}); pos = {v: i for i, v in enumerate(verts)}
    m, d = eps.shape
    out = {k: 0 for k in terms}; done = 0
    A = [np.array([pos[p[0]] for p in fam]) for fam in P]
    Bm = [np.array([pos[p[1]] if len(p) > 1 else -1 for p in fam]) for fam in P]
    while done < nsamp:
        th = rng.random((batch, len(verts)))
        th = np.concatenate([th, np.zeros((batch, 1))], axis=1)     # index -1 -> 0 phase
        S = np.stack([(np.exp(2j*np.pi*(th[:, A[x]]+th[:, Bm[x]]))*eps[x]).sum(1)/np.sqrt(d) for x in range(m)], axis=1)
        ps = psi(S)
        for k in terms:
            b, sg = k
            f = np.ones(batch, complex)
            for x, s in enumerate(sg):
                if s: f = f*(ps[:, x] if s == 1 else ps[:, x].conj())
            if b: f = f*np.exp(2j*np.pi*sum(e*th[:, pos[v]] for v, e in b))
            out[k] += f.mean()
        done += batch
    nb = done//batch
    return {k: v/nb for k, v in out.items()}

for kind in ('same', 'chain', 'half'):
    for d in (4, 16, 64):
        P, eps = system(kind, d, 3, rng)
        # near-orthogonality actually achieved
        def ov(x, y):
            q = {p: i for i, p in enumerate(P[y])}
            return abs(sum(eps[x, i]*np.conj(eps[y, q[p]]) for i, p in enumerate(P[x]) if p in q))/d
        o = max(ov(0, 1), ov(0, 2), ov(1, 2))
        v0 = P[0][0][0]; v1 = P[0][0][-1]
        terms = [((), (1, -1, 0)), ((), (1, 0, -1)), ((), (1, -1, 1)), ((), (1, 1, 1)), ((), (1, 0, 0)),
                 (((v0, -1),), (1, 0, 0)), (tuple({(v0, -1), (v1, -1)}), (1, 0, 0)), (tuple({(v0, -1), (v1, -1)}), (1, 1, -1)), (((v0, 1),), (1, -1, 0))]
        terms = list(dict.fromkeys(terms))          # v0 = v1 for one-point petals: avoid counting a term twice
        r = simulate(P, eps, terms)
        big0 = max(abs(v) for k, v in r.items() if not k[0]); bigb = [(abs(v), sum(map(abs, k[1]))/np.sqrt(d)) for k, v in r.items() if k[0]]
        assert all(a <= c+5e-3 for a, c in bigb)
        print(f"{kind:6s} d'={d:3d} max overlap corr delta_1={o:.3f}  max|E prod psi| (b=0)={big0:.4f}  max|E y^b prod psi| (b!=0)={max(a for a, _ in bigb):.4f}  1/sqrt(d')={d**-.5:.3f}")
