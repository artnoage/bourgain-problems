#!/usr/bin/env python3
"""
Adversarial test of (S2) of Theorem S, for one fixed J.

For a random finite configuration (strands, points (w,t,D), arbitrary exceptional sets N_1, N_2 for the two labels
k=1,2 of J; a third label 3 is switched on too) we compute d_k, the partition of unity of Lemma S2, the reference
points of S.2 and then MAXIMIZE  |f_J(x(p)) + What_J(p) - f_J(x(p')) - What_J(p')| / R
over ALL functions f_1,f_2,f_3, W_J, W_{J\\1}, W_{J\\2} which satisfy only what (S2) assumes:
 f_j 1-Lipschitz, (W0) for J, J\\1, J\\2, the events F_J(p), F_J(p'), and the S-events in the definition of "kept".
This is a linear programme.  We only impose the constraints at the finitely many nodes (times of the points involved) x
(strands involved), and only part of the Lipschitz constraints; so the LP value is an UPPER bound for the true supremum.
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

TH = 0.01       # theta_0
ELL = 1.0
I0, I1 = -5.0, 5.0


class Strand:
    """2 theta_0 - Lipschitz function, affine or piecewise linear"""
    def __init__(self, rng, y=None, t=None, affine=True):
        self.affine = affine
        if affine:
            b = rng.uniform(-2*TH, 2*TH) if rng.random() < .7 else rng.choice([-2*TH, 2*TH])
            self.ts = np.array([I0, I1])
            y = rng.uniform(-4, 4) if y is None else y
            t = 0.0 if t is None else t
            self.ys = np.array([y + b*(I0-t), y + b*(I1-t)])
        else:
            n = rng.integers(3, 12)
            ts = np.sort(np.concatenate([[I0, I1], rng.uniform(I0, I1, n)]))
            sl = rng.uniform(-2*TH, 2*TH, len(ts)-1)
            ys = np.concatenate([[0], np.cumsum(sl*np.diff(ts))])
            self.ts, self.ys = ts, ys
            y = rng.uniform(-4, 4) if y is None else y
            t = 0.0 if t is None else t
            self.ys = ys + (y - np.interp(t, ts, ys))

    def __call__(self, t):
        return float(np.interp(t, self.ts, self.ys))


def nrm(dx):
    return abs(dx[1]) + TH*abs(dx[0])


class Conf:
    def __init__(self, rng):
        self.rng = rng
        self.strands = []
        self.pts = []      # (w,t,D)
        self.N = {1: set(), 2: set()}

    def xh(self, z):
        w, t, D = self.pts[z]
        return np.array([t, self.strands[w](t)])

    def H(self, k):
        return [z for z in range(len(self.pts)) if z not in self.N[k]]

    def d(self, k, x):
        H = self.H(k)
        if not H:
            return math.inf
        return min(max(nrm(x-self.xh(z)), self.pts[z][2]) for z in H)


def partition(conf, k, xs, rng, nsamp=1500):
    """maximal family (relative to a random sample which contains the xs) of disjoint balls B(x_a,d(x_a)/20);
       returns list of dicts a -> phi_a(x) for x in xs and the z_a"""
    H = conf.H(k)
    XH = np.array([conf.xh(z) for z in H])
    DH = np.array([conf.pts[z][2] for z in H])

    def dv(P):
        P = np.atleast_2d(P)
        n = np.abs(P[:, None, 1]-XH[None, :, 1]) + TH*np.abs(P[:, None, 0]-XH[None, :, 0])
        return np.min(np.maximum(n, DH[None, :]), axis=1)
    cand = []
    for x in xs:
        dx = dv(x)[0]
        # uniform in the norm ball of radius .4 d(x), cut to the strip
        r = 0.4*dx
        u = rng.uniform(-1, 1, (nsamp, 2))
        keep = np.abs(u).sum(1) <= 1
        P = np.stack([x[0]+u[:, 0]*r/TH, x[1]+u[:, 1]*r], 1)[keep]
        P = P[(P[:, 0] >= I0) & (P[:, 0] <= I1)]
        cand.append(P)
        cand.append(np.array([x]))
    cand = np.concatenate(cand)
    order = rng.permutation(len(cand))
    cand = cand[order]
    dc = dv(cand)
    fam = []
    famx = np.zeros((0, 2)); famd = np.zeros(0)
    for x, dd in zip(cand, dc):
        if dd <= 0:
            continue
        if len(famd):
            nn = np.abs(famx[:, 1]-x[1]) + TH*np.abs(famx[:, 0]-x[0])
            if np.any(nn <= (famd+dd)/20):
                continue
        famx = np.vstack([famx, x]); famd = np.append(famd, dd)
    # z_a : first element of an enumeration of H with max(..) < 1.5 d(x_a)
    enum = rng.permutation(len(H))
    za = []
    for x, dd in zip(famx, famd):
        for h in enum:
            if max(nrm(x-XH[h]), DH[h]) < 1.5*dd:
                za.append(H[h]); break
        else:
            raise RuntimeError
    phis = []
    for x in xs:
        nn = np.abs(famx[:, 1]-x[1]) + TH*np.abs(famx[:, 0]-x[0])
        psi = np.minimum(1, np.maximum(0, 2-8*nn/famd))
        assert psi.sum() >= 1-1e-12, psi.sum()
        phis.append(psi/psi.sum())
    return phis, za


def refs(conf, k, plist, rng):
    """for the points in plist (all in N_k): dict  p -> {z: weight}; None if p in A_* """
    out = {}
    H = conf.H(k)
    if not H:
        return {p: {} for p in plist}
    pos = [p for p in plist if conf.d(k, conf.xh(p)) > 0]
    if pos:
        phis, za = partition(conf, k, [conf.xh(p) for p in pos], rng)
        for p, ph in zip(pos, phis):
            dct = {}
            for a, v in enumerate(ph):
                if v > 0:
                    dct[za[a]] = dct.get(za[a], 0)+v
            out[p] = dct
            r = max(conf.d(k, conf.xh(p)), conf.pts[p][2])
            for z in dct:   # (S.7)
                assert max(nrm(conf.xh(p)-conf.xh(z)), conf.pts[z][2]) <= 3*r + 1e-12
    enum = rng.permutation(len(H))
    for p in plist:
        if p in out:
            continue
        D = conf.pts[p][2]
        if D == 0:
            out[p] = None       # p in A_*
            continue
        for h in enum:
            if max(nrm(conf.xh(p)-conf.xh(H[h])), conf.pts[H[h]][2]) < D:
                out[p] = {H[h]: 1.0}; break
    return out


def lp_ratio(conf, p, q, Abar, etaS, kappa, rng, verbose=False):
    """max over all functions of |F(p)-F(q)|/R; returns None if one of the points is not in A\\A_* or has two labels"""
    Kp = [k for k in (1, 2) if p in conf.N[k]]
    Kq = [k for k in (1, 2) if q in conf.N[k]]
    if len(Kp) > 1 or len(Kq) > 1:
        return None
    R = max(np.linalg.norm(conf.xh(p)-conf.xh(q)), conf.pts[p][2], conf.pts[q][2])
    if R == 0:
        return None
    ref = {}
    for k in (1, 2):
        pl = [z for z, K in ((p, Kp), (q, Kq)) if K == [k]]
        if pl:
            rr = refs(conf, k, pl, rng)
            for z in pl:
                if rr[z] is None:
                    return None
                ref[z] = rr[z]
    zs = sorted(set([p, q]) | set(z for r in ref.values() for z in r))
    times = sorted(set(conf.pts[z][1] for z in zs))
    ws = sorted(set(conf.pts[z][0] for z in zs))
    nT, nW = len(times), len(ws)
    Tidx = {t: a for a, t in enumerate(times)}; Widx = {w: a for a, w in enumerate(ws)}
    Y = np.array([[conf.strands[w](t) for w in ws] for t in times])
    fn = ['f1', 'f2', 'f3', 'W', 'W1', 'W2']
    nn = nT*nW
    def var(g, a, b):
        return fn.index(g)*nn + a*nW + b
    nv = len(fn)*nn
    rows, cols, vals, rhs = [], [], [], []
    nr = 0
    def add(lin, b):
        """sum lin <= b and >= -b"""
        nonlocal nr
        for s in (1, -1):
            for v, c in lin.items():
                rows.append(nr); cols.append(v); vals.append(s*c)
            rhs.append(b); nr += 1
    def add1(lin, b):
        nonlocal nr
        for v, c in lin.items():
            rows.append(nr); cols.append(v); vals.append(c)
        rhs.append(b); nr += 1
    def comb(*terms):
        d = {}
        for c, v in terms:
            d[v] = d.get(v, 0)+c
        return d
    for a in range(nT):
        o = np.argsort(Y[a])
        for u, v in zip(o[:-1], o[1:]):
            dy = Y[a, v]-Y[a, u]
            for g in ('f1', 'f2', 'f3'):
                add(comb((1, var(g, a, v)), (-1, var(g, a, u))), dy)
            for W, fs in (('W', ('f1', 'f2', 'f3')), ('W1', ('f2', 'f3')), ('W2', ('f1', 'f3'))):
                t = [(1, var(W, a, v)), (-1, var(W, a, u))]
                for g in fs:
                    t += [(1, var(g, a, v)), (-1, var(g, a, u))]
                add(comb(*t), Abar*dy)
    # f Lipschitz along strands (consecutive times)
    for a in range(nT-1):
        for b in range(nW):
            L = math.hypot(times[a+1]-times[a], Y[a+1, b]-Y[a, b])
            for g in ('f1', 'f2', 'f3'):
                add(comb((1, var(g, a+1, b)), (-1, var(g, a, b))), L)
    # f Lipschitz between p and q directly
    def node(z):
        w, t, D = conf.pts[z]
        return Tidx[t], Widx[w]
    ap, bp = node(p); aq, bq = node(q)
    if (ap, bp) != (aq, bq):
        for g in ('f1', 'f2', 'f3'):
            add(comb((1, var(g, ap, bp)), (-1, var(g, aq, bq))), np.linalg.norm(conf.xh(p)-conf.xh(q)))
    def Sev(W, z):
        a0, b0 = node(z); D = conf.pts[z][2]; t0 = conf.pts[z][1]
        for a in range(nT):
            if a != a0:
                add(comb((1, var(W, a, b0)), (-1, var(W, a0, b0))), etaS*max(abs(times[a]-t0), D))
    extra = [0]
    def Fev(z, k0):
        nonlocal nv
        a0, b0 = node(z); D = conf.pts[z][2]; t0 = conf.pts[z][1]
        oth = [g for g in ('f1', 'f2', 'f3') if g != 'f%d' % k0]
        for a in range(nT):
            if a == a0:
                continue
            aux = [nv, nv+1]; nv += 2
            for x, g in zip(aux, oth):
                for s in (1, -1):
                    add1(comb((s, var(g, a, b0)), (-s, var(g, a0, b0)), (-1, x)), 0.0)
            add1({aux[0]: 1.0, aux[1]: 1.0}, kappa*max(abs(times[a]-t0), D))
    base = (list(rows), list(cols), list(vals), list(rhs), nr, nv)
    best = 0
    obj = {}
    def addo(c, v):
        obj[v] = obj.get(v, 0)+c
    for z, K, s in ((p, Kp, 1), (q, Kq, -1)):
        a0, b0 = node(z)
        for g in ('f1', 'f2', 'f3'):
            addo(s, var(g, a0, b0))
        if not K:
            addo(s, var('W', a0, b0))
        else:
            Wk = 'W%d' % K[0]
            addo(s, var(Wk, a0, b0))
            for zz, c in ref[z].items():
                az, bz = node(zz)
                addo(s*c, var('W', az, bz)); addo(-s*c, var(Wk, az, bz))
    # S-events (they do not depend on k0)
    for z, K in ((p, Kp), (q, Kq)):
        if not K:
            Sev('W', z)
        else:
            Wk = 'W%d' % K[0]
            Sev(Wk, z)
            for zz in ref[z]:
                Sev('W', zz); Sev(Wk, zz)
    base = (list(rows), list(cols), list(vals), list(rhs), nr, nv)
    for k0p, k0q in itertools.product((1, 2, 3), repeat=2):
        rows, cols, vals, rhs = [list(x) for x in base[:4]]; nr, nv = base[4:]
        Fev(p, k0p); Fev(q, k0q)
        A = coo_matrix((vals, (rows, cols)), shape=(nr, nv)).tocsr()
        c = np.zeros(nv)
        for v, cc in obj.items():
            c[v] = -cc
        bounds = [(None, None)]*nv
        bounds[0] = (0, 0)
        # normalise the additive constants: every W at the node of p is free -> bounded box to exclude unboundedness artefacts
        res = linprog(c, A_ub=A, b_ub=np.array(rhs), bounds=[(-1e4, 1e4)]*nv, method='highs')
        if res.status != 0:
            print('LP status', res.status, res.message); continue
        best = max(best, -res.fun)
    return best/R, len(zs), Kp, Kq


def random_conf(rng, kind):
    conf = Conf(rng)
    # two base points p, q at distance ~R
    R = 10**rng.uniform(-3, -0.3)
    t0 = rng.uniform(-4.5, 4.5); y0 = rng.uniform(-3, 3)
    dirn = rng.uniform(0, 2*np.pi)
    if rng.random() < .4:
        dirn = 0.0          # along the strands
    if rng.random() < .15:
        dirn = np.pi/2
    s = R*rng.uniform(.3, 1)
    tq = min(max(t0+s*math.cos(dirn), I0), I1); yq = y0+s*math.sin(dirn)
    affine = rng.random() < .6
    conf.strands.append(Strand(rng, y0, t0, affine))
    conf.pts.append((0, t0, 0.0 if (affine and rng.random() < .6) else R*rng.uniform(0.01, 1)))
    if rng.random() < .3:
        conf.pts.append((0, tq, 0.0 if (affine and rng.random() < .6) else R*rng.uniform(0.01, 1)))
    else:
        aff2 = rng.random() < .6
        conf.strands.append(Strand(rng, yq, tq, aff2))
        conf.pts.append((1, tq, 0.0 if (aff2 and rng.random() < .6) else R*rng.uniform(0.01, 1)))
    # other points at many scales
    n = rng.integers(3, 40)
    dmin = R*10**rng.uniform(-1, 2)     # smallest distance of the "non exceptional" points
    for _ in range(n):
        dd = dmin*10**rng.uniform(0, 1.0)
        ang = rng.uniform(0, 2*np.pi)
        a = rng.choice([0, 1])
        bx = conf.xh(a)
        # a point with ||.||-distance about dd
        lam = rng.uniform(0, 1)
        y = bx[1] + rng.choice([-1, 1])*lam*dd
        t = bx[0] + rng.choice([-1, 1])*(1-lam)*dd/TH
        t = min(max(t, I0), I1)
        aff = rng.random() < .6
        conf.strands.append(Strand(rng, y, t, aff))
        D = 0.0 if (aff and rng.random() < .6) else min(1.0, dd*10**rng.uniform(-2, 0.3))
        conf.pts.append((len(conf.strands)-1, t, D))
    # exceptional sets
    npt = len(conf.pts)
    if kind == 'same':          # both exceptional for the same label
        conf.N[1] |= {0, 1}
        for z in range(2, npt):
            if rng.random() < .2: conf.N[1].add(z)
            if rng.random() < .2: conf.N[2].add(z)
    elif kind == 'one':
        conf.N[1] |= {0}
        for z in range(2, npt):
            if rng.random() < .5: conf.N[1].add(z)
    elif kind == 'two':
        conf.N[1] |= {0}; conf.N[2] |= {1}
        for z in range(2, npt):
            u = rng.random()
            if u < .4: conf.N[1].add(z)
            if .3 < u < .7: conf.N[2].add(z)
    elif kind == 'empty':
        conf.N[1] |= set(range(npt))
    elif kind == 'none':
        pass
    return conf


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    Abar = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    rng = np.random.default_rng(seed)
    worst = {}
    for kind in ('none', 'one', 'two', 'same', 'empty'):
        vals = []
        for it in range(n):
            conf = random_conf(rng, kind)
            r = lp_ratio(conf, 0, 1, Abar, TH, 0.5, rng)
            if r is None:
                continue
            vals.append(r[0]/(Abar+1))
        vals = np.array(vals)
        print(f'seed {seed} Abar {Abar} kind {kind:6s} n={len(vals):4d}  max ratio/(Abar+1) = {vals.max():8.3f}  mean {vals.mean():7.3f}', flush=True)
