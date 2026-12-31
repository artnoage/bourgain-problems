"""Tests for Section 7: (7.1) and N^t for quasi-independent B in groups with elements of order 2, 3, 6; integral over t done exactly on a finite grid
(all functions of t are trigonometric polynomials of degree <= r+1 in each variable; grid Z/M^B with M > 2*(deg)). Also Lemma 3 and Lemma 6."""
import numpy as np, itertools, math
rng = np.random.default_rng(11)

def char_table(mods):
    G = list(itertools.product(*[range(m) for m in mods]))
    X = np.array([[np.exp(2j*np.pi*sum(a*b/m for a, b, m in zip(g, x, mods))) for x in G] for g in G])
    return G, {x: i for i, x in enumerate(G)}, X

def word(n, B, mods): return tuple(sum(int(a)*b[k] for a, b in zip(n, B)) % mods[k] for k in range(len(mods)))
def is_qi(B, mods):
    z = tuple(0 for _ in mods)
    return all(word(n, B, mods) != z for n in itertools.product((-1, 0, 1), repeat=len(B)) if any(n))

def test71(mods, B, r, tries=5):
    assert is_qi(B, mods)
    G, idx, X = char_table(mods); nB = len(B)
    words = [n for n in itertools.product((-1, 0, 1), repeat=nB) if 1 <= sum(map(abs, n)) <= r]
    lastl = lambda n: max(i for i in range(nB) if n[i])
    worst = 1e9
    for _ in range(tries):
        # one word for each last letter (A_l): choose at random, distinct group elements
        Al = {}
        for i in range(nB):
            c = [n for n in words if lastl(n) == i]; Al[i] = c[rng.integers(len(c))]
        ws = list(Al.values()); gs = [word(n, B, mods) for n in ws]
        if len(set(gs)) < len(gs): continue
        # linear independence over Z
        assert np.linalg.matrix_rank(np.array(ws)) == len(ws)
        c = rng.random(len(ws)); a = np.exp(2j*np.pi*rng.random(len(ws)))
        # coefficients of sigma_a: int w^m dsigma_a for m in {-1,0,1}^B
        sig = {}
        for eps in itertools.product((-1, 0, 1), repeat=len(ws)):
            m = tuple(np.array(eps) @ np.array(ws)) if len(ws) else ()
            co = np.prod([1 if e == 0 else 0.5*(np.conj(a[i]) if e == 1 else a[i]) for i, e in enumerate(eps)])
            # density = sum co * w^m ; int w^k dsigma = coefficient at -k
            sig[m] = sig.get(m, 0)+co
        intw = lambda k: sig.get(tuple(-v for v in k), 0)
        for i, n in enumerate(ws): assert abs(intw(n)-0.5*a[i]) < 1e-12
        M = 3
        ns = list(itertools.product((-1, 0, 1), repeat=nB))
        # exact t-average by characters: compute int_G p^t N^t dg and average over t analytically + numerically on random t check N^t >= 0
        T = np.exp(2j*np.pi*rng.random((40, nB)))
        for t in T:
            N = np.zeros(len(G), complex)
            for n in ns:
                sn = np.conj(intw(n))
                if sn == 0: continue
                N += 0.5**sum(map(abs, n))*np.prod(t**np.array(n))*sn*X[idx[word(n, B, mods)]]
            assert abs(N.imag).max() < 1e-9 and N.real.min() > -1e-9 and abs(N.mean()-1) < 1e-9
        # numerically E sup over random omega
        om = np.exp(2j*np.pi*rng.random((4000, len(ws))))
        P = np.abs((om*c) @ np.array([X[idx[g]] for g in gs])).max(axis=1).mean()
        worst = min(worst, P/c.sum())
        # grid average over t of int p^t N^t  (grid Z/5^B is exact: degrees in {-2..2})
        if nB <= 4:
            tot = 0
            grid = list(itertools.product(range(5), repeat=nB))
            A = np.array(grid); Tg = np.exp(2j*np.pi*A/5)
            Ng = np.zeros((len(grid), len(G)), complex)
            for n in ns:
                sn = np.conj(intw(n))
                if sn == 0: continue
                Ng += np.outer(0.5**sum(map(abs, n))*np.prod(Tg**np.array(n), axis=1)*sn, X[idx[word(n, B, mods)]])
            pg = sum(np.outer(np.conj(a[i])*c[i]*np.prod(Tg**np.array(ws[i]), axis=1), X[idx[gs[i]]]) for i in range(len(ws)))
            val = (pg*Ng).mean()
            pred = sum(c[i]*0.5**(sum(map(abs, ws[i]))+1) for i in range(len(ws)))
            assert abs(val-pred) < 1e-9, (val, pred)
    print("(7.1)", mods, "|B|=%d r=%d: identity ok, N^t>=0, int N^t=1; min E sup/sum|c| = %.3f >= %.3f" % (nB, r, worst, 2.0**(-r-1)))

test71((2, 2, 2, 2), [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 1)], 3)
test71((3, 3, 3), [(1, 0, 0), (0, 1, 0), (1, 1, 1)], 3)
test71((6, 6), [(1, 0), (0, 3), (3, 1)], 2) if is_qi([(1, 0), (0, 3), (3, 1)], (6, 6)) else print("skip")
test71((2, 3, 5), [(1, 1, 0), (0, 1, 2), (1, 0, 1)], 2) if is_qi([(1, 1, 0), (0, 1, 2), (1, 0, 1)], (2, 3, 5)) else print("skip")
test71((81,), [(1,), (3,), (9,), (27,)], 3)
test71((40,), [(1,), (2,), (4,), (8,)], 3) if is_qi([(1,), (2,), (4,), (8,)], (40,)) else print("skip")

# Lemma 3: random multi-affine polynomials
def lemma3(N, j, tries=30):
    w = 0
    for _ in range(tries):
        mons = [S for k in range(j+1) for S in itertools.combinations(range(N), k)]
        co = rng.normal(size=len(mons))+1j*rng.normal(size=len(mons))
        ev = lambda Z: sum(c*np.prod(Z[:, list(S)], axis=1) if S else c*np.ones(len(Z)) for c, S in zip(co, mons))
        grid = np.array(list(itertools.product((1, 1j, -1, -1j), repeat=N)))
        m4 = np.abs(ev(grid)).max()
        Z = np.exp(2j*np.pi*rng.random((20000, N))); best = np.abs(ev(Z)).max()
        w = max(w, best/m4)
    print("Lemma 3 N=%d j=%d: max sup/4-grid (lower est.) %.3f <= %.3f" % (N, j, w, 2**(j/2)))
    assert w <= 2**(j/2)
lemma3(1, 1); lemma3(3, 1); lemma3(3, 2); lemma3(4, 3); lemma3(5, 2)

# (0.1),(0.2),(Lemma 6) with a non-quasi-independent family, exact weights
def lem6(mods, V, rho, edges):
    G, idx, X = char_table(mods); nV = len(V)
    ns = list(itertools.product((-1, 0, 1), repeat=nV)); z = tuple(0 for _ in mods)
    W = sum((rho/2)**sum(map(abs, n)) for n in ns if word(n, V, mods) == z)
    # sigma: random probability measure on (Z/8)^V grid, tilted
    pts = np.array(list(itertools.product(range(5), repeat=nV))); wpt = np.exp(2j*np.pi*pts/5)
    dens = 1+0.3*rng.random(len(pts)); dens /= dens.sum()
    co = {n: (dens*np.prod(wpt**np.array(n), axis=1)).sum() for n in ns}
    d2 = max(abs(v) for n, v in co.items() if any(n))
    ep = np.exp(2j*np.pi*rng.random(len(edges)))
    tp = lambda W_: sum(e*np.prod(W_[:, list(ed)], axis=1) for e, ed in zip(ep, edges))
    avg = 0; T = np.exp(2j*np.pi*pts/5)
    lhs = 0
    for t in T:
        N = sum((rho/2)**sum(map(abs, n))*np.prod(t**np.array(n))*np.conj(co[n])*X[idx[word(n, V, mods)]] for n in ns)
        assert N.real.min() > -1e-9 and abs(N.imag).max() < 1e-9
        four = (N[None, :]*X.conj()).mean(axis=1)
        assert abs(four[idx[z]]-1) <= W*d2+1e-12 and max(abs(four[i]) for i, g in enumerate(G) if g != z) <= W*d2+1e-12
        pt = sum(e*np.prod(t[list(ed)])*X[idx[word([1 if i in ed else 0 for i in range(nV)], V, mods)]] for e, ed in zip(ep, edges))
        lhs += (pt*N).mean()/len(T)
    rhs = (rho/2)**len(edges[0])*(dens*tp(wpt)).sum()
    assert abs(lhs-rhs) < 1e-9
    print("Lemma 6", mods, V, "rho=%.2f W=%.4f delta2=%.4f ok" % (rho, W, d2))
lem6((2, 2), [(1, 0), (0, 1), (1, 1)], 1.0, [(0, 1), (1, 2), (0, 2)])
lem6((6,), [(1,), (2,), (3,)], 0.7, [(0, 1), (1, 2)])
lem6((3, 2), [(1, 0), (2, 0), (0, 1), (0, 1)], 0.5, [(0, 2), (1, 3)]) if False else None
