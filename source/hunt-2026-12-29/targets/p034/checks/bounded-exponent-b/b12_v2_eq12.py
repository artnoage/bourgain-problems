"""Version 2 of NOTE-BOUNDED-EXPONENT-2, formula (1.2) and the Lipschitz remark, on small groups W with a subgroup V != 0.

V(M) = max over nu in P_delta(Z^) of int H_M dnu - D(nu|dy) is computed by its convex dual
    V(M) = min over lam of  log int exp(H_M + Re sum lam_chi chi) dy + delta sum |lam_chi|
(accelerated proximal gradient).  Weak duality makes the dual value an upper bound for V(M) and the value of a
feasible measure a lower bound, so the duality gap certifies both.
"""
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def group(mods):
    return list(itertools.product(*[range(m) for m in mods]))

def char_table(mods, els):
    # value of gamma (row) at x (column); the dual is identified with the same product of cyclic groups
    E = np.array(els, float); m = np.array(mods, float)
    return np.exp(2j*np.pi*(E/m) @ E.T)

def gen(mods, gens):
    S = {tuple([0]*len(mods))}
    while True:
        T = {tuple((a+b) % m for a, b, m in zip(s, g, mods)) for s in S for g in gens} | S
        if T == S: return S
        S = T

def solve(H, X, delta, it=20000, tol=1e-12):
    """H: real vector on Z^, X: nontrivial characters (rows) on Z^. Returns lower value, upper value, feasible nu."""
    n = len(H); q = X.shape[0]
    lam = np.zeros(q, complex); z = lam.copy(); t = 1.0
    step = 1.0/q
    best = (np.inf, None); lowbest = (-np.inf, None)
    for k in range(it):
        w = H + (z @ X).real; wm = w.max(); g = np.exp(w-wm); g /= g.sum()
        grad = (X @ g).conj()                 # d/dRe - i-convention: log-partition derivative
        y = z - step*grad
        a = np.abs(y); new = y*np.maximum(0, 1-step*delta/np.maximum(a, 1e-300))
        t2 = (1+np.sqrt(1+4*t*t))/2
        z = new + (t-1)/t2*(new-lam)
        lam, t = new, t2
        if k % 50 == 49:
            w = H + (lam @ X).real; wm = w.max(); e = np.exp(w-wm); up = wm+np.log(e.mean())+delta*np.abs(lam).sum()
            nu = e/e.sum(); mx = np.abs(X @ nu).max()
            th = min(1.0, delta/mx) if mx > 0 else 1.0
            nf = th*nu+(1-th)/n               # shrink towards Haar measure: feasible
            low = (H*nf).sum()-(nf*np.log(np.maximum(nf*n, 1e-300))).sum()
            if up < best[0]: best = (up, nu)
            if low > lowbest[0]: lowbest = (low, nf)
            if best[0]-lowbest[0] < tol: break
    return lowbest[0], best[0], lowbest[1]

cases = [((4,), [(2,)]), ((2, 2), [(1, 0)]), ((6,), [(3,)]), ((6,), [(2,)]), ((9,), [(3,)]), ((8,), [(4,)]),
         ((8,), [(2,)]), ((4, 2), [(2, 0)]), ((4, 2), [(0, 1)]), ((12,), [(6,)]), ((12,), [(4,)]), ((4, 4), [(2, 0), (0, 2)]),
         ((3, 3), [(1, 1)]), ((2, 2, 2, 2), [(1, 1, 0, 0), (0, 0, 1, 1)]), ((10,), [(5,)])]
tot = 0; worst = dict(gap=0, inP=0, id=0, ineq=np.inf, slackN=np.inf, lipV=0, lipP=0, rep=0); active = 0; prop = np.inf
for mods, vg in cases:
    W = group(mods); T = char_table(mods, W); idx = {w: i for i, w in enumerate(W)}
    V = sorted(gen(mods, vg)); nW = len(W)
    Zh = [j for j in range(nW) if all(abs(T[idx[v], j]-1) < 1e-9 for v in V)]           # Z^ = annihilator of V
    assert len(Zh)*len(V) == nW
    add = lambda x, y: tuple((a+b) % m for a, b, m in zip(x, y, mods))
    def reps(shuffle):
        seen = set(); R = []
        order = list(range(nW))
        if shuffle: rng.shuffle(order)
        for j in order:
            if j not in seen:
                R.append(j); seen |= {idx[add(W[j], W[z])] for z in Zh}
        return R
    R = reps(False); assert len(R) == len(V)
    # characters of Z = W/V restricted to Z^: one representative of each nontrivial coset
    cos = {}
    for w in W:
        key = tuple(np.round(T[idx[w], Zh], 6)); cos.setdefault(key, w)
    nontriv = [w for key, w in cos.items() if not np.allclose(T[idx[w], Zh], 1)]
    X = T[[idx[w] for w in nontriv]][:, Zh]
    out = [w for w in W if w not in V]
    for rep in range(6):
        k = rng.integers(1, len(out)+1); A = [out[i] for i in rng.choice(len(out), k, replace=False)]
        TA = T[[idx[a] for a in A]]
        delta = float(rng.choice([0.05, 0.2, 0.5, 0.8])); size = float(rng.choice([0.3, 1.0, 3.0]))
        def outer(M, RR):
            nuW = np.zeros(nW); vals = []; ups = []; ints = []
            for j in RR:
                Mz = M*TA[:, j]; H = (Mz @ TA[:, Zh]).real
                lo, up, nu = solve(H, X, delta); vals.append(lo); ups.append(up); ints.append((H*nu).sum())
                for i, z in enumerate(Zh): nuW[idx[add(W[j], W[z])]] += nu[i]/len(RR)
            return np.array(vals), np.array(ups), nuW, np.array(ints)
        M = size*(rng.normal(size=k)+1j*rng.normal(size=k)); p = M @ TA
        lo, up, nuW, ints = outer(M, R); tot += 1
        worst['gap'] = max(worst['gap'], (up-lo).max())
        co = np.abs(T.conj() @ nuW); co[idx[tuple([0]*len(mods))]] = 0
        worst['inP'] = max(worst['inP'], co.max()-delta); active += co.max() > delta-1e-6
        mid = (p @ nuW).real
        worst['id'] = max(worst['id'], abs(mid-ints.mean()))
        worst['ineq'] = min(worst['ineq'], mid-lo.mean())
        # N_delta(A) >= |int p dnu| / |p|_inf by definition, so the first inequality of (1.2) needs only |int| >= Re int
        worst['slackN'] = min(worst['slackN'], abs(p @ nuW)-mid)
        lo2, up2, nuW2, _ = outer(M, reps(True)); worst['rep'] = max(worst['rep'], abs(nuW-nuW2).max())
        M2 = M+rng.choice([1e-2, 0.3])*(rng.normal(size=k)+1j*rng.normal(size=k)); l1 = np.abs(M-M2).sum()
        lo3, up3, _, _ = outer(M2, R)
        worst['lipV'] = max(worst['lipV'], abs(lo.mean()-lo3.mean())/l1)
        worst['lipP'] = max(worst['lipP'], abs(np.abs(p).max()-np.abs(M2 @ TA).max())/l1)
print('cases', tot, '(with an active constraint:', active, ')')
print('largest duality gap                                   ', f"{worst['gap']:.2e}")
print('nu_(M) in P_delta(W^): max |coefficient| - delta <=   ', f"{worst['inP']:.2e}")
print('identity Re int p dnu_(M) = mean of int H dnu*: error ', f"{worst['id']:.2e}")
print('second inequality of (1.2): smallest difference       ', f"{worst['ineq']:.3e}")
print('|int p| - Re int p, smallest                          ', f"{worst['slackN']:.3e}")
print('Lipschitz quotients in the l1 norm (bound 1): V-mean  ', f"{worst['lipV']:.4f}", ' |p|_inf', f"{worst['lipP']:.4f}")
print('nu_(M) independent of the representatives: difference ', f"{worst['rep']:.2e}")
