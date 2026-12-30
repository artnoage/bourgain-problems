"""Adversarial search against the chasing lemma, in the equivalent primal form

   for all x:P->B(R^h), L: there are a(P) in A_{L(P)} (predictable = one choice per node of the forest) with
   |V(P)(s)| <= K for all P,s,   V(P)=V(P^-)+(a(P)-a(P^-))x(P),  V=0 at the root.

(LP; the Euclidean ball is replaced by a regular polygon for h=2.)  Alternating ascent in (x,L).
Numerical evidence only.
"""
import numpy as np, scipy.sparse as sp, sys, time
import highspy
from scipy.optimize import linprog

def forest(kind, n):
    """returns parent array; node 0 is the root; nodes in topological order"""
    if kind == 'path':
        return np.arange(-1, n - 1)
    if kind == 'bin':
        N = 2 ** n - 1
        return np.array([-1] + [(i - 1) // 2 for i in range(1, N)])
    raise ValueError

def solve(par, x, Lmask, p, tau, dirs, hi=3.0):
    """LP. x: (N,h); Lmask: (N,S) bool. returns K, a, lam (N,S,h)"""
    N, h = x.shape; S = len(p)
    # variables: a[N*S], V[N*S*h], K
    na = N * S; nv = N * S * h; nvar = na + nv + 1
    ia = lambda P, s: P * S + s
    lb = np.empty(nvar); ub = np.empty(nvar)
    lb[:na] = -tau; ub[:na] = hi
    L = Lmask.reshape(-1)
    ub[:na][L] = tau
    lb[na:] = -np.inf; ub[na:] = np.inf
    lb[-1] = 0
    # V=0 at the root
    Vidx = lambda P, s, c: na + (P * S + s) * h + c
    lb[na:na + S * h] = 0; ub[na:na + S * h] = 0
    rows = []; cols = []; vals = []; beq = []
    r = 0
    # densities
    PP = np.repeat(np.arange(N), S); SS = np.tile(np.arange(S), N)
    rows.append(PP); cols.append(PP * S + SS); vals.append(np.tile(p, N)); beq.append(np.ones(N)); r = N
    nr = np.arange(1, N)
    for c in range(h):
        P = np.repeat(nr, S); s = np.tile(np.arange(S), N - 1); R = r + np.arange(len(P))
        Q = par[P]
        rows += [R, R, R, R]
        cols += [Vidx(P, s, c), Vidx(Q, s, c), ia(P, s), ia(Q, s)]
        vals += [np.ones(len(P)), -np.ones(len(P)), -x[P, c], x[P, c]]
        beq.append(np.zeros(len(P))); r += len(P)
    Aeq = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(r, nvar))
    beq = np.concatenate(beq)
    P = np.repeat(nr, S); s = np.tile(np.arange(S), N - 1); M = len(P)
    rows = []; cols = []; vals = []
    for d, u in enumerate(dirs):
        R = d * M + np.arange(M)
        for c in range(h):
            rows.append(R); cols.append(Vidx(P, s, c)); vals.append(np.full(M, u[c]))
        rows.append(R); cols.append(np.full(M, nvar - 1)); vals.append(-np.ones(M))
    Aub = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(dirs) * M, nvar))
    c = np.zeros(nvar); c[-1] = 1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=beq, bounds=np.c_[lb, ub], method='highs')
    if res.status != 0:
        return None
    a = res.x[:na].reshape(N, S)
    mu = -res.ineqlin.marginals.reshape(len(dirs), N - 1, S)
    lam = np.zeros((N, S, h))
    lam[1:] = np.einsum('dps,dc->psc', mu, np.array(dirs))
    return res.x[-1], a, lam

def subtree_sum(par, lam):
    N = lam.copy()
    for i in range(len(par) - 1, 0, -1):
        N[par[i]] += N[i]
    return N

def search(kind, n, p, h, tau, gamma, iters, seed, ndir=8, hi=3.0, x0=None, L0=None, verbose=False):
    rng = np.random.default_rng(seed)
    par = forest(kind, n); N = len(par); S = len(p)
    dirs = [np.array([1.0]), np.array([-1.0])] if h == 1 else [np.array([np.cos(t), np.sin(t)]) for t in 2 * np.pi * np.arange(ndir) / ndir]
    def smallest_sets(phi):
        """for each node choose a set of prob <= gamma consisting of labels with the smallest phi (greedy)"""
        M = np.zeros((N, S), bool)
        for P in range(N):
            tot = 0
            for s in np.argsort(phi[P]):
                if tot + p[s] <= gamma + 1e-12:
                    M[P, s] = True; tot += p[s]
        return M
    if x0 is None:
        x = rng.normal(size=(N, h)); x /= np.linalg.norm(x, axis=1)[:, None]
    else: x = x0.copy()
    Lm = smallest_sets(rng.normal(size=(N, S))) if L0 is None else L0.copy()
    best = -1; bestxl = None; hist = []
    step = 0.5
    cur = solve(par, x, Lm, p, tau, dirs, hi)
    for it in range(iters):
        K, a, lam = cur
        hist.append(K)
        if K > best: best = K; bestxl = (x.copy(), Lm.copy())
        Nn = subtree_sum(par, lam)
        g = np.zeros((N, h))
        g[1:] = np.einsum('ps,psc->pc', (a[1:] - a[par[1:]]), Nn[1:])
        # phi_P(s) coefficient of a(P)(s)
        xN = np.einsum('pc,psc->ps', x, Nn)
        phi = xN.copy()
        phi[0] = 0
        np.add.at(phi, par[1:], -xN[1:])
        phi = phi / p[None, :]
        gn = np.linalg.norm(g, axis=1); 
        improved = False
        for trial in range(4):
            y = x.copy()
            mask = gn > 1e-12
            y[mask] = x[mask] + step * g[mask] / max(gn.max() if trial % 2 else 1e-300 + np.median(gn[mask]), 1e-300)
            nn = np.linalg.norm(y, axis=1); y = y / np.maximum(nn, 1)[:, None]
            L2 = Lm.copy()
            newL = smallest_sets(phi)
            pick = rng.random(N) < (1.0 if trial == 0 else 0.3)
            L2[pick] = newL[pick]
            c2 = solve(par, y, L2, p, tau, dirs, hi)
            if c2 is not None and c2[0] > K + 1e-9:
                x, Lm, cur = y, L2, c2; improved = True; step = min(step * 1.5, 4); break
            step *= 0.5
        if not improved:
            if step < 1e-3:
                # random kick
                step = 0.5
                k = rng.integers(1, max(2, N // 5))
                idx = rng.choice(N, k, replace=False)
                y = x.copy(); z = rng.normal(size=(k, h)); y[idx] = z / np.linalg.norm(z, axis=1)[:, None]
                c2 = solve(par, y, Lm, p, tau, dirs, hi)
                if c2 is not None and c2[0] > 0.97 * best: x, cur = y, c2
                else:
                    x, Lm = bestxl[0].copy(), bestxl[1].copy(); cur = solve(par, x, Lm, p, tau, dirs, hi)
        if verbose and it % 10 == 0: print(it, K, best, flush=True)
    return best, bestxl, hist

if __name__ == '__main__':
    t = time.time()
    for (nm, p, h, gamma) in [('h=1, 2 atoms (P(L)=1/2, NOT allowed)', np.ones(2) / 2, 1, .5),
                              ('h=1, 4 atoms, P(L)=1/4 (allowed)', np.ones(4) / 4, 1, .25)]:
        for n in (5, 10, 20, 40):
            b = max(search('path', n, p, h, 0.1, gamma, 40, sd)[0] for sd in range(3))
            print(nm, 'path', n, 'K >=', round(b, 4), ' time', round(time.time() - t, 1), flush=True)
