"""
Adversarial test of the main inequality on small models (auditor B).

For f with ||f||<=1 and lost sets L(e) (one lost label out of S for every start window / unit e; no exceptional sets) let
   c(f,L) = max { c : E F_s = c f + error, F_s in A_s(eta) (bounds (3.1)), node norm of the error <= err }
          = min { E val_s(y) + err N(y) : y(f) = 1 }.
Alternating minimization over (y, L, f); every step does not increase c:
   (1) LP for F_s: gives c and an optimal y with its certificates phi_s, D_s (Lemma 4.1);
   (2) new lost labels L(e), coordinate descent for the certificate value;
   (3) LP for f: maximize y(f), ||f||<=1, all quiet windows stay quiet, all inactive windows stay inactive.
"""
import sys, time
import numpy as np, highspy, scipy.sparse as sp
from model import *
from lp import status, served
from gen import gen_f

def run_lp(cost, lb, ub, I, J, X, lo, hi, nV, maximize=False):
    Am = sp.csr_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(len(lo), nV))
    H = highspy.Highs(); H.setOptionValue('output_flag', False); H.setOptionValue('threads', 1)
    lp = highspy.HighsLp(); lp.num_col_ = nV; lp.num_row_ = len(lo)
    lp.col_cost_ = -cost if maximize else cost
    lp.col_lower_ = lb; lp.col_upper_ = ub; lp.row_lower_ = lo; lp.row_upper_ = hi
    lp.a_matrix_.format_ = highspy.MatrixFormat.kRowwise
    lp.a_matrix_.start_ = Am.indptr; lp.a_matrix_.index_ = Am.indices; lp.a_matrix_.value_ = Am.data
    H.passModel(lp); H.setOptionValue('solver', 'ipm'); H.setOptionValue('run_crossover', 'off'); H.run()
    sol = H.getSolution()
    return str(H.getModelStatus()), np.array(sol.col_value), np.array(sol.row_dual)

INF = highspy.kHighsInf

K1 = 1.0      # bound at served places (1 in the text; a larger value removes the trivial loss at single points)

def solveF(M, f, p, us, ws, eta, err):
    S, A, nc, nn, h = len(p), M.A, M.nc, M.nn, M.h
    F = lambda s, t, b: (s*(A+1)+t)*nn+b
    nF = S*(A+1)*nn
    Z = lambda t, b: nF+t*nn+b
    nV = nF+(A+1)*nn+1; cV = nV-1
    leaf = np.array([M.strand_node[c] for c in range(nc)])
    I, J, X, lo, hi = [], [], [], [], []; row = 0; K = {}
    ch = [(b, e) for b in M.inner for e in M.nodes[b]['ch']]
    par = np.array([b for b, e in ch]); chn = np.array([e for b, e in ch])
    sg, jg, cg = [x.ravel() for x in np.meshgrid(np.arange(S), np.arange(A), np.arange(nc), indexing='ij')]
    k = sg.size; r_ = row+np.arange(k)
    I += [r_, r_]; J += [F(sg, jg+1, leaf[cg]), F(sg, jg, leaf[cg])]; X += [np.ones(k), -np.ones(k)]
    bd = h*np.where(us, K1, eta).ravel(); lo.append(-bd); hi.append(bd); K['phi'] = (row, k); row += k
    sg, tg, qg = [x.ravel() for x in np.meshgrid(np.arange(S), np.arange(A+1), np.arange(len(ch)), indexing='ij')]
    k = sg.size; r_ = row+np.arange(k)
    I += [r_, r_]; J += [F(sg, tg, chn[qg]), F(sg, tg, par[qg])]; X += [np.ones(k), -np.ones(k)]
    jt = np.maximum(np.arange(A+1)-1, 0)
    wb = np.stack([np.where(ws[b][:, jt], K1, eta)*M.r[b] for b in par], axis=2).ravel()
    lo.append(-wb); hi.append(wb); K['D'] = (row, k); row += k
    jg, cg = [x.ravel() for x in np.meshgrid(np.arange(A), np.arange(nc), indexing='ij')]; k = jg.size; r_ = row+np.arange(k)
    for s in range(S):
        I += [r_, r_]; J += [F(s, jg+1, leaf[cg]), F(s, jg, leaf[cg])]; X += [np.full(k, p[s]), np.full(k, -p[s])]
    I.append(r_); J.append(np.full(k, cV)); X.append(-(f[jg+1, cg]-f[jg, cg]))
    lo.append(np.full(k, -err*h)); hi.append(np.full(k, err*h)); K['v'] = (row, k); row += k
    tg, qg = [x.ravel() for x in np.meshgrid(np.arange(A+1), np.arange(len(ch)), indexing='ij')]; k = tg.size; r_ = row+np.arange(k)
    isleaf = np.array([not M.nodes[e]['ch'] for e in chn])[qg]
    I.append(r_); J.append(Z(tg, par[qg])); X.append(-np.ones(k))
    I.append(r_[~isleaf]); J.append(Z(tg[~isleaf], chn[qg][~isleaf])); X.append(np.ones((~isleaf).sum()))
    for s in range(S):
        I.append(r_[isleaf]); J.append(F(s, tg[isleaf], chn[qg][isleaf])); X.append(np.full(isleaf.sum(), p[s]))
    I.append(r_[isleaf]); J.append(np.full(isleaf.sum(), cV)); X.append(-f[tg[isleaf], M.lo[chn[qg][isleaf]]])
    wb = err*M.r[par[qg]]; lo.append(-wb); hi.append(wb); K['g'] = (row, k); row += k
    cost = np.zeros(nV); cost[cV] = -1.0
    lb = np.full(nV, -INF); ub = np.full(nV, INF)
    for s in range(S): lb[F(s, 0, 0)] = ub[F(s, 0, 0)] = 0.0
    zz = (Z(np.arange(A+1)[:, None], leaf[None, :])).ravel(); lb[zz] = ub[zz] = 0.0
    st, x, dual = run_lp(cost, lb, ub, I, J, X, np.concatenate(lo), np.concatenate(hi), nV)
    y = -dual; get = lambda k, shape: y[K[k][0]:K[k][0]+K[k][1]].reshape(shape)
    phi = get('phi', (S, A, nc))/p[:, None, None]; D = get('D', (S, A+1, len(ch)))/p[:, None, None]/h
    v = -get('v', (A, nc)); G = -get('g', (A+1, len(ch))); g = np.zeros((A+1, nc))
    for q, (b, e) in enumerate(ch):
        if not M.nodes[e]['ch']: g[:, M.lo[e]] = G[:, q]/h
    N = h*abs(v).sum()+sum(M.r[b]*abs(G[:, q]).sum() for q, (b, e) in enumerate(ch))
    return dict(status=st, c=x[cV], phi=phi, D=D, v=v, g=g, ch=ch, N=N, Fs=x[:nF].reshape(S, A+1, nn))

def quiet_flags(M, st, lam, nstar):
    """q[n][a,c] = True if some k-window (K,b), b containing c, of index n and position a is quiet; ina[t,beta] = True if inactive at a window containing t"""
    K0, busyk, active, W1, units = st; R, Np, A = M.R, M.Np, M.A
    q = {}
    for V in K0.windows:
        n, a, b = V
        L_ = R**(Np-n)
        q.setdefault(n, np.zeros((max(1, -(-A//L_)), M.nc), bool))
        if not busyk[V]: q[n][a, M.lo[b]:M.hi[b]] = True
    ina = np.zeros((A+1, M.nn), bool)
    for V in active:
        if not active[V]:
            lo, hi = K0.iv(V); ina[max(lo, 0):min(hi, A)+1, V[2]] = True
    return q, ina

def solvef(M, v, g, q, ina, kap, mu):
    A, nc, nn, h, R, Np = M.A, M.nc, M.nn, M.h, M.R, M.Np
    fV = lambda t, c: t*nc+c
    nf = (A+1)*nc; off = nf
    mx = {}
    for i in range(Np+1):            # intervals of length R^i atoms
        k = A//R**i; mx[i] = (off, off+k*nc, k); off += 2*k*nc
    top = lambda t, b: off+t*nn+b
    bot = lambda t, b: off+(A+1)*nn+t*nn+b
    nV = off+2*(A+1)*nn
    I, J, X, lo, hi = [], [], [], [], []; row = 0
    def add(cols, coefs, l, u):
        nonlocal row
        k = cols[0].size; r_ = row+np.arange(k)
        for cc, xx in zip(cols, coefs): I.append(r_); J.append(cc); X.append(np.full(k, float(xx)))
        lo.append(np.broadcast_to(np.asarray(l, float), (k,)).copy()); hi.append(np.broadcast_to(np.asarray(u, float), (k,)).copy()); row += k
    tg, cg = [x.ravel() for x in np.meshgrid(np.arange(A), np.arange(nc), indexing='ij')]
    add([fV(tg+1, cg), fV(tg, cg)], [1, -1], -h, h)
    for i in range(Np+1):
        o1, o2, k = mx[i]
        ag, cg = [x.ravel() for x in np.meshgrid(np.arange(k), np.arange(nc), indexing='ij')]
        if i == 0:
            for d in (0, 1):
                add([o1+ag*nc+cg, fV(ag+d, cg)], [1, -1], 0, INF); add([o2+ag*nc+cg, fV(ag+d, cg)], [1, -1], -INF, 0)
        else:
            p1, p2, k0 = mx[i-1]
            for d in range(R):
                add([o1+ag*nc+cg, p1+(R*ag+d)*nc+cg], [1, -1], 0, INF); add([o2+ag*nc+cg, p2+(R*ag+d)*nc+cg], [1, -1], -INF, 0)
    kk = kap*(1-1e-3)
    for n, fl in q.items():
        i = min(Np-n, Np); o1, o2, k = mx[i]; L_ = R**(Np-n)*h
        a, c = np.nonzero(fl)
        for d in (-1, 0, 1):
            for e in (-1, 0, 1):
                ok = (a+d >= 0) & (a+d < k) & (a+e >= 0) & (a+e < k)
                if ok.any(): add([o1+(a[ok]+d)*nc+c[ok], o2+(a[ok]+e)*nc+c[ok]], [1, -1], -INF, kk*L_)
    t = np.arange(A+1)
    for b in range(nn):
        chs = M.nodes[b]['ch']
        if not chs:
            add([top(t, b), fV(t, M.lo[b])], [1, -1], 0, INF); add([bot(t, b), fV(t, M.lo[b])], [1, -1], -INF, 0)
        else:
            for e in chs:
                add([top(t, b), top(t, e)], [1, -1], 0, INF); add([bot(t, b), bot(t, e)], [1, -1], -INF, 0)
            bd = np.where(ina[:, b], mu*(1-1e-3), 1.0)*M.r[b]
            add([top(t, chs[0]), bot(t, chs[1])], [1, -1], -INF, bd); add([top(t, chs[1]), bot(t, chs[0])], [1, -1], -INF, bd)
    cost = np.zeros(nV); cf = h*g.copy(); cf[1:] += v; cf[:-1] -= v; cost[:nf] = cf.ravel()
    lb = np.full(nV, -INF); ub = np.full(nV, INF); lb[0] = ub[0] = 0.0
    st, x, _ = run_lp(cost, lb, ub, I, J, X, np.concatenate(lo), np.concatenate(hi), nV, maximize=True)
    f = x[:nf].reshape(A+1, nc)
    return st, f, float((cf*f).sum())

def node_events(M, S, lam, busyk, W1, units):
    """events E(j,beta) for all atoms and inner nodes"""
    A = M.A; ev = {}
    for b in M.inner:
        n = M.rk[b]-lam; L_ = M.R**(M.Np-n)
        for j in range(A):
            a0 = j//L_; s = set()
            for a in range(a0-2, a0+3):
                if busyk.get((n, a, b), False): s.add(('s', W1[(n, a, b)]))
            for u in units[b]:
                if u[0] <= j and j+1 <= u[1]: s.add(('u', b)+u)
            ev[j, b] = frozenset(s)
    return ev

def Lstep(M, S, st, lam, L, phi, D, ch, rng, sweeps=4):
    K0, busyk, active, W1, units = st; A = M.A
    w1 = {}                       # weight of (event, s) from the final points
    aph = np.abs(phi)*M.h
    for c in range(M.nc):
        b = M.strand_node[c]
        for j in range(A):
            V = (M.Np, j, b)
            if busyk[V]:
                e = ('s', W1[V]); w1[e] = w1.get(e, 0)+aph[:, j, c]
    ev = node_events(M, S, lam, busyk, W1, units); gr = {}
    jt = np.maximum(np.arange(A+1)-1, 0)
    for q, (b, e) in enumerate(ch):
        aD = np.abs(D[:, :, q])*M.h*M.r[b]
        for t in range(A+1):
            s = ev[jt[t], b]
            if s: gr[s] = gr.get(s, 0)+aD[:, t]
    inc = {}
    for s in gr:
        for e in s: inc.setdefault(e, []).append(s)
    es = sorted(set(w1) | set(inc), key=str)
    def gain(L): return sum(w1[e][L[e]] for e in w1)+sum(gr[s][L[next(iter(s))]] for s in gr if len({L[e] for e in s}) == 1)
    for e in es: L.setdefault(e, int(rng.integers(S)))
    g0 = gain(L)
    for _ in range(sweeps):
        rng.shuffle(es); ch_ = False
        for e in es:
            val = np.array(w1.get(e, np.zeros(S)), float).copy()
            for s in inc.get(e, []):
                oth = {L[x] for x in s if x != e}
                if len(oth) == 0: val += gr[s]
                elif len(oth) == 1: k = next(iter(oth)); val[k] += gr[s][k]
            k = int(val.argmax())
            if val[k] > val[L[e]]+1e-12: L[e] = k; ch_ = True
        if not ch_: break
    return L, g0, gain(L), len(es)

def inherit(M, old, Lold, new, rng, S):
    K0, busyk, active, W1, units = old; L = {}
    for V, W in new[3].items():
        e = ('s', W)
        if e not in L: L[e] = Lold.get(('s', W1.get(W)), int(rng.integers(S)))
    for b, us in new[4].items():
        for u in us:
            k = None
            for uo in units[b]:
                if uo[0] <= u[0] and u[1] <= uo[1]: k = Lold.get(('u', b)+uo)
            L[('u', b)+u] = int(rng.integers(S)) if k is None else k
    return L

def evaluate(M, f, L, S, p, kap, mu, lam, ns, eta, err, st=None):
    st = st or status(M, f, kap, mu, lam, ns)
    eye = np.eye(S, dtype=bool)
    us, ws = served(M, S, lam, st[1], st[3], st[4], lambda e: eye[L[e]])
    return st, solveF(M, f, p, us, ws, eta, err)

def random_start(M, rng, kap, mu, lam, ns):
    """random functional, random family of windows that are required to be quiet"""
    K0 = Forest(M, lam, 0, ns); A = M.A
    pst = float(rng.uniform(0.05, 0.6)); busyk = {}; st = [(V, False) for V in K0.roots]
    while st:
        V, b = st.pop()
        L_ = M.R**(M.Np-V[0])
        if not b and L_*kap*M.R >= 1.0 and rng.random() < (pst if L_ <= A else 0.0): b = True
        busyk[V] = b
        st.extend((W, b) for W in K0.ch[V])
    active = {}; pa = float(rng.uniform(0, 1))
    for V in K0.windows:
        if K0.at_node(V): active[V] = busyk[V] or rng.random() < pa
    fake = (K0, busyk, active, None, None)
    q, ina = quiet_flags(M, fake, lam, ns)
    v = rng.normal(size=(A, M.nc)); kind = int(rng.integers(0, 4))
    if kind >= 1:                # multi-scale signs
        v = np.zeros((A, M.nc))
        for i in range(int(rng.integers(1, M.Np+1))):
            l = M.R**i; k = A//l
            for b in range(M.nn): v[:, M.lo[b]:M.hi[b]] += (rng.normal(size=k)*rng.random()).repeat(l)[:, None]
        if kind == 3: v = np.sign(v)
    g = np.zeros((A+1, M.nc))
    if rng.random() < 0.7:
        for b in M.inner:
            a, e = M.nodes[b]['ch']; k = int(rng.integers(1, 6)); ts = rng.integers(0, A+1, k); x = rng.normal(size=k)*rng.random()*10
            for t_, x_ in zip(ts, x): g[t_, M.lo[a]] += x_/M.h/50; g[t_, M.lo[e]] -= x_/M.h/50
    _, f, val = solvef(M, v, g, q, ina, kap, mu)
    return f

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); kap, mu, eta, err = map(float, sys.argv[9:13]); rounds = int(sys.argv[13]); K1 = float(sys.argv[14]) if len(sys.argv) > 14 else 1.0
    M = Model(m, R, N, Np); p = np.full(S, 1.0/S); triv = (K1*(S-1)+eta)/S+err; ns = lam+1
    while 4*R**(-ns) >= kap: ns += 1
    best = 9
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+3*10**7); t0 = time.time()
        f = random_start(M, rng, kap, mu, lam, ns); nf = M.dnorm(f)
        if nf < 1e-6: continue
        st = status(M, f, kap, mu, lam, ns); L = {}
        for V in set(st[3].values()): L[('s', V)] = int(rng.integers(S))
        for b, us in st[4].items():
            for u in us: L[('u', b)+u] = int(rng.integers(S))
        if not L: continue
        hist = []; c_ = None
        for it in range(rounds):
            st, r = evaluate(M, f, L, S, p, kap, mu, lam, ns, eta, err, st)
            hist.append(r['c'])
            if len(hist) > 3 and hist[-3]-hist[-1] < 1e-5: break
            L, g0, g1, nev = Lstep(M, S, st, lam, L, r['phi'], r['D'], r['ch'], rng)
            q, ina = quiet_flags(M, st, lam, ns)
            s_, f2, val = solvef(M, r['v'], r['g'], q, ina, kap, mu)
            if val > 1+1e-7:
                st2 = status(M, f2, kap, mu, lam, ns); L = inherit(M, st, L, st2, rng, S); f, st = f2, st2
        lens = sorted({V[0] for V in st[3].values()})
        best = min(best, hist[-1])
        print(sys.argv[1:7], 'seed', seed, 'c: start %.4f end %.4f (single point bound %.4f) rounds %d  start windows %d (indices %s) units %d  N(y) %.2f  slope max %.2f mean %.2f  time %.0f' % (
            hist[0], hist[-1], triv, len(hist), len(set(st[3].values())), lens, sum(len(u) for u in st[4].values()), r['N'], np.abs(np.diff(f, axis=0)).max()/M.h, np.abs(np.diff(f, axis=0)).mean()/M.h, time.time()-t0), flush=True)
    print('BEST', best)
