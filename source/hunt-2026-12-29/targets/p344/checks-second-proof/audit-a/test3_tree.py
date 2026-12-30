"""Lemma 5.2 on random families.  Labels = digit strings of cubes (ratio Nr per generation, dimension 2 or 3).
Within a colour the positions P',P'' of the two distinguished children are fixed; (5.6): every y in A', y' in A''
has D.(y-y')>=c R for all D in a cone 'mathcal D' around e_1 -> first digits of P',P'' differ by >=2.
Everything in exact float arithmetic on masses; checks per layer:
  (b1) each label is in A_- at most once per layer, (b2) sum_{A: g in A_+} x_A <= log2+1/2,
  (a)  for every scale, D, a : sum of m(A) over A carrying a group, in the layer, meeting the slab |D.g-a|<=Cs*R
       divided by omega : must stay bounded when the depth grows.
"""
import numpy as np, math, sys
rng = np.random.default_rng(7)

def labels(dim, Nr, depth, M, mode, Pp, Pm):
    """random labels with strong multiplicative structure; digits array (M,depth,dim)"""
    dig = np.zeros((M, depth, dim), int)
    # build a random tree by successive splitting so that many labels share long prefixes
    def split(idx, k):
        stack = [(idx, k)]
        while stack:
            idx, k = stack.pop()
            if k == depth or len(idx) == 0: continue
            if len(idx) == 1:
                dig[idx, k:] = rng.integers(0, Nr, (1, depth-k, dim)); continue
            if mode == 'chain':        # keep most labels in P' or P'' positions: maximal number of groups
                r = rng.random()
                th = rng.choice([.5, .1, .01, .3])
                c = rng.random(len(idx)); parts = [(idx[c < th], Pm), (idx[c >= th], Pp)]
                if rng.random() < .5: parts = [(idx[c < th], Pp), (idx[c >= th], Pm)]
                if rng.random() < .3:
                    m = rng.random(len(idx)) < .3
                    parts.append((idx[m], None)); parts = [(p[~np.isin(p, idx[m])], q) for p, q in parts[:2]]+[parts[2]]
            else:
                s = rng.integers(2, 6); c = rng.integers(0, s, len(idx))
                parts = [(idx[c == j], None) for j in range(s)]
            for p, q in parts:
                if len(p) == 0: continue
                dig[p, k] = q if q is not None else rng.integers(0, Nr, dim)
                stack.append((p, k+1))
    split(np.arange(M), 0)
    return dig

def run(dim, Nr, depth, M, mode, carry, Cs=1.0):
    while True:
        Pp, Pm = rng.integers(0, Nr, dim), rng.integers(0, Nr, dim)
        if abs(Pp[0]-Pm[0]) >= 2 and np.abs(Pp[1:]-Pm[1:]).max() <= abs(Pp[0]-Pm[0])*2: break
    dig = labels(dim, Nr, depth, M, mode, Pp, Pm)
    sep = abs(Pp[0]-Pm[0])-1
    mm = np.exp(rng.normal(size=M)*rng.choice([.1, 2, 4])); mm /= mm.sum()
    ee = np.exp(rng.normal(size=M)*rng.choice([.1, 2, 4])); ee /= ee.sum()
    # integer ids of ancestors
    anc = np.zeros((M, depth+1), int); 
    for k in range(depth):
        key = np.concatenate([anc[:, k:k+1], dig[:, k]], 1)
        _, anc[:, k+1] = np.unique(key, axis=0, return_inverse=True)
    pos = np.zeros((M, dim)); scale = 1.0
    Q = np.ones(M); cnt = {}; sx = {}; best = 0; lay_prev = None
    S1, S2, S3 = {}, {}, {}
    corner = np.zeros((M, dim)); side = 1.0
    for k in range(depth):                     # parent generation k (side 'side'), children generation k+1
        idp = anc[:, k]; nP = idp.max()+1
        inp = (dig[:, k] == Pp).all(1); inm = (dig[:, k] == Pm).all(1)
        mp = np.bincount(idp, mm*inp, nP); mq = np.bincount(idp, mm*inm, nP); mA = np.bincount(idp, mm, nP)
        carr = (rng.random(nP) < carry) & (mp+mq > 0)
        lay = np.floor(-np.log2(Q)+1e-12).astype(int)        # omega=2^-lay, omega/2<Q<=omega
        x = np.where(carr, np.minimum(mp, mq)/np.maximum(mp+mq, 1e-300), 0)
        plus_is_p = mp >= mq
        gp = np.where(plus_is_p[idp], inp, inm); gm = np.where(plus_is_p[idp], inm, inp)
        c = carr[idp]
        for L in np.unique(lay[c]):
            s = c & (lay == L)
            cnt.setdefault(L, np.zeros(M, int)); sx.setdefault(L, np.zeros(M))
            cnt[L] += s & gm; sx[L] += np.where(s & gp, x[idp], 0)
            # (a): slabs; representative of each parent
            ids, first = np.unique(idp[s], return_index=True)
            cen = corner[s][first]+side/2; mas = mA[ids]
            R = side/Nr*sep
            for _ in range(6):
                D = np.concatenate([[1.0], rng.uniform(-.2, .2, dim-1)])
                pr = cen@D; hw = Cs*R+side*np.abs(D).sum()/2
                if len(pr) > 1:
                    o = np.argsort(pr); cs = np.concatenate([[0], np.cumsum(mas[o])]); p = pr[o]
                    j = np.searchsorted(p, p+2*hw, 'right'); best = max(best, (cs[j]-cs[:-1]).max()*2.0**L)
                else: best = max(best, mas[0]*2.0**L)
        Q = np.where(c & gp, Q*(1-x[idp]), np.where(c & gm, Q*np.maximum(x[idp], 1e-300), Q))
        side /= Nr; corner = corner+dig[:, k]*side
    if not cnt: return 0, 0, 0, 0
    b1 = max(v.max() for v in cnt.values()); b2 = max(v.max() for v in sx.values())
    return b1, b2, best, len(cnt)

for dim, Nr in [(2, 4), (2, 8), (3, 4)]:
    for depth in [4, 8, 16, 32]:
        B1 = B2 = B3 = 0; NL = 0
        for tr in range(60):
            r = run(dim, Nr, depth, 1500, rng.choice(['chain', 'chain', 'rand']), rng.choice([1.0, .5]))
            B1 = max(B1, r[0]); B2 = max(B2, r[1]); B3 = max(B3, r[2]); NL = max(NL, r[3])
        print(f"dim={dim} ratio={Nr} depth={depth:2d}: visits of A_- per layer {B1} (<=1), max sum x_A {B2:.4f} (<= {math.log(2)+.5:.4f}), "
              f"slab mass/omega {B3:.3f}, layers used {NL}")
