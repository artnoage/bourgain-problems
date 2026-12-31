#!/usr/bin/env python3
"""
Adversarial test of the deterministic implication  (n1)-(n4) ==> N  in the proof of (S5).

Label k=1 is the conditioned label (i_1=i fixed), label 2 is another label of J, label 3 stands for all the others.
N_1, N_2 : arbitrary finite exceptional sets, only (n1) is imposed (no point of the net E' lies in N_2).
We maximise |What_J(p) - v| over all functions f_1,f_2,f_3,W_J,W_{J\\1},W_{J\\2} with (W0), (n2), (n3), (n4) and the
S-events contained in "p is kept" (Case B: "p and p_1 are kept").
Output: for the Cases A1, A2, B   max |What-v|/(eta rho)   (claim: <= 1),
        for Case A3   max (|What-v| - eta rho)^+ / ((Abar+1) max(D(p),theta_3 rho))   (claim: <= C absolute).
"""
import sys, math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from lp_s2 import Strand, Conf, partition, refs, nrm, TH, I0, I1

ETA = 0.5
C1 = float(__import__('os').environ.get('C1','0.05'))
ETAS = C1*TH*ETA/26


def make_net(conf, xs, rho, th3, rng):
    """the net E' of the proof: classes = (cell of diameter <= th3 rho/4) x (D-interval)"""
    cell = th3*rho/4/math.sqrt(2)
    order = rng.permutation(len(conf.pts))
    net = {}
    for z in order:
        x = conf.xh(z); D = conf.pts[z][2]
        if np.linalg.norm(x-xs) > 2*rho or D > 2*rho:
            continue
        ix = (math.floor((x[0]-xs[0])/cell), math.floor((x[1]-xs[1])/cell))
        if D <= th3*rho/2:
            j = -1
        else:
            j = math.ceil(math.log(D/(th3*rho/2))/math.log(math.sqrt(2)) - 1e-12)
        net.setdefault((ix, j), z)
    return set(net.values())


def solve(conf, xs, rho, th3, p, p1, case, Abar, rng):
    """case in A1,A2,A3,B"""
    K = {'A1': None, 'A2': 1, 'A3': 2, 'B': 1}[case]
    pl = [p] if case != 'B' else [p, p1]
    ref = {}
    if K:
        rr = refs(conf, K, sorted(set(pl)), rng)
        for z in pl:
            if rr[z] is None:
                return None
            ref[z] = rr[z]
    zs = sorted(set(pl) | set(z for r in ref.values() for z in r))
    times = sorted(set([xs[0]] + [conf.pts[z][1] for z in zs]))
    ws = sorted(set(conf.pts[z][0] for z in zs))
    Y = np.array([[conf.strands[w](t) for w in ws] + [xs[1]] for t in times])     # last column: the line y=y_*
    nT, nW = Y.shape
    Tidx = {t: a for a, t in enumerate(times)}; Widx = {w: a for a, w in enumerate(ws)}
    ast = Tidx[xs[0]]; bst = nW-1
    fn = ['f1', 'f2', 'f3', 'W', 'W1', 'W2']
    nn = nT*nW
    var = lambda g, a, b: fn.index(g)*nn + a*nW + b
    st = dict(nv=len(fn)*nn, nr=0)
    rows, cols, vals, rhs = [], [], [], []
    def add1(terms, b):
        for c, v in terms:
            rows.append(st['nr']); cols.append(v); vals.append(c)
        rhs.append(b); st['nr'] += 1
    def add(terms, b):
        add1(terms, b); add1([(-c, v) for c, v in terms], b)
    for a in range(nT):
        o = np.argsort(Y[a], kind='stable')
        for u, v in zip(o[:-1], o[1:]):
            dy = Y[a, v]-Y[a, u]
            for g in ('f1', 'f2', 'f3'):
                add([(1, var(g, a, v)), (-1, var(g, a, u))], dy)
            for W, fs in (('W', ('f1', 'f2', 'f3')), ('W1', ('f2', 'f3')), ('W2', ('f1', 'f3'))):
                t = [(1, var(W, a, v)), (-1, var(W, a, u))]
                for g in fs:
                    t += [(1, var(g, a, v)), (-1, var(g, a, u))]
                add(t, Abar*dy)
    for a in range(nT-1):
        for b in range(nW):
            L = math.hypot(times[a+1]-times[a], Y[a+1, b]-Y[a, b])
            for g in ('f1', 'f2', 'f3'):
                add([(1, var(g, a+1, b)), (-1, var(g, a, b))], L)
    def osc(terms_list, bound_terms, bound):
        """all values in terms_list lie in an interval [lo,lo+B]; B is the aux variable returned"""
        lo = st['nv']; B = st['nv']+1; st['nv'] += 2
        for v in terms_list:
            add1([(1, lo), (-1, v)], 0.0)
            add1([(1, v), (-1, lo), (-1, B)], 0.0)
        return B
    # (n2), (n3)
    dst = conf.d(1, xs)
    def lateral(b, W):
        vs = [var(W, ast, j) for j in range(nW) if abs(Y[ast, j]-xs[1]) <= 100*b]
        B = osc(vs, None, None)
        add1([(1, B)], C1*ETA*b)
    for W in ('W', 'W1'):
        lateral(rho, W)
        if case == 'B' and dst < math.inf:
            lateral(dst, W)
    # (n4)
    nodes = [(a, b) for a in range(nT) for b in range(nW) if math.hypot(times[a]-xs[0], Y[a, b]-xs[1]) <= 100*rho]
    Bs = []
    for g in ('f2', 'f3'):
        Bs.append(osc([var(g, a, b) for a, b in nodes], None, None))
    add1([(1, Bs[0]), (1, Bs[1])], C1*ETA*rho)
    def node(z):
        w, t, D = conf.pts[z]
        return Tidx[t], Widx[w]
    def Sev(W, z):
        a0, b0 = node(z); D = conf.pts[z][2]; t0 = conf.pts[z][1]
        for a in range(nT):
            if a != a0:
                add([(1, var(W, a, b0)), (-1, var(W, a0, b0))], ETAS*max(abs(times[a]-t0), D))
    for z in pl:
        if not K:
            Sev('W', z)
        else:
            Sev('W%d' % K, z)
            for zz in ref[z]:
                Sev('W', zz); Sev('W%d' % K, zz)
    obj = {}
    def addo(c, v):
        obj[v] = obj.get(v, 0)+c
    def What(z, s):
        a0, b0 = node(z)
        if not K:
            addo(s, var('W', a0, b0))
        else:
            Wk = 'W%d' % K
            addo(s, var(Wk, a0, b0))
            for zz, c in ref[z].items():
                az, bz = node(zz)
                addo(s*c, var('W', az, bz)); addo(-s*c, var(Wk, az, bz))
    What(p, 1)
    if case == 'B':
        What(p1, -1)
    else:
        addo(-1, var('W', ast, bst))
    nv = st['nv']
    A = coo_matrix((vals, (rows, cols)), shape=(st['nr'], nv)).tocsr()
    c = np.zeros(nv)
    for v, cc in obj.items():
        c[v] = -cc
    res = linprog(c, A_ub=A, b_ub=np.array(rhs), bounds=[(-1e4, 1e4)]*nv, method='highs')
    if res.status != 0:
        print('status', res.status, res.message); return None
    return -res.fun


def random_conf5(rng):
    conf = Conf(rng)
    rho = 10**rng.uniform(-3, -0.1)
    th3 = 10**rng.uniform(-1.5, 0)
    xs = np.array([rng.uniform(-4.8, 4.8), rng.uniform(-3, 3)])
    def newpt(x, D=None, affp=.6):
        aff = rng.random() < affp
        conf.strands.append(Strand(rng, x[1], x[0], aff))
        if D is None:
            D = 0.0
        if D == 0.0 and not aff:
            D = rho*10**rng.uniform(-3, 0)
        conf.pts.append((len(conf.strands)-1, x[0], min(D, 1.0)))
    n = rng.integers(10, 80)
    for _ in range(n):
        r = rho*math.sqrt(rng.random()); a = rng.uniform(0, 2*np.pi)
        x = xs + r*np.array([math.cos(a), math.sin(a)])
        x[0] = min(max(x[0], I0), I1)
        newpt(x, 0.0 if rng.random() < .5 else rho*10**rng.uniform(-3, 0))
    # far points at ||.||-distances up to 10^2 rho
    for _ in range(rng.integers(3, 25)):
        dd = rho*10**rng.uniform(-1, 2.2)
        lam = rng.random()
        x = np.array([xs[0]+rng.choice([-1, 1])*(1-lam)*dd/TH, xs[1]+rng.choice([-1, 1])*lam*dd])
        x[0] = min(max(x[0], I0), I1)
        newpt(x, 0.0 if rng.random() < .5 else dd*10**rng.uniform(-2, 0))
    return conf, xs, rho, th3


if __name__ == '__main__':
    seed = int(sys.argv[1]); n = int(sys.argv[2]); Abar = float(sys.argv[3])
    rng = np.random.default_rng(1000+seed)
    out = {c: [] for c in ('A1', 'A2', 'A3', 'B')}
    for it in range(n):
        conf, xs, rho, th3 = random_conf5(rng)
        inside = [z for z in range(len(conf.pts)) if np.linalg.norm(conf.xh(z)-xs) <= rho and conf.pts[z][2] <= rho]
        if len(inside) < 2:
            continue
        net = make_net(conf, xs, rho, th3, rng)
        npt = len(conf.pts)
        case = ('A1', 'A2', 'A3', 'B')[it % 4]
        p, p1 = rng.choice(inside, 2, replace=False)
        if case == 'A1':
            conf.N[1] = set(z for z in range(npt) if rng.random() < .3 and z != p)
        elif case == 'A2':
            conf.N[1] = set(z for z in range(npt) if rng.random() < .6) | {p}
            if not (conf.H(1) and conf.d(1, xs) <= 6*rho):
                continue
        elif case == 'A3':
            # p exceptional for label 2, no point of the net is
            cand = [z for z in inside if z not in net]
            if not cand:
                continue
            p = cand[rng.integers(len(cand))]
            conf.N[2] = (set(z for z in range(npt) if rng.random() < .7) | {p}) - net
            conf.N[1] = set(z for z in range(npt) if rng.random() < .3 and z != p)
        else:
            m = 6*10**rng.uniform(0, 1.0)
            conf.N[1] = set(z for z in range(npt) if max(nrm(conf.xh(z)-xs), conf.pts[z][2]) <= m*rho or rng.random() < .3)
            if not conf.H(1) and rng.random() < .8:
                continue
            assert conf.d(1, xs) > 6*rho
        v = solve(conf, xs, rho, th3, int(p), int(p1), case, Abar, rng)
        if v is None:
            continue
        if case == 'A3':
            out[case].append(max(0, v-ETA*rho)/((Abar+1)*max(conf.pts[p][2], th3*rho)))
        else:
            out[case].append(v/(ETA*rho))
    for c, vals in out.items():
        if vals:
            print(f'seed {seed} Abar {Abar} case {c}: n={len(vals):4d} max={max(vals):8.4f} mean={np.mean(vals):8.4f}', flush=True)
