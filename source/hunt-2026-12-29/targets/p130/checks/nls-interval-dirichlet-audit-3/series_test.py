#!/usr/bin/env python3
"""Floating point tests (NOT proofs) of Lemmas 4.1-4.7 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md with folded modes (Lambda = -Lambda), spectators s_i = |u_i|^2+|u_-i|^2 and
quadruple directions kappa.  Coefficients are polynomials in the spectators with the norm sum |c| p^a (a Banach algebra norm for which Cauchy's
estimates (4.8) hold, >= sup norm).  Constants which are explicit in the text are tested as stated; for the others the needed constant is measured."""
import random, math, sys
from collections import defaultdict
S = 0.1
CS = sum(math.exp(-S*math.lgamma(r+1)) for r in range(1, 2000))
QUADS = [(1, 5, 5, 7), (1, 4, 7, 8), (2, 10, 10, 14), (2, 5, 10, 11), (3, 9, 13, 15), (2, 8, 14, 16), (1, 8, 11, 13) if 1+13**2 == 8**2+11**2 else (1, 7, 11, 13)]
QUADS = [t for t in QUADS if t[0]**2+t[3]**2 == t[1]**2+t[2]**2]
def kapd(t):
    a, c, d, b = t; k = defaultdict(int); k[a] += 1; k[b] += 1; k[c] -= 1; k[d] -= 1
    return dict(k)
def kz(t): return sum(v/j**2 for j, v in kapd(t).items())
def dij(i, j):
    if isinstance(i, tuple): return j**-8.0
    if isinstance(j, tuple): return i**-8.0
    return 1.0 if i == j else float(min(max(i, j), abs(i-j)**8))
def ang(i): return 1.0 if isinstance(i, tuple) else float(i)

class Sys:
    def __init__(self, typ, u, um, up, p, J):
        self.typ, self.u, self.um, self.up, self.p, self.J = typ, u, um, up, p, J
        self.sp = sorted(p)
        self.dirs = self.sp+[t for t in QUADS if set(t) <= set(self.sp)]
        self.io = [(i, j) for i in self.dirs for j in self.dirs if not (isinstance(i, tuple) and isinstance(j, tuple))] or [None]
        for j in typ:
            assert typ[-j] == typ[j] and u[-j] == u[j] and um <= u[j]*(1+1e-12) and u[j] <= up*(1+1e-12)
            if typ[j] == 'c': assert J[j] == J[-j] and J[j] >= 8*u[j]*(1-1e-12)
def padd(P, Q, c=1.0):
    R = dict(P)
    for k, v in Q.items(): R[k] = R.get(k, 0)+c*v
    return R
def pmul(P, Q):
    R = {}
    for a, x in P.items():
        for b, y in Q.items():
            if not a: k = b
            elif not b: k = a
            else:
                e = dict(a)
                for (i, n) in b: e[i] = e.get(i, 0)+n
                k = tuple(sorted(e.items()))
            R[k] = R.get(k, 0)+x*y
    return R
def pder(P, i):
    if isinstance(i, tuple):
        R = {}; z = kz(i)
        for j, c in kapd(i).items(): R = padd(R, pder(P, j), c/z)
        return R
    R = {}
    for a, x in P.items():
        e = dict(a); n = e.get(i, 0)
        if n:
            e[i] = n-1
            if e[i] == 0: del e[i]
            k = tuple(sorted(e.items())); R[k] = R.get(k, 0)+n*x
    return R
def pnorm(P, p):
    t = 0.0
    for a, x in P.items():
        v = abs(x)
        for (i, n) in a: v *= p[i]**n
        t += v
    return t
# monomials: tuple of (j,(x,y)); close: (k,a), far: (alpha,beta)
def mmul(m, n):
    e = dict(m)
    for j, (x, y) in n:
        a, b = e.get(j, (0, 0)); e[j] = (a+x, b+y)
    return tuple(sorted((j, v) for j, v in e.items() if v != (0, 0)))
def deg(m): return sum(abs(x)+y for j, (x, y) in m)
def index(m, typ): return tuple(sorted((j, x if typ[j] == 'c' else y-x) for j, (x, y) in m if (x if typ[j] == 'c' else y-x) != 0))
def supp(m): return [j for j, _ in m]
def sadd(G, H, c=1.0):
    R = dict(G)
    for m, P in H.items(): R[m] = padd(R.get(m, {}), P, c)
    return R
def smul(G, H):
    R = {}
    for m, P in G.items():
        for n, Q in H.items():
            k = mmul(m, n); R[k] = padd(R.get(k, {}), pmul(P, Q))
    return R
ONE = {(): {(): 1.0}}
def allcomps(P, sy):
    """norms of P, all first and all second derivatives: dict io -> 4 norms"""
    if sy.io == [None]: return {None: (pnorm(P, sy.p), 0, 0, 0)}
    n0 = pnorm(P, sy.p); single = {i: pder(P, i) for i in sy.sp}
    nq = {t: {j: c/kz(t) for j, c in kapd(t).items()} for t in sy.dirs if isinstance(t, tuple)}
    dir1 = dict(single)
    for t, cs in nq.items():
        R = {}
        for j, c in cs.items(): R = padd(R, single[j], c)
        dir1[t] = R
    n1 = {d_: pnorm(R, sy.p) for d_, R in dir1.items()}
    n2 = {}
    for d_, R in dir1.items():
        for i in sy.sp: n2[(d_, i)] = pnorm(pder(R, i), sy.p) if R else 0.0
    out = {}
    for io in sy.io:
        a, b = io; n12 = n2[(a, b)] if not isinstance(b, tuple) else n2[(b, a)]
        out[io] = (n0, n1[a], n1[b], n12)
    return out
def comps(P, io, p): raise RuntimeError
def weights(sy, m, io, kind, h=None, sharp=None):
    """inverse weights for e = {}, {1}, {2}, {1,2}"""
    if kind == 'full': w0 = min([sy.u[j] for j in supp(m)]+([sy.u[h]] if h else [])) if (m or h) else sy.up
    elif kind == 'flat': w0 = sy.um
    if kind == 'sharp':
        z, H = sharp
        return (z**-3, io[0]*z**-2, io[1]*z**-2, dij(*io)*(1.0 if (io[0] in H or io[1] in H) else 1/z))
    if io is None: return (1/w0, 0, 0, 0)
    return (1/w0, ang(io[0]), ang(io[1]), sy.um*dij(*io))
def qn(G, sy, sig, kind='full', sharp=None):
    gr = defaultdict(list)
    for m, P in G.items(): gr[index(m, sy.typ)].append((m, P))
    ios = sy.io if kind != 'sharp' else [io for io in sy.io if io and not any(isinstance(x, tuple) for x in io)]
    tot = 0.0
    for k, L in gr.items():
        best = 0.0; L = [(m, allcomps(P, sy)) for m, P in L]
        for io in ios:
            t = 0.0
            for m, ac in L:
                W = weights(sy, m, io, kind, sharp=sharp)
                c = ac[io]
                t += sum((a*b)**S for a, b in zip(c, W) if a)*math.exp(S*sig*deg(m))
            best = max(best, t)
        tot += best
    return tot
def qnh(F, sy, sig):
    """<F>^flat"""
    gr = defaultdict(list)
    for m, P in F.items(): gr[index(m, sy.typ)].append((m, P))
    tot = 0.0
    for k, L in gr.items():
        best = 0.0; L = [(m, allcomps(P, sy)) for m, P in L]
        for io in sy.io:
            val = {}
            for m, ac in L:
                W = weights(sy, m, io, 'flat'); c = ac[io]
                val[m] = sum((a*b)**S for a, b in zip(c, W) if a)*math.exp(S*sig*deg(m))
            for h in sy.typ: best = max(best, (sy.um/sy.u[h])**S*sum(v for m, v in val.items() if h in supp(m)))
        tot += best
    return tot
def dispnorm(w, sy, sig, flat=False):
    acc = defaultdict(lambda: defaultdict(list))
    for (h, al), G in w.items():
        for m, P in G.items():
            k = dict(index(m, sy.typ))
            if al == 'z': k[h] = k.get(h, 0)+1
            if al == 'zb': k[h] = k.get(h, 0)-1
            acc[tuple(sorted((a, b) for a, b in k.items() if b))][(h, al)].append((m, P))
    tot = 0.0
    for k, dd in acc.items():
        best = 0.0
        for (h, al), L in dd.items():
            uh = sy.um if flat else sy.u[h]; L = [(m, allcomps(P, sy)) for m, P in L]
            for io in sy.io:
                t = 0.0
                for m, ac in L:
                    W = weights(sy, m, io, 'flat' if flat else 'full', h=h); c = ac[io]
                    t += sum((uh*a*b)**S for a, b in zip(c, W) if a)*math.exp(S*sig*deg(m))
                best = max(best, t)
        tot += best
    return tot
def subst(G, w, sy, order=2):
    """G o T_w up to the given order in w, without the zeroth order"""
    typ = sy.typ; R = {}; expo = {}
    for (h, al), W in w.items():
        if al == 'th':
            for sg in (1, -1):
                acc = {}; pw = dict(ONE)
                for r in range(1, order+1):
                    pw = {m: {k: v*(1j*sg)/r for k, v in P.items()} for m, P in smul(pw, W).items()}; acc = sadd(acc, pw)
                expo[(h, sg)] = acc
    for m, P in G.items():
        res = {0: {(): P}}
        for j, (x, y) in m:
            if typ[j] == 'c': lets = [((j, (1 if x > 0 else -1, 0)), ('e', 1 if x > 0 else -1))]*abs(x)+[((j, (0, 1)), ('w', 'y'))]*y
            else: lets = [((j, (1, 0)), ('w', 'z'))]*x+[((j, (0, 1)), ('w', 'zb'))]*y
            for mono, act in lets:
                new = {}
                for o, H in res.items():
                    HL = smul(H, {(mono,): {(): 1.0}}); new[o] = sadd(new.get(o, {}), HL)
                    if o < order:
                        D = expo.get((j, act[1])) if act[0] == 'e' else w.get((j, act[1]))
                        if D: new[o+1] = sadd(new.get(o+1, {}), smul(HL if act[0] == 'e' else H, D))
                res = new
        for o, H in res.items():
            if o: R = sadd(R, H)
    return R
# ---------------------------------------------------------------- random objects
SPSETS = [[], [3], [1, 5, 7], [1, 4, 7, 8], [2, 5, 10, 11], [2, 6, 9], [30, 31]]
def rnd_sys(rng, npairs=2, close=True, tiny=False, sp=None):
    sp = rng.choice(SPSETS) if sp is None else sp
    dy = rng.sample([j for j in range(1, 13) if j not in sp], npairs)
    um = 10**rng.uniform(-6, -3)*(1e-20 if tiny else 1); up = min(1.0, um*10**rng.uniform(1, 4))
    typ, u, J = {}, {}, {}
    for j in dy:
        typ[j] = typ[-j] = rng.choice('cf' if close else 'f'); u[j] = u[-j] = um*(up/um)**rng.random()
        if typ[j] == 'c': J[j] = J[-j] = 8*u[j]*(1+3*rng.random())
    return Sys(typ, u, um, up, {i: 10**rng.uniform(-20 if tiny else -4, -1) for i in sp}, J)
def rnd_poly(rng, sp, p, size, scale):
    """random polynomials, also with single modes and with differences adapted to a quadruple"""
    P = {}
    for _ in range(size):
        k = tuple(sorted((i, rng.randint(1, 3)) for i in rng.sample(sp, rng.randint(0, min(2, len(sp))))))
        v = scale*10**rng.uniform(-3, 0)
        for (i, n) in k: v /= p[i]**n if rng.random() < .5 else 1
        P[k] = P.get(k, 0)+v
    return P
def rnd_mono(rng, typ, maxd):
    m = {}
    for _ in range(rng.randint(1, maxd)):
        j = rng.choice(list(typ)); a, b = m.get(j, (0, 0))
        if typ[j] == 'c':
            if rng.random() < .5: b += 1
            else: a += (1 if a > 0 else -1) if a else rng.choice((1, -1))
        elif rng.random() < .5: a += 1
        else: b += 1
        m[j] = (a, b)
    return tuple(sorted(m.items()))
def rnd_series(rng, sy, n, maxd):
    G = {}
    for _ in range(n):
        m = rnd_mono(rng, sy.typ, maxd); G[m] = padd(G.get(m, {}), rnd_poly(rng, sy.sp, sy.p, 2, 10**rng.uniform(-6, 0)))
    return G
def scale(G, c): return {m: {k: v*c for k, v in P.items()} for m, P in G.items()}

def rnd_disp(rng, sy, n, d):
    w = {}  # at most n monomials of degree <= d per component
    for h in sy.typ:
        for al in (('th', 'y') if sy.typ[h] == 'c' else ('z', 'zb')):
            if rng.random() < .6: w[(h, al)] = rnd_series(rng, sy, rng.randint(1, n), d)
    return w
def test41(trials, seed=3):
    rng = random.Random(seed); wo = [0]*4
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, 2)); sig = rng.choice([0, .3, 1.0]); de = rng.choice([1.0, .3, .05])
        G = rnd_series(rng, sy, rng.randint(1, 3), 4); w = rnd_disp(rng, sy, 2, 3)
        if not w: continue
        for fl in (False, True):
            eta = .5*S*de/CS; c = (eta/dispnorm(w, sy, sig, fl))**(1/S); ww = {k: scale(W, c) for k, W in w.items()}
            kind = 'flat' if fl else 'full'
            D = subst(G, ww, sy, 2); r = qn(D, sy, sig, kind)/(2*CS*eta/(S*de)*qn(G, sy, sig+de, kind))
            wo[fl] = max(wo[fl], r)
            if sy.sp:                                              # Lemma 4.7(a): sharp norms, displacement small in the flat norm
                z = sy.um*rng.random(); H = set(rng.sample(sy.sp, rng.randint(0, len(sy.sp))))
                if fl:
                    r = qn(D, sy, sig, 'sharp', (z, H))/(2*CS*eta/(S*de)*qn(G, sy, sig+de, 'sharp', (z, H))); wo[2] = max(wo[2], r)
    print("4.1  max LHS/RHS (difference): full %.3f, flat %.3f;  4.7(a) sharp: %.3f   (must be <= 1)" % tuple(wo[:3]))
def ham_field(Fs, sy):
    X = {}
    for h, t in sy.typ.items():
        A, B = {}, {}
        for m, P in Fs.items():
            e = dict(m)
            if h not in e: continue
            x, y = e[h]
            def put(D, val, c):
                f = dict(e); f[h] = val
                if val == (0, 0): del f[h]
                k = tuple(sorted(f.items())); D[k] = padd(D.get(k, {}), {kk: v*c/sy.u[h] for kk, v in P.items()})
            if t == 'c':
                if y: put(A, (x, y-1), y)
                if x: put(B, (x, y), -1j*x)
            else:
                if y: put(A, (x, y-1), -1j*y)
                if x: put(B, (x-1, y), 1j*x)
        if t == 'c': X[(h, 'th')] = A; X[(h, 'y')] = B
        else: X[(h, 'z')] = A; X[(h, 'zb')] = B
    return {k: v for k, v in X.items() if v}
def test43(trials, seed=5):
    rng = random.Random(seed); wm = [0, 0]
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, 2)); sig = rng.choice([0, .3, 1.0]); de = rng.choice([1.0, .3, .05])
        Fs = rnd_series(rng, sy, rng.randint(1, 5), 5); X = ham_field(Fs, sy)
        if not X: continue
        wm[0] = max(wm[0], dispnorm(X, sy, sig)/(4/de*qn(Fs, sy, sig+de)))
        wm[1] = max(wm[1], dispnorm(X, sy, sig, True)/(4/de*qnh(Fs, sy, sig+de)))
    print("4.3  max |X_F|/((4/delta)[[F]]): %.3f, flat with <F>: %.3f   (must be <= 1)" % tuple(wm))

def test43b(trials, seed=6):
    """coefficient of t in G o phi_F^t, i.e. {G,F}: first order of the proof gives [[{G,F}]]_sigma <= 4/(s delta^2) [[F]]_{sigma+delta} [[G]]_{sigma+delta};
    the same for the flat norms with <F> and for the sharp norms (Lemma 4.7(a))"""
    rng = random.Random(seed); wm = [0, 0, 0]; n = 0
    while n < trials:
        sy = rnd_sys(rng, rng.randint(1, 3)); sig = rng.choice([0, .3, 1.0]); de = rng.choice([1.0, .3, .05])
        Fs = rnd_series(rng, sy, rng.randint(1, 4), 5); G = rnd_series(rng, sy, rng.randint(1, 4), 5); X = ham_field(Fs, sy)
        if not X: continue
        B = subst(G, X, sy, 1)
        if not B: continue
        n += 1; k = 4/(S*de*de)
        wm[0] = max(wm[0], qn(B, sy, sig)/(k*qn(Fs, sy, sig+de)*qn(G, sy, sig+de)))
        wm[1] = max(wm[1], qn(B, sy, sig, 'flat')/(k*qnh(Fs, sy, sig+de)*qn(G, sy, sig+de, 'flat')))
        if sy.sp:
            sh = (sy.um*rng.random(), set(rng.sample(sy.sp, rng.randint(0, len(sy.sp)))))
            wm[2] = max(wm[2], qn(B, sy, sig, 'sharp', sh)/(k*qnh(Fs, sy, sig+de)*qn(G, sy, sig+de, 'sharp', sh)))
    print("4.3, 4.7(a)  bracket, max LHS/((4/(s delta^2)) [[F]] [[G]]): full %.4f, flat %.4f, sharp %.4f   (must be <= 1)" % tuple(wm))

# ---------------------------------------------------------------- Lemma 4.4(b)
def test44(trials, seed=9):
    """g = g_0(s) + sum_j x_j g_j(s) + sum x_j x_j' g_jj'(s), x_j = I_j - 2 J_j; D computed from the hypotheses on P_Q; then scaled to C #L (u^+ D)^s = chi^s"""
    rng = random.Random(seed); worst = 0; worst_diff = 0
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, 2), tiny=True); Lp = sorted(j for j in sy.typ if j > 0); nL = len(sy.typ)
        Q = 1e5*(2*nL)**10*rng.choice([1, 10, 1e4]); sig = rng.choice([0, .5, 1.0])
        # polynomial in x (tuple of (('x',j),n)) with coefficients polynomials in s
        terms = {}
        for _t in range(rng.randint(1, 4)):
            a = defaultdict(int)
            for _i in range(rng.randint(1, 3)): a[rng.choice(Lp)] += 1
            P = rnd_poly(rng, sy.sp, sy.p, 2, 10**rng.uniform(-3, 0))
            c = 1.0
            for j, n in a.items(): c /= (2*Q*sy.u[j])**n
            terms[tuple(sorted(a.items()))] = {k: v*c for k, v in P.items()}
        lin = {}
        for i in sy.sp:
            if rng.random() < .7: lin[((i, 1),)] = rng.uniform(-1, 1)/sy.p[i]*10**rng.uniform(-3, 0)
        def nrm(T):                                                # l1 norm on P_Q of a dict a -> P
            t = 0
            for a, P in T.items():
                v = pnorm(P, sy.p)
                for j, n in a: v *= (2*Q*sy.u[j])**n
                t += v
            return t
        full = dict(terms); full[()] = dict(lin)
        D = 0
        for j in Lp:
            T = {}
            for a, P in full.items():
                e = dict(a)
                if j in e:
                    n = e[j]; e[j] -= 1
                    if not e[j]: del e[j]
                    T[tuple(sorted(e.items()))] = {k: v*n for k, v in P.items()}
            D = max(D, nrm(T))
        for io in sy.io:
            if io is None: continue
            for d_ in io: D = max(D, ang(d_)*nrm({a: pder(P, d_) for a, P in full.items()}))
            D = max(D, sy.um*dij(*io)*nrm({a: pder(pder(P, io[0]), io[1]) for a, P in full.items()}))
        if D == 0: continue
        C = 2*(2*(2e4)**S+3)                                       # the constant that the proof gives (2 (2e4)^s #L + 6 <= (..)#L)
        chi = 1.0; k0 = chi/(sy.up*(C*nL)**(1/S)*D)                # scale factor for the non constant part
        full = {a: {k: v*k0 for k, v in P.items()} for a, P in full.items()}
        dev = pnorm(full[()], sy.p)                                # variation of g_0 in s
        if dev > .3: full = {a: {k: v*.3/dev for k, v in P.items()} for a, P in full.items()}; dev = .3
        g0c = chi+dev                                              # so |g_0(s)| >= chi on the polydisc
        # series of (g-g_0) in the letters
        ser = {}
        for a, P in full.items():
            if not a: continue
            cur = {(): P}
            for j, n in a:
                for _i in range(n):
                    if sy.typ[j] == 'c': fac = {((j, (0, 1)),): {(): sy.u[j]}, ((-j, (0, 1)),): {(): sy.u[j]}}
                    else: fac = {((j, (1, 1)),): {(): sy.u[j]}, ((-j, (1, 1)),): {(): sy.u[j]}}
                    cur = smul(cur, fac)
            ser = sadd(ser, cur)
        # 1/g_0 as a power series in s: (1/g0c) sum (-lin/g0c)^n;  1/g = 1/g_0 - (g-g_0)/g_0^2 + ...
        inv = {(): 1/g0c}; pw = {(): 1/g0c}; mlin = {k: -v/g0c for k, v in full[()].items()}
        cut = lambda P: {k: v for k, v in P.items() if sum(n for _, n in k) <= 4}      # truncation in the degree in s
        for n in range(1, 4): pw = cut(pmul(pw, mlin)); inv = padd(inv, pw)
        R = {(): inv}; T = {(): inv}
        for n in (1, 2):
            T = {m: cut(P) for m, P in scale(smul(T, {m: cut(pmul(P, inv)) for m, P in ser.items()}), -1.0).items()}; R = sadd(R, T)
        # the full l1 norm of inv may exceed 1/chi; the sup norm of 1/g_0 is <= 1/chi: use 1/chi for the monomial 1, e = {}
        val = 0; AC = {m: allcomps(P, sy) for m, P in R.items()}
        for io in sy.io:
            t = 0
            for m, P in R.items():
                W = weights(sy, m, io, 'full'); c = AC[m][io]
                if m == (): c = (1/chi,)+tuple(c[1:])
                t += sum((x*y)**S for x, y in zip(c, W) if x)*math.exp(S*sig*deg(m))
            val = max(val, t)
        worst = max(worst, sy.up**S*val*chi**S)
    print("4.4(b)  max (u^+)^s [[1/g]] chi^s = %.3f   (must be <= 2)" % worst)

# ---------------------------------------------------------------- change of the system
def convert(G, old, new, Jn, maxa=3):
    R = {}
    for m, P in G.items():
        for exps, x in P.items():
            cur = {(): {tuple((i, n) for (i, n) in exps if i not in new.typ): x}}
            for (i, n) in exps:
                if i in new.typ:
                    if new.typ[i] == 'f': one = {((i, (1, 1)),): {(): new.u[i]}, ((-i, (1, 1)),): {(): new.u[i]}}
                    else: one = {(): {(): 2*Jn[i]}, ((i, (0, 1)),): {(): new.u[i]}, ((-i, (0, 1)),): {(): new.u[i]}}
                    for _ in range(n): cur = smul(cur, one)
            for j, (a, b) in m:
                to, tn = old.typ[j], new.typ[j]
                if to == 'c':
                    al = (Jn[j]-old.J[j])/old.u[j]; rh = new.u[j]/old.u[j]; fac = {}
                    for c in range(b+1):
                        k = tuple(x_ for x_ in [(j, (a, c))] if x_[1] != (0, 0)); v = math.comb(b, c)*al**(b-c)*rh**c
                        if v: fac[k] = {(): v}
                elif tn == 'f': fac = {((j, (a, b)),): {(): (new.u[j]/old.u[j])**((a+b)/2)}}
                else:
                    pre = (Jn[j]/old.u[j])**((a+b)/2); e = (a+b)/2; fac = {}; c_ = 1.0
                    for c in range(0, maxa+1):
                        if c: c_ *= (e-c+1)/c
                        if c_ == 0: break
                        k = tuple(x_ for x_ in [(j, (b-a, c))] if x_[1] != (0, 0)); fac[k] = {(): pre*c_*(new.u[j]/Jn[j])**c}
                cur = smul(cur, fac)
            R = sadd(R, cur)
    return R
def test45(trials, seed=7):
    rng = random.Random(seed); worst = 0; wf = 0; ws = 0; n = 0; info = None
    while n < trials:
        old = rnd_sys(rng, rng.randint(1, 2), tiny=True)
        N = rng.sample(old.sp, rng.randint(0, min(2, len(old.sp)))) if rng.random() < .7 else []
        nt, nu, nJ = {}, {}, {}; ok = True
        for j in [j for j in old.typ if j > 0]:
            if old.typ[j] == 'c':
                rh = 10**(-rng.uniform(12, 16)); t = 'c'; v = old.u[j]*rh; room = 1-(rh*math.e)**S
                if room <= 0: ok = False; break
                Jv = old.J[j]+rng.choice((-1, 1))*room**(1/S)*rng.random()*old.u[j]
            elif rng.random() < .5: t = 'f'; v = old.u[j]*10**(-rng.uniform(0, 8)); Jv = None
            else:
                t = 'c'; Jv = old.u[j]*(1/(2*math.exp(S)))**(2/S)*rng.random(); v = Jv*.5**(1/S)/math.e*rng.random()
            for h in (j, -j):
                nt[h] = t; nu[h] = v
                if Jv is not None: nJ[h] = Jv
        if not ok: continue
        for i in N:
            b = (0.25/len(N)/4)**(1/S)*old.p[i]/math.e**2                 # b_i^s = 4 (e^2 (J+u)/p)^s = 1/(4 #N)
            if rng.random() < .5: t, v, Jv = 'f', b*rng.random(), None
            else: tot = b*rng.random(); t, Jv = 'c', tot*.9; v = min(tot*.1, Jv/8)
            for h in (i, -i):
                nt[h] = t; nu[h] = v
                if Jv is not None: nJ[h] = Jv
        num = min(list(nu.values())+[old.um])*rng.choice((1, .01)); nup = max(nu.values())*rng.choice((1, 10)); nup = min(1.0, nup)
        new = Sys(nt, nu, num, max(nup, max(nu.values())), {i: old.p[i]*rng.choice((1, .1)) for i in old.sp if i not in N}, nJ)
        sg = rng.choice([0, .5, 1.0]); st = sg*rng.choice((1, .5))
        G = rnd_series(rng, old, rng.randint(1, 4), 4); H = convert(G, old, new, nJ)
        L = max([1.0, old.up/new.up]+[old.u[j]/nu[j] for j in old.typ])
        r = qn(H, new, st)/((1+len(N))*L**S*qn(G, old, sg))
        if r > worst: worst, info = r, len(N)
        if not N:
            um = min(old.um, min(nu.values())); o2 = Sys(old.typ, old.u, um, old.up, old.p, old.J); n2 = Sys(nt, nu, um, new.up, new.p, nJ)
            wf = max(wf, qn(H, n2, st, 'flat')/qn(G, o2, sg, 'flat'))
            if old.sp:
                z = um*rng.random(); Hh = set(rng.sample(old.sp, rng.randint(0, len(old.sp))))
                ws = max(ws, qn(H, n2, st, 'sharp', (z, Hh))/qn(G, o2, sg, 'sharp', (z, Hh)))
        n += 1
    print("4.5  max LHS/((1+#N)L^s RHS) = %.3f (#N=%s; an absolute constant);  flat, N empty: %.3f (<= 1);  4.7(b) sharp: %.3f (<= 1)" % (worst, info, wf, ws))
def test46(trials, seed=11):
    rng = random.Random(seed); wa = wb = 0; n = 0
    while n < trials:
        sp = rng.choice(SPSETS); a = rng.choice([.5, 1, 3, 6]); de = rng.choice([1.0, .5, .1])
        for part in 'ab':
            old = rnd_sys(rng, rng.randint(2, 4), sp=sp)
            c3 = 1e-26 if part == 'b' else 1.0
            R = {j: (1.0 if old.typ[j] == 'c' else c3*abs(j)**(-a)) for j in old.typ}
            CL = 1.0
            for j in R:
                for jp in R:
                    r = max(2, -(-abs(j)//abs(jp))); CL = max(CL, R[jp]/(r**a*R[j]))
            Fs = {}
            for _ in range(rng.randint(1, 5)):
                for _t in range(400):
                    m = rnd_mono(rng, old.typ, 6); k = dict(index(m, old.typ))
                    if sum(k.values()) == 0 and sum(x*y for x, y in k.items()) == 0: break
                else: continue
                Fs[m] = padd(Fs.get(m, {}), rnd_poly(rng, old.sp, old.p, 2, 10**rng.uniform(-6, 0)))
            if not Fs: continue
            nu = {j: R[j]*old.u[j] for j in old.typ}
            if part == 'a':
                N = rng.sample(old.sp, rng.randint(0, min(2, len(old.sp)))); nt = dict(old.typ)
                for i in N:
                    v = (0.25/len(N)/4)**(1/S)*old.p[i]/math.e**2*rng.random()
                    for h in (i, -i): nt[h] = 'f'; nu[h] = v
                num = min(list(nu.values())+[old.um])
                rest = [i for i in old.sp if i not in N]
                for i in rest:                                        # (4.12)
                    for h in N: num = min(num, old.um*dij(i, h)/i)
                for h in N: num = min(num, old.um*h**-8.0)
                new = Sys(nt, nu, num, max(list(nu.values())+[old.up]), {i: old.p[i] for i in rest}, dict(old.J))
                H = convert(Fs, old, new, old.J)
                if qnh(H, new, 0.0): wa = max(wa, qnh(H, new, 0.0)/(CL**S*qn(Fs, old, de)))
            else:
                nt = {j: 'c' for j in old.typ}; nJ = {}
                for j in nt:
                    if j > 0: nJ[j] = nJ[-j] = old.J[j] if old.typ[j] == 'c' else nu[j]*rng.uniform(8, 200)
                new = Sys(nt, nu, min(list(nu.values())+[old.um]), old.up, dict(old.p), nJ)
                H = convert(Fs, old, new, nJ, 3)
                wb = max(wb, qn(H, new, 0.0)/(CL**S*qn(Fs, old, de)))
        n += 1
    print("4.6  max LHS/(C_L^s RHS): (a) %.3f, (b) %.3f   (statement: <= (C'/delta)^{C'})" % (wa, wb))
if __name__ == "__main__":
    print("c_s = %.4f, quadruples %s" % (CS, QUADS))
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 1; sd = int(sys.argv[2]) if len(sys.argv) > 2 else 0; which = sys.argv[3] if len(sys.argv) > 3 else '13456'
    if '1' in which: test41(int(100*k), 3+100*sd)
    if '3' in which: test43(int(600*k), 5+100*sd); test43b(int(300*k), 6+100*sd)
    if '4' in which: test44(int(400*k), 9+100*sd)
    if '5' in which: test45(int(400*k), 7+100*sd)
    if '6' in which: test46(int(400*k), 11+100*sd)
