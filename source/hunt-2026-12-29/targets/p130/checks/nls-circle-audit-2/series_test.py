#!/usr/bin/env python3
"""A small implementation of the series of Section 4 (sparse; coefficients = polynomials in the spectator actions with the
norm sum |c| p^a, which is >= the sup norm and equal to it for nonnegative coefficients) and numerical tests of
Lemma 4.1, 4.3 (explicit constants), 4.4, 4.5, 4.6 (unspecified constants: the needed constant is measured)."""
import random, math, itertools, sys
from collections import defaultdict
S = 0.1
CS = sum(math.exp(-S*math.lgamma(r+1)) for r in range(1, 2000))
br = lambda n: max(1, abs(n))
def dij(i, j): return 1 if i == j else max(br(i), br(j))

class Sys:
    def __init__(self, typ, u, um, up, p, J=None):
        self.typ, self.u, self.um, self.up, self.p, self.J = typ, u, um, up, p, J or {}
        self.sp = sorted(p)
        assert all(um <= u[j]*(1+1e-12) and u[j] <= up*(1+1e-12) for j in typ), "units"
        for j in typ:
            if typ[j] == 'c' and J is not None: assert self.J[j] >= 8*u[j]*(1-1e-12)
# ---------------------------------------------------------------- polynomials in the spectators: dict exps(tuple of (i,a))->coef
def padd(P, Q, c=1.0):
    R = dict(P)
    for k, v in Q.items(): R[k] = R.get(k, 0)+c*v
    return R
def pmul(P, Q):
    R = {}
    for a, x in P.items():
        for b, y in Q.items():
            e = dict(a)
            for (i, n) in b: e[i] = e.get(i, 0)+n
            k = tuple(sorted(e.items())); R[k] = R.get(k, 0)+x*y
    return R
def pder(P, i):
    R = {}
    for a, x in P.items():
        e = dict(a); n = e.get(i, 0)
        if n:
            e[i] = n-1
            if e[i] == 0: del e[i]
            R[tuple(sorted(e.items()))] = R.get(tuple(sorted(e.items())), 0)+n*x
    return R
def pnorm(P, p):
    t = 0.0
    for a, x in P.items():
        v = abs(x)
        for (i, n) in a: v *= p[i]**n
        t += v
    return t
# ---------------------------------------------------------------- monomials: tuple of (j,(x,y)) close: (k,a), far: (alpha,beta)
def mmul(m, n, typ):
    e = dict(m)
    for j, (x, y) in n:
        a, b = e.get(j, (0, 0)); e[j] = (a+x, b+y)
    return tuple(sorted((j, v) for j, v in e.items() if v != (0, 0)))
def deg(m, typ): return sum(abs(x)+y for j, (x, y) in m)
def kappa(m, typ): return tuple(sorted((j, x if typ[j] == 'c' else y-x) for j, (x, y) in m if (x if typ[j] == 'c' else y-x) != 0))
def supp(m): return [j for j, _ in m]
def sadd(G, H, c=1.0):
    R = dict(G)
    for m, P in H.items(): R[m] = padd(R.get(m, {}), P, c)
    return R
def smul(G, H, typ, maxdeg=None):
    R = {}
    for m, P in G.items():
        for n, Q in H.items():
            k = mmul(m, n, typ)
            R[k] = padd(R.get(k, {}), pmul(P, Q))
    return R
ONE = {(): {(): 1.0}}
# ---------------------------------------------------------------- quasi-norms
def parts(P, i, j, p):
    """norms of the e-components for iota=(i,j)"""
    Pi = pder(P, i); Pj = pder(P, j); Pij = pder(Pi, j)
    return pnorm(P, p), pnorm(Pi, p), pnorm(Pj, p), pnorm(Pij, p)
def qn(G, sy, sig, flat=False, bykappa=False, idx=None):
    groups = defaultdict(list)
    for m, P in G.items(): groups[(idx or kappa)(m, sy.typ)].append((m, P))
    iotas = [(i, j) for i in sy.sp for j in sy.sp] or [None]
    tot = {}
    for k, L in groups.items():
        best = 0.0
        for io in iotas:
            t = 0.0
            for m, P in L:
                w0 = sy.um if flat else (min([sy.u[j] for j in supp(m)]) if m else sy.up)
                f = math.exp(S*sig*deg(m, sy.typ))
                if io is None: t += (pnorm(P, sy.p)/w0)**S*f
                else:
                    a, b, c, d_ = parts(P, io[0], io[1], sy.p)
                    t += ((a/w0)**S+(b*br(io[0]))**S+(c*br(io[1]))**S+(d_*sy.um*dij(*io))**S)*f
            best = max(best, t)
        tot[k] = best
    return tot if bykappa else sum(tot.values())
def qn_h_flat(F, sy, sig):
    """<F>^flat"""
    groups = defaultdict(list)
    for m, P in F.items(): groups[kappa(m, sy.typ)].append((m, P))
    iotas = [(i, j) for i in sy.sp for j in sy.sp] or [None]
    tot = 0.0
    for k, L in groups.items():
        best = 0.0
        for h in sy.typ:
            LL = [(m, P) for m, P in L if h in supp(m)]
            if not LL: continue
            for io in iotas:
                t = 0.0
                for m, P in LL:
                    f = math.exp(S*sig*deg(m, sy.typ)); pre = sy.um/sy.u[h]
                    if io is None: t += (pre*pnorm(P, sy.p)/sy.um)**S*f
                    else:
                        a, b, c, d_ = parts(P, io[0], io[1], sy.p)
                        t += ((pre*a/sy.um)**S+(pre*b*br(io[0]))**S+(pre*c*br(io[1]))**S+(pre*d_*sy.um*dij(*io))**S)*f
                best = max(best, t)
        tot += best
    return tot
def dispnorm(w, sy, sig, flat=False):
    """|w|: w[(h,alpha)] = series; alpha in th,y,z,zb"""
    acc = defaultdict(lambda: defaultdict(list))   # relative index -> (h,alpha) -> list
    for (h, al), G in w.items():
        for m, P in G.items():
            k = dict(kappa(m, sy.typ))
            if al == 'z': k[h] = k.get(h, 0)+1      # kappa(z_h) = -e_h
            if al == 'zb': k[h] = k.get(h, 0)-1
            k = tuple(sorted((a, b) for a, b in k.items() if b))
            acc[k][(h, al)].append((m, P))
    iotas = [(i, j) for i in sy.sp for j in sy.sp] or [None]
    tot = 0.0
    for k, dd in acc.items():
        best = 0.0
        for (h, al), L in dd.items():
            for io in iotas:
                t = 0.0
                for m, P in L:
                    w0 = sy.um if flat else min([sy.u[j] for j in supp(m)]+[sy.u[h]])
                    uh = sy.um if flat else sy.u[h]
                    f = math.exp(S*sig*deg(m, sy.typ))
                    if io is None: t += (uh*pnorm(P, sy.p)/w0)**S*f
                    else:
                        a, b, c, d_ = parts(P, io[0], io[1], sy.p)
                        t += ((uh*a/w0)**S+(uh*b*br(io[0]))**S+(uh*c*br(io[1]))**S+(uh*d_*sy.um*dij(*io))**S)*f
                best = max(best, t)
        tot += best
    return tot
# ---------------------------------------------------------------- substitution T_w to finite order in w
def subst(G, w, sy, order=3):
    typ = sy.typ; R = {}
    expo = {}
    for (h, al), W in w.items():
        if al == 'th':
            for sg in (1, -1):
                acc = {}; pw = dict(ONE)
                for r in range(1, order+1):
                    pw = {m: {k: v*(1j*sg)/r for k, v in P.items()} for m, P in smul(pw, W, typ).items()}
                    acc = sadd(acc, pw)
                expo[(h, sg)] = acc
    for m, P in G.items():
        # list of letters
        cur = [(0, {(): P})]
        res = {0: {(): P}}
        for j, (x, y) in m:
            if typ[j] == 'c':
                lets = [((j, (1 if x > 0 else -1, 0)), ('e', j, 1 if x > 0 else -1))]*abs(x)+[((j, (0, 1)), ('w', j, 'y'))]*y
            else:
                lets = [((j, (1, 0)), ('w', j, 'z'))]*x+[((j, (0, 1)), ('w', j, 'zb'))]*y
            for mono, act in lets:
                new = {}
                for o, H in res.items():
                    new[o] = sadd(new.get(o, {}), smul(H, {(mono,): {(): 1.0}}, typ))
                    if o < order:
                        if act[0] == 'e':
                            D = expo.get((j, act[2]))
                            if D: new[o+1] = sadd(new.get(o+1, {}), smul(smul(H, {(mono,): {(): 1.0}}, typ), D, typ))
                        else:
                            D = w.get((j, act[2]))
                            if D: new[o+1] = sadd(new.get(o+1, {}), smul(H, D, typ))
                res = new
        for o, H in res.items(): R = sadd(R, H)
    return R
# ---------------------------------------------------------------- random objects
def rnd_sys(rng, nd=3, ns=2, lo=1e-3, close=True):
    modes = rng.sample(range(-9, 10), nd+ns)
    um = 10**rng.uniform(-6, -3); up = um*10**rng.uniform(1, 4); up = min(up, 1.0)
    typ = {j: rng.choice('cf' if close else 'f') for j in modes[:nd]}
    u = {j: um*(up/um)**rng.random() for j in typ}
    p = {i: 10**rng.uniform(-4, -1) for i in modes[nd:]}
    J = {j: 8*u[j]*(1+3*rng.random()) for j in typ if typ[j] == 'c'}
    return Sys(typ, u, um, up, p, J)
def rnd_poly(rng, sp, size, scale):
    P = {}
    for _ in range(size):
        k = tuple(sorted((i, rng.randint(1, 3)) for i in rng.sample(sp, rng.randint(0, len(sp)))))
        P[k] = P.get(k, 0)+scale*10**rng.uniform(-3, 0)
    return P
def rnd_mono(rng, typ, maxd):
    m = {}
    for _ in range(rng.randint(1, maxd)):
        j = rng.choice(list(typ)); a, b = m.get(j, (0, 0))
        if typ[j] == 'c':
            t = rng.random()
            if t < .5: b += 1
            else: a += (1 if a > 0 else -1) if a else rng.choice((1, -1))
        else:
            if rng.random() < .5: a += 1
            else: b += 1
        m[j] = (a, b)
    return tuple(sorted(m.items()))
def rnd_series(rng, sy, n, maxd, scale=1.0):
    G = {}
    for _ in range(n):
        m = rnd_mono(rng, sy.typ, maxd); G[m] = padd(G.get(m, {}), rnd_poly(rng, sy.sp, 2, scale*10**rng.uniform(-6, 0)))
    return G
def scale_series(G, c): return {m: {k: v*c for k, v in P.items()} for m, P in G.items()}

def test41(trials, seed=3):
    rng = random.Random(seed); worst = [0, 0, 0, 0]
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, 3), rng.randint(0, 2)); sig = rng.choice([0, .3, 1.0]); de = rng.choice([1.0, .3, .05])
        G = rnd_series(rng, sy, rng.randint(1, 4), 4)
        w = {}
        for h in sy.typ:
            for al in (('th', 'y') if sy.typ[h] == 'c' else ('z', 'zb')):
                if rng.random() < .7: w[(h, al)] = rnd_series(rng, sy, rng.randint(1, 2), 3)
        if not w: continue
        for flat in (False, True):
            eta0 = 0.5*S*de/CS
            n0 = dispnorm(w, sy, sig, flat)
            c = (eta0/n0)**(1/S)
            ww = {k: scale_series(W, c) for k, W in w.items()}
            eta = dispnorm(ww, sy, sig, flat); assert abs(eta/eta0-1) < 1e-6
            H = subst(G, ww, sy, 2)
            D = sadd(H, G, -1.0)
            # remove exact zero coefficients (rounding of the r=0 term)
            D = {m: {k: v for k, v in P.items() if v != 0} for m, P in D.items()}
            lhs = qn(D, sy, sig, flat); rhs = 2*CS*eta/(S*de)*qn(G, sy, sig+de, flat)
            worst[0+2*flat] = max(worst[0+2*flat], lhs/rhs)
            worst[1+2*flat] = max(worst[1+2*flat], qn(H, sy, sig, flat)/(2*qn(G, sy, sig+de, flat)))
    print("Lemma 4.1: max of LHS/RHS (difference, value; flat difference, flat value):", ["%.3f" % x for x in worst])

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
                if y: put(A, (x, y-1), y)           # theta-component
                if x: put(B, (x, y), -1j*x)         # y-component
            else:
                if y: put(A, (x, y-1), -1j*y)       # z-component
                if x: put(B, (x-1, y), 1j*x)        # zbar-component
        if t == 'c': X[(h, 'th')] = A; X[(h, 'y')] = B
        else: X[(h, 'z')] = A; X[(h, 'zb')] = B
    return {k: v for k, v in X.items() if v}
def test43(trials, seed=5):
    rng = random.Random(seed); wm = [0, 0]
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, 3), rng.randint(0, 2)); sig = rng.choice([0, .3, 1.0]); de = rng.choice([1.0, .3, .05])
        Fs = rnd_series(rng, sy, rng.randint(1, 5), 5); X = ham_field(Fs, sy)
        if not X: continue
        wm[0] = max(wm[0], dispnorm(X, sy, sig)/(4/de*qn(Fs, sy, sig+de)))
        wm[1] = max(wm[1], dispnorm(X, sy, sig, True)/(4/de*qn_h_flat(Fs, sy, sig+de)))
    print("Lemma 4.3: max of |X_F| / ((4/delta)[[F]]), and flat version:", ["%.3f" % x for x in wm])

# ---------------------------------------------------------------- change of the system (Lemma 4.5)
def binhalf(a):
    c = 1.0
    for t in range(a): c *= (0.5-t)/(t+1)
    return c
def convert(G, old, new, Jn, maxa=8):
    """write G (w.r.t. old) as a series w.r.t. new; Jn: centres of the new close modes; series in y truncated at maxa"""
    R = {}
    for m, P in G.items():
        # spectators which become dynamic
        for exps, x in P.items():
            cur = {(): {tuple((i, n) for (i, n) in exps if i not in new.typ): x}}
            for (i, n) in exps:
                if i in new.typ:
                    if new.typ[i] == 'f': fac = {((i, (n, n)),): {(): new.u[i]**n}}
                    else: fac = {(((i, (0, c)),) if c else ()): {(): math.comb(n, c)*Jn[i]**(n-c)*new.u[i]**c} for c in range(n+1)}
                    cur = smul(cur, fac, new.typ)
            for j, (a, b) in m:
                to, tn = old.typ[j], new.typ[j]
                if to == 'c':
                    al = (Jn[j]-old.J[j])/old.u[j]; rh = new.u[j]/old.u[j]
                    fac = {}
                    for c in range(b+1):
                        k = tuple(x_ for x_ in [(j, (a, c))] if x_[1] != (0, 0)); v = math.comb(b, c)*al**(b-c)*rh**c
                        if v: fac[k] = {(): v}
                elif tn == 'f':
                    fac = {((j, (a, b)),): {(): (new.u[j]/old.u[j])**((a+b)/2)}}
                else:
                    pre = (Jn[j]/old.u[j])**((a+b)/2); e = (a+b)/2; fac = {}; c_ = 1.0
                    for c in range(0, maxa+1):
                        if c: c_ *= (e-c+1)/c
                        if c_ == 0: break
                        k = tuple(x_ for x_ in [(j, (b-a, c))] if x_[1] != (0, 0))
                        fac[k] = {(): pre*c_*(new.u[j]/Jn[j])**c}
                cur = smul(cur, fac, new.typ)
            R = sadd(R, cur)
    return R
def test45(trials, seed=7):
    rng = random.Random(seed); worst = 0; worstflat = 0; info = None; n = 0
    while n < trials:
        nd = rng.randint(1, 3); ns = rng.randint(0, 3)
        modes = rng.sample(range(-30, 31), nd+ns)
        um = 10**rng.uniform(-30, -20); up = um*10**rng.uniform(1, 10)
        typ = {j: rng.choice('cf') for j in modes[:nd]}
        u = {j: um*(up/um)**rng.random() for j in typ}
        J = {j: 8*u[j]*(1+3*rng.random()) for j in typ if typ[j] == 'c'}
        p = {i: 10**rng.uniform(-20, 0) for i in modes[nd:]}
        old = Sys(typ, u, um, up, p, J)
        # new system
        N = rng.sample(modes[nd:], rng.randint(0, ns))
        ntyp = {}; nu = {}; nJ = {}
        numin = um*10**rng.uniform(-12, 0); nup = up*10**rng.uniform(-5, 0)
        big = 2.0**(1/S)
        ok = True
        for j in typ:
            if typ[j] == 'c':
                ntyp[j] = 'c'; rh = 10**(-rng.uniform(12, 16)); nu[j] = max(numin, u[j]*rh)
                rr = nu[j]/u[j]
                room = 1-(rr*math.e)**S
                if room <= 0: ok = False; break
                alp = (room**(1/S))*rng.random(); nJ[j] = J[j]+rng.choice((-1, 1))*alp*u[j]
            else:
                if rng.random() < .5:
                    ntyp[j] = 'f'; nu[j] = max(numin, u[j]*10**(-rng.uniform(0, 8)))
                else:
                    ntyp[j] = 'c'; nJ[j] = u[j]*(1/(2*math.exp(S)))**(2/S)*rng.random(); nu[j] = nJ[j]*(0.5)**(1/S)/math.e*rng.random()
                    nu[j] = max(nu[j], numin)
                    if (math.e*nu[j]/nJ[j])**S > .5: ok = False; break
            if nu[j] > nup: nup = nu[j]
            if nu[j] < numin: numin = nu[j]
        if not ok: continue
        for i in N:
            b = (0.25/len(N)/2)**(1/S)*p[i]/math.e**2     # b_i^s = 1/(4 #N)
            if rng.random() < .5: ntyp[i] = 'f'; nu[i] = b*rng.random()
            else: ntyp[i] = 'c'; tot = b*rng.random(); nJ[i] = tot*.9; nu[i] = tot*.1*(.5)**(1/S)
            nup = max(nup, nu[i]); numin = min(numin, nu[i])
        numin = min(numin, um)
        np_ = {i: p[i]*rng.choice((1, .1)) for i in p if i not in N}
        new = Sys(ntyp, nu, numin, nup, np_, nJ)
        sg = rng.choice([0, .5, 1.0]); st = sg*rng.choice((1, 1, .5))
        G = rnd_series(rng, old, rng.randint(1, 5), 4)
        H = convert(G, old, new, nJ, 4)
        L = max([1.0, up/nup]+[u[j]/nu[j] for j in typ])
        r = qn(H, new, st)/((1+len(N))*L**S*qn(G, old, sg))
        if r > worst: worst, info = r, (len(N), L)
        if not N:
            new2 = Sys(ntyp, nu, um, max(nup, um), np_, nJ) if min(nu.values()) >= um else None
            if new2: worstflat = max(worstflat, qn(H, new2, st, True)/qn(G, old, sg, True))
        n += 1
    print("Lemma 4.5: max of LHS/((1+#N) L^s RHS) = %.3f" % worst, info, "; flat (N empty, same u^-): max ratio %.3f (must be <=1)" % worstflat)

def test46(trials, seed=11):
    """Lemma 4.6 (a), (b): R_j = <j>^{-a} on far modes; monomials with charge and momentum 0"""
    rng = random.Random(seed); wa = 0; wb = 0; n = 0
    while n < trials:
        modes = list(range(-6, 7)); rng.shuffle(modes)
        nd = rng.randint(3, 9); ns = rng.randint(0, 3); dyn = modes[:nd]; spec = modes[nd:nd+ns]
        a = rng.choice([0.5, 1, 3, 6]); de = rng.choice([1.0, .5, .1]); sg = 0.0
        for part in 'ab':
            typ = {j: ('c' if rng.random() < .3 else 'f') for j in dyn}
            c3 = 1e-26 if part == 'b' else 1.0
            Rj = {j: (1.0 if typ[j] == 'c' else c3*br(j)**(-a)) for j in dyn}
            CR = a; CL = 1.0
            for j in dyn:
                for jp in dyn:
                    for r in range(2, 13):
                        if br(jp) >= br(j)/r: CL = max(CL, Rj[jp]/(r**CR*Rj[j]))
            up = 1e-3; um = 1e-6
            u = {j: um*(up/um)**rng.random() for j in dyn}
            J = {j: 8*u[j]*(1+3*rng.random()) for j in dyn if typ[j] == 'c'}
            p = {i: 10**rng.uniform(-3, 0) for i in spec}
            old = Sys(typ, u, um, up, p, J)
            # F with (2.2)
            Fs = {}
            for _ in range(rng.randint(1, 6)):
                for _t in range(400):
                    m = rnd_mono(rng, typ, 6); k = dict(kappa(m, typ))
                    if sum(k.values()) == 0 and sum(x*y for x, y in k.items()) == 0: break
                else: continue
                Fs[m] = padd(Fs.get(m, {}), rnd_poly(rng, old.sp, 2, 10**rng.uniform(-6, 0)))
            if not Fs: continue
            nu = {j: Rj[j]*u[j] for j in dyn}
            if part == 'a':
                N = rng.sample(spec, rng.randint(0, len(spec)))
                ntyp = dict(typ)
                for i in N: ntyp[i] = 'f'; nu[i] = (0.25/len(N)/2)**(1/S)*p[i]/math.e**2*rng.random()
                nJ = dict(J)
                new = Sys(ntyp, nu, min(list(nu.values())+[um]), max(list(nu.values())+[up]), {i: p[i] for i in spec if i not in N}, nJ)
                H = convert(Fs, old, new, nJ)
                r = qn_h_flat(H, new, sg)/(CL**S*qn(Fs, old, sg+de)); wa = max(wa, r)
            else:
                ntyp = {j: 'c' for j in dyn}
                nJ = {j: (J[j] if typ[j] == 'c' else nu[j]*rng.uniform(8, 200)) for j in dyn}
                new = Sys(ntyp, nu, min(list(nu.values())+[um]), up, dict(p), nJ)
                H = convert(Fs, old, new, nJ, 3)
                r = qn(H, new, sg)/(CL**S*qn(Fs, old, sg+de)); wb = max(wb, r)
        n += 1
    print("Lemma 4.6: max of LHS/(C_L^s RHS): (a) %.3f  (b) %.3f   (statement: <= (C'/delta)^{C'})" % (wa, wb))

if __name__ == "__main__":
    print("c_s =", CS)
    test41(400); test43(1500); test45(1500); test46(1500)
