"""Simulation of the whole construction (Sections 2, 4.2, 5, 7 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md) for small parameters.
Interface check for part A: the statements (4.7), (7.1), (7.6)-(7.12), (7.15), (7.16), (7.18), Lemma 7.3, the four terms in the
proof of Lemma 7.2, and the decomposition y_l(F_s) = I_s + II_s.
Time unit h; lengths r(beta) in units of h.   s = (i_1, r);  k = 2 is the group of the label l."""
import sys, random, itertools
from collections import defaultdict
from fractions import Fraction as Fr
import numpy as np
from model import Tree, Windows, random_function, Of, Df, dist

EPS = 1e-9
seed = int(sys.argv[1]); runs = int(sys.argv[2]); RICH = len(sys.argv) > 3
rng = random.Random(seed); nrng = np.random.default_rng(seed)
st = defaultdict(int); mx = defaultdict(float)


def zigzag(T, R, Np, rng):
    """sum of zigzags with small period, common to the strands of a node, with random envelopes; ||f||<=1"""
    from model import norm
    H = R ** Np
    f = {c: [Fr(0)] * (H + 1) for c in T.strands}
    for _ in range(rng.choice([1, 1, 2, 3])):
        L = R ** rng.randrange(0, Np - 0)
        ph = rng.randrange(0, 2 * L)
        z = [Fr(min((t + ph) % (2 * L), 2 * L - (t + ph) % (2 * L))) for t in range(H + 1)]
        nodes = [b for b in T.nodes if rng.random() < rng.choice([.3, .7])] if rng.random() < .6 else [T.root]
        for b in nodes:
            s0 = rng.randint(0, H) if rng.random() < .5 else 0
            e0 = min(H, s0 + rng.randint(1, H)) if rng.random() < .5 else H
            am = rng.choice([Fr(1), Fr(1), Fr(1, 2), Fr(1, 4)])
            for c in b:
                lo_, hi_ = z[s0], z[e0]
                for t in range(H + 1):
                    f[c][t] += am * (z[t] if s0 <= t <= e0 else (lo_ if t < s0 else hi_))
    c0 = T.strands[0]; v0 = f[c0][0]
    for c in f:
        f[c] = [x - v0 for x in f[c]]
    nr = norm(T, R, Np, f)
    if nr > 1:
        for c in f:
            f[c] = [x / nr for x in f[c]]
    return f


class Label:
    """status of a label with the function f, for the group parameters lam, kap, mu (unshifted grids)"""

    def __init__(self, T, R, Np, f, lam, kap, mu, nstar, WW):
        self.lam, self.f = lam, f
        w = self.w = WW[lam][0]; par = self.par = WW[lam][1]
        self.busy, self.start, self.active = {}, {}, set()
        for x in WW[lam][2]:
            b = Of(w, f, x) >= kap
            if x not in par:
                assert not b, 'root busy'
            self.busy[x] = b
            if b:
                y = par[x]
                self.start[x] = self.start[y] if self.busy[y] else x
        self.U = defaultdict(list)
        for x in WW[lam][2]:
            n, a, b = x
            if len(b) > 1 and n == T.rk[b] - lam:
                s, e = w.interval(x)
                if self.busy[x] or any(Df(T, R, Np, f, t, b, w.H) > mu for t in range(s, e + 1)):
                    self.active.add(x)
        for x in sorted(self.active, key=lambda x: x[1]):
            L = w.length(x[0]); s, e = (x[1] - 2) * L, (x[1] + 3) * L
            c = self.U[x[2]]
            if c and s <= c[-1][1]:
                c[-1][1] = max(e, c[-1][1])
            else:
                c.append([s, e])


def aweights(n, p, L):
    """Lemma 5.2: a_{L,n}; also b_n and pi(n)"""
    order = np.argsort(-n, kind='stable')

    def a_u(u):
        a = np.zeros(len(n)); need = 1 - u; i = 0
        while i < len(order):
            j = i; v = n[order[i]]; mass = 0.0
            while j < len(order) and n[order[j]] == v:
                mass += p[order[j]]; j += 1
            if mass < need - 1e-14:
                a[order[i:j]] = 1; need -= mass; i = j
            else:
                a[order[i:j]] = min(1.0, need / mass)
                return a, v
        return a, n[order[-1]]
    a1, q1 = a_u(1 / 3); a2, q2 = a_u(2 / 3)
    b = 3 * (a1 - a2)
    pin = (p * b * n).sum()
    assert b.min() > -EPS and abs((p * b).sum() - 1) < EPS
    pl = (p * b * L).sum()
    assert pl <= .25 + EPS
    if pl <= 1e-15:
        a = b * (~L)
    else:
        z = (p * b * L * n).sum() / pl
        em = (1 - a1) * (~L); ep = a2 * (~L)
        dm = em / (p * em).sum(); dp = ep / (p * ep).sum()
        zm, zp = (p * dm * n).sum(), (p * dp * n).sum()
        assert zm <= z + EPS and z <= zp + EPS
        th = 1.0 if zp - zm < 1e-15 else min(1, max(0, (zp - z) / (zp - zm)))
        a = b * (~L) + pl * (th * dm + (1 - th) * dp)
    assert a.min() >= -EPS and a.max() <= 4 + EPS and abs((p * a).sum() - 1) < EPS and abs((p * a * n).sum() - pin) < 1e-7
    assert not np.any(np.abs(a[L]) > 0)
    return a, b, pin


def run():
    m, R, N, Np = rng.choice([(2, 2, 3, 5), (2, 2, 3, 6), (2, 2, 4, 5), (2, 2, 4, 6), (2, 2, 4, 5), (3, 2, 3, 4)]) if RICH else rng.choice([(2, 2, 2, 4), (2, 2, 2, 5), (2, 2, 3, 4), (2, 2, 3, 5), (3, 2, 2, 4), (3, 2, 1, 4), (2, 2, 1, 4), (2, 3, 2, 3)])
    T = Tree(m, N, rng); H = R ** Np; h = 1.0 / H
    strands = [frozenset([c]) for c in T.strands]; ci = {s: i for i, s in enumerate(strands)}
    idx = {b: np.array([ci[frozenset([c])] for c in b]) for b in T.nodes}
    inner = [b for b in T.nodes if len(b) > 1]
    r_ = {b: R ** (Np - T.rk[b]) for b in T.nodes}
    lams = [1, 1, rng.choice([1, 2, 3])] if RICH and rng.random() < .8 else sorted(rng.choice([1, 1, 2, 2, 3]) for _ in range(3))
    kap = [Fr(1, rng.choice([2, 4, 8, 16])) for _ in range(3)]
    mu = [Fr(1, rng.choice([2, 4, 8, 16])) for _ in range(3)]
    A2 = 1.0 / rng.choice([8, 16, 32]); eps8 = rng.choice([0.2, 0.4, 0.6, 0.8, 0.9])
    if RICH:
        kap[1] = Fr(1, rng.choice([8, 16, 32, 64])); A2 = 1.0 / rng.choice([8, 16, 32, 64])
    nstar = 9 if R == 2 else 6
    assert R ** nstar > 4 * 64 and nstar >= max(lams)
    WW = {}
    for lam in set(lams):
        w = Windows(T, R, Np, lam, nstar); par = {}
        for x in w.W:
            for y in w.children_rule(x):
                par[y] = x
        WW[lam] = (w, par, sorted(w.W, key=lambda x: (x[0], -len(x[2]))))
    zero = {c: [Fr(0)] * (H + 1) for c in T.strands}
    I1 = [zero] + [random_function(T, R, Np, rng) for _ in range(1)]
    n3 = 4 * R + 1; m2 = 24 * n3
    p1 = np.array([1 - 1 / (24 * n3), 1 / (24 * n3)])
    I3 = [zero] * rng.choice([0, 1, 1]) + [random_function(T, R, Np, rng) for _ in range(rng.choice([2, 3, 4]))]
    p3 = nrng.random(len(I3)) + .1; p3 /= p3.sum()
    f = zigzag(T, R, Np, rng) if RICH and rng.random() < .85 else random_function(T, R, Np, rng)
    lab1 = [Label(T, R, Np, g, lams[0], kap[0], mu[0], nstar, WW) for g in I1]
    lab3 = [Label(T, R, Np, g, lams[2], kap[2], mu[2], nstar, WW) for g in I3]
    l = Label(T, R, Np, f, lams[1], kap[1], mu[1], nstar, WW)
    lam, kp, muk = lams[1], float(kap[1]), float(mu[1]); Lam = R ** lam; eps1 = kp * Lam
    # the set E of start windows and units of l; which labels are bad for e
    E = [('w', W) for W in set(l.start.values())] + [('u', b, i) for b in inner for i in range(len(l.U[b]))]

    def bad(e, o, earlier):
        if e[0] == 'w':
            s, a, b = e[1]
            rn = [s - 1] if earlier else range(s - (o.lam - lam), s + 1)
            for (n, aa, bb), v in o.busy.items():
                if v and n in rn and (bb & b) and abs(aa - a // R ** (s - n)) <= 5:
                    return True
            return False
        t = l.U[e[1]][e[2]][0]
        return any(s <= t <= ee for s, ee in o.U[e[1]])
    badlt = {e: np.array([bad(e, o, True) for o in lab1]) for e in E}
    badgt = {e: np.array([bad(e, o, False) for o in lab3]) for e in E}
    JJ = np.array([rng.choices(range(len(I3)), p3)[0] for _ in range(m2)])
    S = [(a, r) for a in range(2) for r in range(m2)]
    S1 = np.array([s[0] for s in S]); Sr = np.array([s[1] for s in S]); S3 = JJ[Sr]
    p = p1[S1] / m2
    calL, calX, badS = {}, {}, {}
    for e in E:
        rr = [r for r in range(m2) if badgt[e][JJ[r]]]
        r1 = rr[0] if rr else -1
        calL[e] = badlt[e][S1] | (Sr == r1)
        badS[e] = badlt[e][S1] | badgt[e][S3]
        calX[e] = badS[e] & ~calL[e]
        assert (p * calL[e]).sum() <= 1 / (12 * n3) + EPS                          # (4.7)
    # Sigma, N, C for J(s): via badness of the start window / unit  (definition 2.2-2.4)
    # T_J, functional y
    nC = len(strands)
    v = nrng.normal(size=(H, nC)) * (nrng.random((H, nC)) < .5)
    G = np.zeros((H + 1, nC))                                                       # G = h g
    for t in range(H + 1):
        for _ in range(3):
            c, d = rng.sample(range(nC), 2); x = rng.gauss(0, 1) * (rng.random() < .5)
            G[t, c] += x; G[t, d] -= x
    zeta = nrng.normal(size=(2, len(I3)))
    TJ = np.zeros((2, len(I3), H, nC)); pc, pd = (rng.choice([0, 0, .02]), rng.choice([0, 0, .01])) if RICH else (.15, .08)
    for b in inner:
        b1, b2 = T.children[b]
        if rng.random() < .7:
            continue
        amp = np.zeros(H); z = np.zeros((2, len(I3), H)); cur = rng.gauss(0, 1); dirn = zeta.copy()
        for j in range(H):
            if rng.random() < pc:
                cur = rng.choice([0, cur, -cur, rng.gauss(0, 1), rng.gauss(0, 3)])
            if rng.random() < pd:
                dirn = rng.choice([zeta, zeta + .3 * nrng.normal(size=zeta.shape), nrng.normal(size=zeta.shape)])
            z[:, :, j] = cur * dirn
        for c in b1:
            TJ[:, :, :, ci[frozenset([c])]] += z / len(b1)
        for c in b2:
            TJ[:, :, :, ci[frozenset([c])]] -= z / len(b2)
    Ts = TJ[S1, S3]                                                                # (S, H, C)
    assert np.abs(Ts.sum(axis=2)).max() < 1e-9
    phis = v[None] - Ts
    cum = np.concatenate([np.zeros((len(S), 1, nC)), np.cumsum(Ts, axis=1)], axis=1)
    Tb = {b: Ts[:, :, idx[b]].sum(axis=2) for b in T.nodes}
    dT = {b: np.concatenate([Tb[b], np.zeros((len(S), 1))], axis=1) - np.concatenate([np.zeros((len(S), 1)), Tb[b]], axis=1) for b in T.nodes}
    Gb = {b: G[:, idx[b]].sum(axis=1) for b in T.nodes}
    Ds = {be: Gb[be][None] - dT[be] for b in inner for be in T.children[b]}         # h D_s, see (4.3)
    epsstar = 1 / (nstar + 2)
    tau = rng.choice([0, rng.randrange(0, R ** nstar * H)])
    clip = lambda t: max(0, min(H, t))

    def Nrho(I, b):
        s, e = clip(I[0]), clip(I[1])
        NN = (cum[:, e][:, idx[b]] - cum[:, s][:, idx[b]]).sum(axis=1)
        if b == T.root:
            NN = np.zeros(len(S))
        return NN, (p * np.abs(NN)).sum() + epsstar * len(b) / nC * (e - s)
    # weights and potentials
    fa = np.array([[float(x) for x in f[c]] for c in T.strands]).T                  # (H+1, C)
    rho_t = {b: (p[:, None] * np.abs(Tb[b])).sum(axis=0) + epsstar * len(b) / nC for b in T.nodes}
    rho_t[T.root] = np.full(H, epsstar)
    rho_t = {b: np.append(x, x[-1]) for b, x in rho_t.items()}
    P, wgt = {}, {}

    def pot(b):
        if len(b) == 1:
            P[b] = fa[:, ci[b]]; return
        b1, b2 = T.children[b]; pot(b1); pot(b2)
        w1 = rho_t[b1] / (rho_t[b1] + rho_t[b2]); wgt[b] = (w1, 1 - w1)
        P[b] = w1 * P[b1] + (1 - w1) * P[b2]
    pot(T.root)
    u = {b: P[T.children[b][0]] - P[T.children[b][1]] for b in inner}
    sig = {b: (wgt[b][1], -wgt[b][0]) for b in inner}
    X_ = lambda I, b: (P[b][clip(I[1])] - P[b][clip(I[0])]) / (I[1] - I[0])

    # long and short test windows
    def forest(la):
        w = Windows(T, R, Np, la, nstar, shift=tau); par, ch = {}, {}
        for x in w.W:
            ch[x] = w.children_rule(x)
            for y in ch[x]:
                assert y not in par
                par[y] = x
        order = sorted(w.W, key=lambda x: (x[0], -len(x[2])))
        return w, par, ch, order
    LW, lp, lch, lo = forest(lam); SW, sp, sch, so = forest(1)
    rho, nn = {}, {}
    for W in lo:
        NN, rh = Nrho(LW.interval(W), W[2]); rho[W] = rh; nn[W] = NN / rh
        assert (p * np.abs(nn[W])).sum() <= 1 + EPS                                 # (6.1)
    dist_ = lambda A, B: (p * np.abs(nn[A] - nn[B])).sum()
    # quiet / busy test windows, k-windows that meet a test window
    kw = l.w

    def kmeet(I, n, b):
        L = kw.length(n)
        return [(n, a, b) for a in range(I[0] // L, (I[1] - 1) // L + 1) if (n, a, b) in kw.W]
    quiet, mild, x, ref, Pq = {}, {}, {}, {}, {}
    for W in lo:
        I = LW.interval(W); n, a, b = W
        km = kmeet(I, n, b); assert 1 <= len(km) <= 2
        quiet[W] = any(not l.busy[V] for V in km)
        x[W] = X_(I, b)
        osc = max(max(f[c][clip(I[0]):clip(I[1]) + 1]) - min(f[c][clip(I[0]):clip(I[1]) + 1]) for c in b)
        if quiet[W]:
            assert osc <= kap[1] * (I[1] - I[0])                                    # (6.17)
        mild[W] = len(b) > 1 and n == T.rk[b] - lam and osc <= R * R * kap[1] * (I[1] - I[0])
        if W not in lp:
            assert quiet[W]; ref[W] = W; Pq[W] = W
        else:
            ref[W] = ref[lp[W]] if dist_(W, ref[lp[W]]) <= eps8 else W
            Pq[W] = W if quiet[W] else Pq[lp[W]]
    up = {}
    for W in lo:
        up[W] = [W] + (up[lp[W]] if W in lp else [])
    for W in lo:                                                                    # (7.1)
        assert dist_(W, ref[W]) <= eps8 + EPS
        for V in up[W]:
            if LW.leq(V, ref[W]):
                assert ref[V] == ref[W]
    # large short windows, loud, L-pairs
    large, sx = {}, {}
    for Y in so:
        sx[Y] = X_(SW.interval(Y), Y[2])
        large[Y] = abs(sx[Y]) > A2 and (abs(sx[Y]) >= 2 * A2 or (Y in sp and large[sp[Y]]))
        if Y not in sp:
            assert not large[Y]
    at = {b: sorted((W for W in lo if W[2] == b and W[0] == T.rk[b] - lam), key=lambda W: W[1]) for b in inner}
    haslarge = {}
    for b in inner:
        ys = [Y for Y in so if Y[2] == b and Y[0] == T.rk[b] - 1 and large[Y]]
        for W in at[b]:
            I = LW.interval(W)
            haslarge[W] = any(I[0] <= SW.interval(Y)[0] and SW.interval(Y)[1] <= I[1] for Y in ys)
    loud = {W: (not mild[W]) and haslarge[W] for W in haslarge}
    quietlist = [W for W in lo if quiet[W]]

    def Lpair(W, V):
        if not (loud[W] or loud[V]):
            return False
        for A, B in ((W, V), (V, W)):
            if loud[A] and (mild[B] or not haslarge[B]):
                return True
        if loud[W] and loud[V]:
            return any(LW.leq(W, Q) != LW.leq(V, Q) for Q in quietlist)
        return False
    # E(P), a_s, A_s
    EP, a_, bP = {}, {}, {}
    for Q in quietlist:
        es = set()
        for c in lch[Q]:
            for V in kmeet(LW.interval(c), c[0], c[2]):
                if l.busy[V]:
                    es.add(('w', l.start[V]))
        b = Q[2]
        if len(b) > 1 and Q[0] == T.rk[b] - lam:
            I = LW.interval(Q); us = [('u', b, i) for i, (s, e) in enumerate(l.U[b]) if s < I[1] and e > I[0]]
            assert len(us) <= 1
            es |= set(us)
        assert len(es) <= n3
        EP[Q] = es
        L = np.zeros(len(S), bool)
        for e in es:
            L |= calL[e]
        assert (p * L).sum() <= 1 / 12 + EPS
        a_[Q], bP[Q], _ = aweights(nn[Q], p, L)
    a = {W: a_[Pq[W]] for W in lo}
    LC, A_ = {}, {}
    for b in inner:
        for W in at[b]:
            I = LW.interval(W); us = [('u', b, i) for i, (s, e) in enumerate(l.U[b]) if s < I[1] and e > I[0]]
            assert len(us) <= 1
            LC[W] = calL[us[0]] if us else np.zeros(len(S), bool)
            A_[W] = aweights(nn[ref[W]], p, LC[W])[0]
    # (7.6)
    byref = defaultdict(list)
    for W in lo:
        byref[ref[W]].append(W)
    for Q, ws in byref.items():
        w1s = [W for W in ws if W in A_][:6]; w2s = [W for W in lo if ref[Pq[W]] == Q]
        rng.shuffle(w2s)
        for W in w1s:
            for W1 in w2s[:6]:
                for W2 in ws[:12]:
                    q_ = abs((p * (A_[W] - a[W1]) * nn[W2]).sum()); assert q_ <= 28 * eps8 + EPS
                    mx['(7.6)/28eps'] = max(mx['(7.6)/28eps'], q_ / 28 / eps8)
    # (7.7)
    for W in lo:
        if not quiet[W]:
            st['busy'] += 1
            for V in kmeet(LW.interval(W), W[0], W[2]):
                assert l.busy[V] and ('w', l.start[V]) in EP[Pq[W]]
    # registers
    Y = {}; corr, frozen, dirty, Wt = {}, {}, {}, {}
    K_ = set(ref.values())
    Kp = set()
    for Q in quietlist:
        if Q in lp:
            Qm = Pq[lp[Q]]
            if ref[Q] != ref[Qm]:
                Kp.add(Q)
    KK = K_ | Kp
    for b in inner:
        ws = at[b]; pn = len(ws); mr = muk * r_[b]
        ts = [LW.interval(ws[0])[0]] + [LW.interval(W)[1] for W in ws]
        ub = u[b]
        tr = lambda t: np.sign(ub[clip(t)]) * min(abs(ub[clip(t)]), mr)
        ex = lambda t: ub[clip(t)] - tr(t)
        Z = lambda e, t, W: sig[b][e][clip(t)] * (tr(t) + A_[W] * ex(t))
        for W in ws:
            I = LW.interval(W)
            dirty[W] = any(Q in KK and (LW.interval(Q)[0] == I[0] or LW.interval(Q)[1] == I[1]) for Q in up[W])
            frozen[W] = None
            if not quiet[W] and ref[W] != ref[Pq[W]]:
                frozen[W] = 'K'
            elif loud[W] and ref[W] == ref[Pq[W]]:
                frozen[W] = 'L'
            if loud[W]:
                assert not quiet[W]
            corr[W] = frozen[W] is None
        # (7.8)
        for i, t in enumerate(ts):
            if abs(ex(t)) > 1e-12:
                nb = [ws[j] for j in (i - 1, i) if 0 <= j < pn]
                us = [k for k, (s, e) in enumerate(l.U[b]) if s < t < e or (not 0 < t < H and s < clip(t) < e)]
                assert len(us) == 1
                for W in nb:
                    assert np.array_equal(LC[W], calL[('u', b, us[0])])
                if len(nb) == 2 and ref[nb[0]] == ref[nb[1]]:
                    assert np.array_equal(A_[nb[0]], A_[nb[1]])
        tilde = {W: W for W in ws}; rule = {}
        for i in range(pn - 1):
            W, V = ws[i], ws[i + 1]
            if ref[W] != ref[V]:
                if not LW.leq(W, ref[V]):
                    corr[V] = True; rule[V] = 'R1'; st['R1'] += 1; assert dirty[V]
                else:
                    corr[W] = True; tilde[W] = V; st['R2'] += 1; assert dirty[W]
                    assert not LW.leq(V, ref[W])                                    # (7.9a)
            elif Pq[W] != Pq[V] and frozen[W] and frozen[V]:
                if frozen[V] == 'L':
                    corr[V] = True; st['R3L'] += 1; st['R3L_W' + frozen[W]] += 1
                else:
                    corr[W] = True; tilde[W] = V; st['R3K'] += 1
            if ref[W] == ref[V]:                                                    # (7.9b)
                if frozen[W] == 'K' and frozen[V] != 'K':
                    assert dirty[V]; st['79b'] += 1
                if frozen[V] == 'K' and frozen[W] != 'K':
                    assert dirty[W]; st['79b'] += 1
                if frozen[W] == 'K' == frozen[V]:
                    assert Pq[W] == Pq[V]
        for e in (0, 1):
            ys = [Z(e, ts[0], ws[0])]
            for i, W in enumerate(ws):
                if corr[W]:
                    ys.append(Z(e, ts[i + 1], tilde[W]))
                else:
                    ys.append(ys[-1] + a[W] * (sig[b][e][clip(ts[i + 1])] * ub[clip(ts[i + 1])] - sig[b][e][clip(ts[i])] * ub[clip(ts[i])]))
            for i, yv in enumerate(ys):                                             # (7.11)
                assert np.abs(yv).max() <= 13 * r_[b] + EPS
                mx['|Y|/r'] = max(mx['|Y|/r'], np.abs(yv).max() / r_[b])
                assert abs((p * yv).sum() - sig[b][e][clip(ts[i])] * ub[clip(ts[i])]) < 1e-7
            for i, W in enumerate(ws):                                              # (7.10)
                if not corr[W]:
                    st['notcorr'] += 1
                    j = i
                    while j > 0 and not corr[ws[j - 1]]:
                        j -= 1
                    grp = ws[j:i + 1]
                    assert all(frozen[g] for g in grp) and len({Pq[g] for g in grp}) == 1 and len({ref[g] for g in grp}) == 1
                    want = Z(e, ts[j], ws[j]) + a[W] * (sig[b][e][clip(ts[i + 1])] * ub[clip(ts[i + 1])] - sig[b][e][clip(ts[j])] * ub[clip(ts[j])])
                    assert np.abs(ys[i + 1] - want).max() < 1e-7
                elif not dirty[W]:                                                  # (7.12)
                    st['clean'] += 1
                    assert ref[Pq[W]] == ref[W] and np.abs(ys[i + 1] - Z(e, ts[i + 1], W)).max() < 1e-7
                    casN = np.abs(ys[i] - Z(e, ts[i], W)).max() < 1e-7 and (not loud[W] or (i > 0 and Lpair(ws[i - 1], W)))
                    casM = False
                    if i > 0 and not corr[ws[i - 1]]:
                        j = i - 1
                        while j > 0 and not corr[ws[j - 1]]:
                            j -= 1
                        casM = Lpair(ws[i - 1], W) and all(ref[g] == ref[W] for g in ws[j:i]) and ref[Pq[ws[i - 1]]] == ref[W]
                    assert casN or casM
                    st['N' if casN else 'M'] += 1
            Y[b, e] = (ts, ys)

    def Yat(b, e, t):
        ts, ys = Y[b, e]
        L = ts[1] - ts[0]; i = min(max(int((t - ts[0]) // L), 0), len(ys) - 2)
        th = (t - ts[i]) / L
        return (1 - th) * ys[i] + th * ys[i + 1]

    def lin(ph, I, t):
        th = (t - I[0]) / (I[1] - I[0])
        return (1 - th) * ph[clip(I[0])] + th * ph[clip(I[1])]
    child = {b: (T.children[b][0], T.children[b][1]) for b in inner}
    # F_s
    F = np.zeros((len(S), H + 1, nC)); slope = np.zeros((len(S), H, nC))
    paths = {}
    finals = [W for W in lo if not lch[W]]
    assert len(finals) == H * nC
    Sse = {}
    for b in inner:
        for i, W in enumerate(at[b]):
            I = LW.interval(W)
            for e in (0, 1):
                ys = Y[b, e][1]
                su = lambda t: sig[b][e][clip(t)] * u[b][clip(t)]
                Sse[W, e] = (ys[i + 1] - ys[i] - a[W] * (su(I[1]) - su(I[0]))) / (I[1] - I[0])
                assert np.abs(Sse[W, e]).max() <= 40 / Lam
                assert abs((p * Sse[W, e]).sum()) < 1e-7
                if not corr[W]:
                    assert np.abs(Sse[W, e]).max() < 1e-7
    Fval = {}
    for w in finals:
        path = up[w][::-1]; paths[w] = path
        j = LW.interval(w)[0]; c = w[2]; assert 0 <= j < H
        for t in (j, j + 1):
            val = np.full(len(S), lin(P[T.root], LW.interval(path[0]), t))
            for i in range(len(path) - 1):
                W, W1 = path[i], path[i + 1]; b = W[2]
                nxt = lin(P[W1[2]], LW.interval(W1), t)
                if len(b) > 1 and W[0] == T.rk[b] - lam:
                    e = 0 if c <= child[b][0] else 1
                    val = val + Yat(b, e, t) + a[W] * (nxt - lin(P[child[b][e]], LW.interval(W), t))
                else:
                    val = val + a[W] * (nxt - lin(P[b], LW.interval(W), t))
            key = (t, ci[c])
            if key in Fval:
                assert np.abs(Fval[key] - val).max() < 1e-7                         # continuity of F_s(.,c)
            Fval[key] = val; F[:, t, ci[c]] = val
            assert abs((p * val).sum() - fa[t, ci[c]]) < 1e-7                       # (7.15)
        sl = F[:, j + 1, ci[c]] - F[:, j, ci[c]]; slope[:, j, ci[c]] = sl
        KK_ = len(path) - 1                                                         # (7.16)
        a0 = [a[W] for W in path]
        rhs = a0[KK_ - 1] * (fa[j + 1, ci[c]] - fa[j, ci[c]]) + (1 - a0[0]) * x[path[0]]
        for i in range(1, KK_):
            rhs = rhs - (a0[i] - a0[i - 1]) * x[path[i]]
        for i in range(KK_):
            W = path[i]; b = W[2]
            if len(b) > 1 and W[0] == T.rk[b] - lam:
                rhs = rhs + Sse[W, 0 if c <= child[b][0] else 1]
        assert np.abs(rhs - sl).max() < 1e-6
    # classification of the final windows (first term in the proof of Lemma 7.2), Sigma
    Ex1 = 0.0; valI = 0.0; first = 0.0; eta = 0.05
    for w in finals:
        n, aa, c = w; j = LW.interval(w)[0]
        V = (Np, j, c); assert V in kw.W
        ph = np.abs(phis[:, j, ci[c]]); aK = a[paths[w][-2]]; f1 = fa[j + 1, ci[c]] - fa[j, ci[c]]
        first += (p * aK * f1 * phis[:, j, ci[c]]).sum()
        if l.busy[V]:
            e = ('w', l.start[V]); assert e in EP[Pq[w]] and Pq[w] == Pq[paths[w][-2]]
            assert np.abs(aK[calL[e]]).max(initial=0) == 0
            inS = ~badS[e]
            assert np.all(calL[e] | inS | calX[e])
            Ex1 += (p * calX[e] * ph).sum(); valI += (p * np.where(inS, 1, eta) * ph).sum()
            st['busyfinal'] += 1
        else:
            assert abs(f1) <= kp + EPS
            valI += (p * eta * ph).sum()
    assert abs(first) <= 4 * kp * (p[:, None, None] * np.abs(phis)).sum() + 4 * valI + 4 * Ex1 + 1e-7
    # third term
    S3a = sum((p * (a0 := (a[W] - a[lp[W]])) * x[W] * sum(phis[:, LW.interval(w)[0], ci[w[2]]] for w in finals if LW.leq(w, W))).sum()
              for W in lo if quiet[W] and W in lp and lch[W]) if len(lo) < 260 else None
    S3b = 0.0
    for W in quietlist:
        if W in lp and lch[W]:
            S3b += x[W] * (p * (a[W] - a[Pq[lp[W]]]) * nn[W] * rho[W]).sum()
            if W[2] != T.root or W[0] != -nstar:
                assert abs(x[W]) <= kp + 1 / Lam + EPS
    if S3a is not None:
        assert abs(S3a + S3b) < 1e-6 * (1 + abs(S3b)); st['third'] += 1             # (7.17): phi replaced by -N
    Pcirc = [Q for Q in quietlist if lch[Q]]
    succ = defaultdict(list)
    for Q in Pcirc:
        if Q in lp:
            succ[Pq[lp[Q]]].append(Q)
    s1 = s2 = lamsum = 0.0
    NN_ = {Q: nn[Q] * rho[Q] for Q in Pcirc}
    for Q in Pcirc:
        la = NN_[Q] - sum((NN_[q] for q in succ[Q]), np.zeros(len(S)))
        lamsum += (p * np.abs(la)).sum()
        for q in succ[Q]:
            pi_ = (p * bP[q] * NN_[q]).sum()
            s1 += abs(pi_ - (p * bP[Q] * NN_[q]).sum())
            s2 += x[q] * (pi_ - (p * bP[Q] * NN_[q]).sum()) - x[q] * (p * (a[Q] - bP[Q]) * NN_[q]).sum()
    assert abs(s2 - S3b) < 1e-6 * (1 + abs(S3b))                                    # the regrouping of Sigma_3
    assert s1 <= 12 * lamsum + 1e-7                                                 # Lemma 5.1
    if lamsum > 0:
        mx['L5.1/12'] = max(mx['L5.1/12'], s1 / lamsum / 12)
    # node values (Lemma 7.3)
    cb = {b: min(b) for b in T.nodes}
    Fn = {}
    for t in range(H + 1):
        j = max(t - 1, 0)
        for b in inner:
            W = next(W for W in at[b] if LW.interval(W)[0] <= j < LW.interval(W)[1])
            w = next(w for w in ((Np, (j - tau) if True else 0, frozenset([cb[b]])),))
            path = paths[w]
            val = np.full(len(S), lin(P[T.root], LW.interval(path[0]), t))
            for i in range(len(path) - 1):
                V, V1 = path[i], path[i + 1]
                if V == W:
                    break
                bb = V[2]; nxt = lin(P[V1[2]], LW.interval(V1), t)
                if len(bb) > 1 and V[0] == T.rk[bb] - lam:
                    e = 0 if b <= child[bb][0] else 1
                    val = val + Yat(bb, e, t) + a[V] * (nxt - lin(P[child[bb][e]], LW.interval(V), t))
                else:
                    val = val + a[V] * (nxt - lin(P[bb], LW.interval(V), t))
            cc = ci[frozenset([cb[b]])]
            Fn[t, b] = val + a[W] * (fa[t, cc] - lin(fa[:, cc], LW.interval(W), t))
        for s_ in strands:
            Fn[t, s_] = F[:, t, ci[s_]]
    II = np.zeros(len(S)); valII = 0.0; Ex2 = 0.0; mII = 0.0
    bnd = 0.0
    for t in range(H + 1):
        j = max(t - 1, 0)
        for b in inner:
            es = set()
            L = kw.length(T.rk[b] - lam)
            for aa in range(j // L - 2, j // L + 3):
                V = (T.rk[b] - lam, aa, b)
                if V in kw.W and l.busy[V]:
                    es.add(('w', l.start[V]))
            es |= {('u', b, i) for i, (s, e) in enumerate(l.U[b]) if s <= j < e}
            assert len(es) <= 6
            inNC = np.zeros(len(S), bool)
            for e in es:
                inNC |= ~badS[e]
            allL = np.ones(len(S), bool); someX = np.zeros(len(S), bool)
            for e in es:
                allL &= calL[e]; someX |= calX[e]
            assert np.all(inNC | allL | someX)                                      # (7.18)
            for e in (0, 1):
                be = child[b][e]; d = Fn[t, be] - Fn[t, b]
                D = Ds[be][:, t]
                II += d * D
                mx['L7.3 C'] = max(mx['L7.3 C'], np.abs(d).max() / r_[b])
                if allL.any():
                    q_ = np.abs(d[allL]).max() / r_[b] / (muk + eps1)
                    mx['L7.3 small C'] = max(mx['L7.3 small C'], q_)
                    if es:
                        mx['L7.3 small C, E nonempty'] = max(mx['L7.3 small C, E nonempty'], q_); st['allL,E nonempty'] += 1
                    # part (b): the register
                    yy = np.abs(Yat(b, e, t))[allL].max()
                    assert yy <= muk * r_[b] + 1e-7
                valII += (p * np.where(inNC, 1, eta) * r_[b] * np.abs(D)).sum()
                mII += (p * r_[b] * np.abs(D)).sum()
                for ee in es:
                    Ex2 += (p * calX[ee] * r_[b] * np.abs(D)).sum()
    I_ = (slope * phis).sum(axis=(1, 2))
    y_ = (slope * v[None]).sum(axis=(1, 2)) + (F * G[None]).sum(axis=(1, 2))
    assert np.abs(y_ - I_ - II).max() < 1e-6 * (1 + np.abs(y_).max())               # (4.1) with the node values
    yf = ((fa[1:] - fa[:-1]) * v).sum() + (fa * G).sum()
    assert abs((p * y_).sum() - yf) < 1e-6 * (1 + abs(yf))
    mx['(7.20) C'] = max(mx['(7.20) C'], abs((p * II).sum()) / (valII + (muk + eps1) * mII + Ex2 + 1e-12))
    st['runs'] += 1; st['dirty'] += sum(dirty.values()); st['loud'] += sum(loud.values()); st['E'] += len(E)


for _ in range(runs):
    run()
print('seed', seed, 'ok', dict(st), {k: round(float(v), 4) for k, v in mx.items()})
