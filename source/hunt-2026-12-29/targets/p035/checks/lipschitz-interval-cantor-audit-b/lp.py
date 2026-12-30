"""
LP for the main inequality.  For given f and lost sets L(e) (J(s) is bad for e iff s in L(e), so all exceptional sets are empty):
    maximize c  subject to   E F_s = c f + error,   F_s in A_s with eta = eps,   error of norm <= eps  (node version).
The dual solution is a functional y with y(f)=1 and minimal   E val_s(y) + eps*N(y);  N(y) = sum h|v| + sum h r(beta)|g(t,beta^e)|.
"""
import numpy as np, highspy, sys, time
from model import *
from gen import *

def status(M, f, kap, mu, lam, nstar):
    R, A = M.R, M.A
    cl = lambda t: min(max(t, 0), A)
    K0 = Forest(M, lam, 0, nstar)
    busyk, active = {}, {}
    Dfn = {i: M.Df(f, i) for i in M.inner}
    for V in K0.windows:
        lo, hi = K0.iv(V); l = hi-lo
        seg = f[cl(lo-l):cl(hi+l)+1, M.lo[V[2]]:M.hi[V[2]]]
        busyk[V] = (seg.max(0)-seg.min(0)).max()/(l*M.h) >= kap
        if K0.at_node(V): active[V] = busyk[V] or Dfn[V[2]][cl(lo):cl(hi)+1].max() > mu
    W1 = {}; st = list(K0.roots)
    while st:
        V = st.pop()
        if busyk[V]:
            q = K0.par[V]; W1[V] = W1[q] if busyk[q] else V
        st.extend(K0.ch[V])
    units = {i: [] for i in M.inner}; byb = {}
    for V in active: byb.setdefault(V[2], []).append(V)
    for b, lst in byb.items():
        lst.sort(key=lambda V: V[1]); L_ = R**(M.Np-(M.rk[b]-lam))
        for V in lst:
            if active[V]:
                lo, hi = K0.iv(V); lo -= 2*L_; hi += 2*L_
                if units[b] and lo <= units[b][-1][1]: units[b][-1][1] = hi
                else: units[b].append([lo, hi])
    units = {b: [tuple(x) for x in l] for b, l in units.items()}
    return K0, busyk, active, W1, units

def EPsets(M, lam, tau, nstar, busyk, W1, units):
    """the sets E(P) for the quiet long test windows"""
    G = Forest(M, lam, tau, nstar); out = {}
    def kwins(n, b, lo, hi):
        L_ = M.R**(M.Np-n); a = lo//L_; o = []
        while a*L_ < hi:
            if (n, a, b) in busyk: o.append((n, a, b))
            a += 1
        return o
    for P in G.windows:
        lo, hi = G.iv(P)
        if not any(not busyk[V] for V in kwins(P[0], P[2], lo, hi)): continue
        ev = set()
        for X in G.ch[P]:
            for V in kwins(X[0], X[2], *G.iv(X)):
                if busyk[V]: ev.add(('s', W1[V]))
        if G.at_node(P):
            for u in units[P[2]]:
                if u[0] < hi and u[1] > lo: ev.add(('u', P[2])+u)
        out[P] = ev
    return G, out

def assign(EP, S, rng, frac=1/12):
    """random lost sets: single elements, with P(L(P)) <= frac for the uniform distribution on S"""
    kmax = int(np.floor(S*frac+1e-9)); L = {}
    inv = {}
    for P, ev in EP.items():
        for e in ev: inv.setdefault(e, []).append(P)
    es = sorted(inv, key=str); rng.shuffle(es)
    cur = {P: set() for P in EP}
    for e in es:
        cand = list(rng.permutation(S)); full = [P for P in inv[e] if len(cur[P]) >= kmax]
        ok = None
        for s in cand:
            if all(int(s) in cur[P] for P in full): ok = int(s); break
        m = np.zeros(S, bool)
        if ok is not None:
            m[ok] = True
            for P in inv[e]: cur[P].add(ok)
        L[e] = m
    return L

def served(M, S, lam, busyk, W1, units, Lget):
    """u_s(j,c), w_s(j,beta) in {0,1}: served final points and nodes"""
    A = M.A; us = np.zeros((S, A, M.nc), bool); ws = {}
    for c in range(M.nc):
        b = M.strand_node[c]
        for j in range(A):
            V = (M.Np, j, b)
            if busyk[V]: us[:, j, c] = ~Lget(('s', W1[V]))
    for b in M.inner:
        n = M.rk[b]-lam; L_ = M.R**(M.Np-n); w = np.zeros((S, A), bool)
        for j in range(A):
            a0 = j//L_
            for a in range(a0-2, a0+3):
                if busyk.get((n, a, b), False): w[:, j] |= ~Lget(('s', W1[(n, a, b)]))
            for u in units[b]:
                if u[0] <= j and j+1 <= u[1]: w[:, j] |= ~Lget(('u', b)+u)
        ws[b] = w
    return us, ws

def solve(M, f, p, us, ws, eps, verbose=False):
    S, A, nc, nn, h = len(p), M.A, M.nc, M.nn, M.h
    def F(s, t, b): return (s*(A+1)+t)*nn+b
    nF = S*(A+1)*nn
    def Z(t, b): return nF+t*nn+b
    nV = nF+(A+1)*nn+1; cV = nV-1
    leaf = np.array([M.strand_node[c] for c in range(nc)])
    I, J, X, lo, hi = [], [], [], [], []; row = 0
    kinds = []
    t0 = time.time()
    ch = [(b, e) for b in M.inner for e in M.nodes[b]['ch']]
    par = np.array([b for b, e in ch]); chn = np.array([e for b, e in ch])
    # slopes
    sg, jg, cg = np.meshgrid(np.arange(S), np.arange(A), np.arange(nc), indexing='ij')
    k = sg.size; r_ = row+np.arange(k)
    I += [r_, r_]; J += [F(sg.ravel(), jg.ravel()+1, leaf[cg.ravel()]), F(sg.ravel(), jg.ravel(), leaf[cg.ravel()])]; X += [np.ones(k), -np.ones(k)]
    bd = h*np.where(us, 1.0, eps).ravel(); lo.append(-bd); hi.append(bd); kinds.append(('phi', row, k)); row += k
    # increments
    sg, tg, qg = np.meshgrid(np.arange(S), np.arange(A+1), np.arange(len(ch)), indexing='ij')
    k = sg.size; r_ = row+np.arange(k)
    I += [r_, r_]; J += [F(sg.ravel(), tg.ravel(), chn[qg.ravel()]), F(sg.ravel(), tg.ravel(), par[qg.ravel()])]; X += [np.ones(k), -np.ones(k)]
    jt = np.maximum(np.arange(A+1)-1, 0)
    wb = np.stack([np.where(ws[b][:, jt], 1.0, eps)*M.r[b] for b in par], axis=2).ravel()
    lo.append(-wb); hi.append(wb); kinds.append(('D', row, k)); row += k
    # mean: slopes.   R = sum p F_s - c f at the strands
    jg, cg = np.meshgrid(np.arange(A), np.arange(nc), indexing='ij'); k = jg.size; r_ = row+np.arange(k)
    for s in range(S):
        I += [r_, r_]; J += [F(s, jg.ravel()+1, leaf[cg.ravel()]), F(s, jg.ravel(), leaf[cg.ravel()])]; X += [np.full(k, p[s]), np.full(k, -p[s])]
    I.append(r_); J.append(np.full(k, cV)); X.append(-(f[jg+1, cg]-f[jg, cg]).ravel())
    lo.append(np.full(k, -eps*h)); hi.append(np.full(k, eps*h)); kinds.append(('v', row, k)); row += k
    # mean: increments
    tg, qg = np.meshgrid(np.arange(A+1), np.arange(len(ch)), indexing='ij'); k = tg.size; r_ = row+np.arange(k)
    tr_, qr = tg.ravel(), qg.ravel(); isleaf = np.array([not M.nodes[e]['ch'] for e in chn])[qr]
    I.append(r_); J.append(Z(tr_, par[qr])); X.append(-np.ones(k))
    I.append(r_[~isleaf]); J.append(Z(tr_[~isleaf], chn[qr][~isleaf])); X.append(np.ones((~isleaf).sum()))
    for s in range(S):
        I.append(r_[isleaf]); J.append(F(s, tr_[isleaf], chn[qr][isleaf])); X.append(np.full(isleaf.sum(), p[s]))
    I.append(r_[isleaf]); J.append(np.full(isleaf.sum(), cV)); X.append(-f[tr_[isleaf], M.lo[chn[qr][isleaf]]])
    wb = eps*M.r[par[qr]]; lo.append(-wb); hi.append(wb); kinds.append(('g', row, k)); row += k
    import scipy.sparse as sp
    Am = sp.csr_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(row, nV))
    H = highspy.Highs(); H.setOptionValue('output_flag', bool(verbose)); H.setOptionValue('threads', 1)
    lp = highspy.HighsLp(); lp.num_col_ = nV; lp.num_row_ = row
    cost = np.zeros(nV); cost[cV] = -1.0
    lp.col_cost_ = cost; inf = highspy.kHighsInf
    lb = np.full(nV, -inf); ub = np.full(nV, inf)
    for s in range(S): lb[F(s, 0, 0)] = ub[F(s, 0, 0)] = 0.0       # normalization (constants)
    for q in range(nc): lb[Z(0, leaf[q])] = ub[Z(0, leaf[q])] = 0.0
    for t in range(A+1): 
        for q in range(nc): lb[Z(t, leaf[q])] = ub[Z(t, leaf[q])] = 0.0
    lp.col_lower_ = lb; lp.col_upper_ = ub
    lp.row_lower_ = np.concatenate(lo); lp.row_upper_ = np.concatenate(hi)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kRowwise
    lp.a_matrix_.start_ = Am.indptr; lp.a_matrix_.index_ = Am.indices; lp.a_matrix_.value_ = Am.data
    H.passModel(lp)
    H.setOptionValue('solver', 'ipm'); H.run()
    st = H.getModelStatus(); sol = H.getSolution()
    c = sol.col_value[cV]; y = -np.array(sol.row_dual)
    K = {k: (a, n) for k, a, n in kinds}
    def get(k, shape): a, n = K[k]; return y[a:a+n].reshape(shape)
    phi = get('phi', (S, A, nc))/p[:, None, None]
    D = get('D', (S, A+1, len(ch)))/p[:, None, None]/h
    v = -get('v', (A, nc)); G = -get('g', (A+1, len(ch)))
    g = np.zeros((A+1, nc))
    for q, (b, e) in enumerate(ch):
        if not M.nodes[e]['ch']: g[:, M.lo[e]] = G[:, q]/h
    return dict(status=str(st), c=c, phi=phi, D=D, v=v, g=g, ch=ch, time=time.time()-t0)
