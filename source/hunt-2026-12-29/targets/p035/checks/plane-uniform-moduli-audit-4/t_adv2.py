"""Adversarial families for Lemma 3.1 (c),(d) and Lemma 4.1, on one line (integer coordinates, unit 2^-58): many points sit at the
admission thresholds |x - x(o)| = T/eps of older base points, and at the places where sigma_k crosses a power of 2."""
import sys, math, numpy as np
U = 58; one = 1 << U
def run(seed):
    g = np.random.default_rng(seed); E = int(g.integers(6, 8)); K2l = int(g.integers(1, 4)); sh = E+1+K2l     # eps = 2^-E, K_2 = 2^K2l, c_sigma = 2^-sh
    lbl = int(g.integers(13, 19)); lb = one >> lbl; h1 = lb << int(g.integers(3, 5)); PX, PT, PD, B0 = [], [], [], []
    def add(x, T, D, w): PX.append(int(x)); PT.append(int(T)); PD.append(int(D)); B0.append(w)
    nc = int(g.integers(1, 5)); C = [int(v*one) for v in g.uniform(-.2, .2, nc)]; C[0] = 0
    def rT():
        gens = [i for i in range(0, U) if (one >> i) >= h1]; return one >> int(g.choice(gens))
    def rD(T):
        ds = [d for d in (T >> i for i in range(1, 40)) if 2*d >= h1]; return int(ds[int(g.integers(0, len(ds)))])
    for c in C:
        for _ in range(int(g.integers(1, 4))): T = rT(); add(c+int(g.normal()*lb), T, rD(T) if g.random() < .5 else max(h1//2, 1), 1.0)
        for _ in range(int(g.integers(0, 3))): add(c+int(g.normal()*lb), lb, 0, .5)
    for _ in range(int(g.integers(2, 7))):                       # clusters of points at thresholds
        c = C[int(g.integers(nc))]; last = g.random() < .5; T = lb if last else rT(); mode = g.integers(3); s = int(g.choice([-1, 1]))
        if mode == 0: pos = c+s*(T << E)                           # T = eps |x-c|
        elif mode == 1: pos = c+s*(one >> int(g.integers(2, lbl)))         # sigma crosses a power of 2
        else: pos = c+int(s*(T << E)*g.uniform(.3, 3))
        if abs(pos) > 4*one: continue
        r = abs(pos-c)
        if mode == 1 and g.random() < .8:                          # a phase length that is admitted near r: eps r <= T
            cand = [t for t in ([lb]+[one >> i for i in range(0, U) if (one >> i) >= h1]) if (t << E) >= 2*r and t <= 4*r]
            if cand: T = int(cand[int(g.integers(len(cand)))]); last = T == lb
        cand = [one >> i for i in range(E-1, U) if (one >> i) >= max(2*r, h1)]
        if cand and g.random() < .85: add(pos+int(g.normal()*lb), cand[int(g.integers(len(cand)))], max(h1//2, 1), 0.0)
        w = max(1, (T >> K2l) >> int(g.integers(0, 6)))
        for x in g.uniform(-1, 1, int(g.integers(20, 160))): add(pos+int(x*w), T, 0 if last else rD(T), float(g.choice([0, .05, 1])))
    X = np.array(PX, dtype=np.int64); T = np.array(PT, dtype=np.int64); D = np.array(PD, dtype=np.int64); b0 = np.array(B0); n = len(X)
    dd = np.abs(X[:, None]-X[None]); lev = np.zeros(n, int); B = np.zeros(n, bool); rem = np.ones(n, bool); S = {}; k = 0; INF = np.int64(1) << 62
    def s_at(x, k):
        b, r = S[k]; dx = np.abs(np.asarray(x, dtype=np.int64)[:, None]-X[None])
        d = np.where(b[None], np.maximum(dx, D[None]), INF).min(1); t = np.where(r[None], np.maximum(T[None]-dx, 0), 0).max(1); return np.minimum(d, t)
    sv = []
    while rem.any():
        k += 1; S[k] = (B.copy(), rem.copy()); s = s_at(X, k); sv.append(s); F = rem & ((T << E if False else T) >= (s+(1 << E)-1 >> E)); assert F.any()
        lev[F] = k; rem &= ~F; B |= F & (g.random(n) < b0)
    st = dict(d=0, two=0, size2=0, n=n, K=k)
    for i in range(n):
        for j in range(1, lev[i]): assert (int(sv[j-1][i]) > (int(T[i]) << E)), '3.1(c)'
        m = B & (np.maximum(dd[i], D) <= (T[i] << E)) & (lev < lev[i]); st['d'] += bool(m.any()); assert (lev[m] == lev[i]-1).all(), '3.1(d)'
    # second derivation: k2 >= k1+2  =>  |x1-x2| >= T2/eps^2 - T1/eps   (all pairs, exact integers; numbers are < 2^63 / eps^2 -> use floats with margin)
    dl = lev[None, :]-lev[:, None]; far = dl >= 2; lhs = dd.astype(float); rhs = T[None, :].astype(float)*4.0**E-T[:, None].astype(float)*2.0**E
    st['pairs'] = int(far.sum()); assert (lhs[far] >= rhs[far]*(1-1e-12)-1).all(), 'phase in two levels'
    st['tight'] = int((far & (rhs > 0)).sum())
    ell = np.full(n, -1)
    off = [int(g.integers(0, 1 << U)) for _ in range(k+1)]; act = np.zeros(n, bool); Pid = np.zeros(n, dtype=np.int64)
    for kk in range(1, k+1):
        idx = np.flatnonzero(lev == kk); s = s_at(X[idx], kk) >> sh; assert (s > 16).all()
        e = np.array([int(v).bit_length()-1 for v in s]); todo = np.ones(len(idx), bool)
        for tr in range(4):
            q = np.flatnonzero(todo)
            if len(q) == 0: break
            l = np.int64(1) << e[q]; a = ((X[idx[q]]+off[kk])//l)*l-off[kk]
            mn = np.min([s_at(a+(l*j)//8, kk) for j in range(9)], axis=0) >> sh; ok = mn >= l
            ell[idx[q[ok]]] = e[q[ok]]; Pid[idx[q[ok]]] = a[ok]; todo[q[ok]] = False; e[q[~ok]] -= 1
        assert not todo.any(), '(4.1) scale'
        r = s/2.0**ell[idx]; assert r.min() >= 1 and r.max() <= 3, '(4.1)'
    act = D <= (np.int64(1) << ell)
    so = int(g.integers(0, 1 << U)) & ~0; par = X+so                                             # arc parameter with an arbitrary origin
    for mode in ('i', 'ii'):
        m = act if mode == 'i' else act & (D > 0); idx = np.flatnonzero(m); gen = ell[idx]+(1 if mode == 'i' else K2l); key = par[idx] >> gen
        assert ((np.int64(1) << gen) <= T[idx]).all(), 'I in the phase'
        # two charges share a point s' iff the dyadic intervals are nested; same phase of s' => same T
        for a in range(0, len(idx), max(1, len(idx)//150)):
            i = idx[a]; g1 = gen[a]; big = np.maximum(gen, g1); nest = (par[idx] >> big) == (par[i] >> big); nest &= T[idx] == T[i]
            L = lev[idx[nest]]; assert np.abs(L-lev[i]).max() <= 1, 'levels'; st['two'] += bool((L != lev[i]).any())
            same = nest & (lev[idx] == lev[i]); d = np.abs(ell[idx[same]]-ell[i]).max(); assert d <= 1, 'sizes'; st['size2'] += bool(d == 1)
    return st
tot = {}; a, b = int(sys.argv[1]), int(sys.argv[2]); fam2 = 0; Kh = {}
for seed in range(a, b):
    st = run(seed); fam2 += st['two'] > 0; Kh[st['K']] = Kh.get(st['K'], 0)+1
    for q, v in st.items(): tot[q] = tot.get(q, 0)+v
print('pairs with k2>=k1+2:', tot['pairs'], 'of these with a positive bound:', tot['tight'])
print('RESULT adversarial', a, b, 'points', tot['n'], '3.1(d) with content', tot['d'], 'charges sharing a point: from two levels', tot['two'], ', from two sizes', tot['size2'], ', families with two levels', fam2, 'levels', dict(sorted(Kh.items())))
