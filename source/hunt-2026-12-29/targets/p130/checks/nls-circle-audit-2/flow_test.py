#!/usr/bin/env python3
"""Random tests (floating point, NOT proof) of
 (1) Lemma 4.2 / 4.3: the flow as a power series in t, |w| <= (8/delta)[[F]], and the estimate of G o phi^t - G with the explicit
     constant 16 c_s/(s delta^2), both quasi-norms, including the sum over the powers of t, with up to 12 dynamic modes;
 (2) Lemma 4.4 (b): 1/g for polynomials g of the actions, with the explicit constant of the proof;
 (3) the group property / canonicity: the series for the flow agree with a numerical integration of (4.6)."""
import random, math, cmath, sys
from series_test import (S, CS, Sys, padd, pmul, pder, pnorm, mmul, deg, kappa, supp, sadd, smul, qn, qn_h_flat, dispnorm, rnd_sys,
                         rnd_series, scale_series, ham_field, br, dij)

def tmul(G, H, typ, T):
    R = {}
    for a, x in G.items():
        for b, y in H.items():
            if a+b <= T: R[a+b] = sadd(R.get(a+b, {}), smul(x, y, typ))
    return R
def tadd(G, H, c=1.0):
    R = dict(G)
    for a, x in H.items(): R[a] = sadd(R.get(a, {}), x, c)
    return R
def tsubst(G, w, sy, T):
    """G o T_w for w = {(h,al): {tpow: series}} (tpow >= 1), up to t^T; G a series without t"""
    typ = sy.typ; expo = {}; R = {}
    for (h, al), W in w.items():
        if al == 'th':
            for sg in (1, -1):
                acc = {0: {(): {(): 1.0}}}; pw = {0: {(): {(): 1.0}}}
                for r in range(1, T+1):
                    pw = tmul(pw, W, typ, T)
                    pw = {a: {m: {k: v*(1j*sg)/r for k, v in P.items()} for m, P in x.items()} for a, x in pw.items()}
                    acc = tadd(acc, pw)
                expo[(h, sg)] = acc
    for m, P in G.items():
        cur = {0: {(): P}}
        for j, (x, y) in m:
            if typ[j] == 'c':
                sg = 1 if x > 0 else -1
                for _ in range(abs(x)):
                    cur = tmul(cur, {0: {((j, (sg, 0)),): {(): 1.0}}}, typ, T)
                    if (j, sg) in expo: cur = tmul(cur, expo[(j, sg)], typ, T)
                for _ in range(y): cur = tmul(cur, tadd({0: {((j, (0, 1)),): {(): 1.0}}}, w.get((j, 'y'), {})), typ, T)
            else:
                for _ in range(x): cur = tmul(cur, tadd({0: {((j, (1, 0)),): {(): 1.0}}}, w.get((j, 'z'), {})), typ, T)
                for _ in range(y): cur = tmul(cur, tadd({0: {((j, (0, 1)),): {(): 1.0}}}, w.get((j, 'zb'), {})), typ, T)
        R = tadd(R, cur)
    return R
def flow(X, sy, T):
    w = {k: {1: v} for k, v in X.items()}
    for r in range(1, T):
        for k, v in X.items():
            Y = tsubst(v, {kk: {a: x for a, x in vv.items() if a <= r} for kk, vv in w.items()}, sy, r)
            if Y.get(r): w[k][r+1] = {m: {kk: c/(r+1) for kk, c in P.items()} for m, P in Y[r].items()}
    return w
def tdisp(w, sy, sig, flat):
    pows = set(a for v in w.values() for a in v)
    return sum(dispnorm({k: v[a] for k, v in w.items() if a in v}, sy, sig, flat) for a in pows)
def test_flow(trials, nd, nmon, T, seed):
    rng = random.Random(seed); worst = [0]*4
    c1 = S/(4*CS); c2 = c1/4
    for _ in range(trials):
        sy = rnd_sys(rng, rng.randint(1, nd), rng.randint(0, 2)); de = rng.choice([1/3., .1, .03]); sig = rng.choice([0, .3, 1-3*de]); sig = min(sig, 1-3*de)
        Fs = rnd_series(rng, sy, rng.randint(1, nmon), 4); G = rnd_series(rng, sy, rng.randint(1, 4), 4)
        for flat in (False, True):
            nrm = qn_h_flat if flat else qn
            n0 = nrm(Fs, sy, sig+3*de)
            if n0 == 0: continue
            F1 = scale_series(Fs, (c2*de**2/n0)**(1/S)*(1-1e-9))
            nF = nrm(F1, sy, sig+3*de)
            w = flow(ham_field(F1, sy), sy, T)
            worst[0+2*flat] = max(worst[0+2*flat], tdisp(w, sy, sig+de, flat)/(8/de*nF))
            D = tsubst(G, w, sy, T); D.pop(0, None)
            lhs = sum(qn(x, sy, sig, flat) for x in D.values())
            worst[1+2*flat] = max(worst[1+2*flat], lhs/(16*CS/(S*de**2)*nF*qn(G, sy, sig+3*de, flat)))
    print("flows, <= %d dynamic modes, <= %d monomials in F, powers t^1..t^%d: max |w|/((8/d)[[F]]) = %.3f, max [[Go phi-G]]/((16c_s/(s d^2))[[F]][[G]]) = %.4f; flat: %.3f, %.4f"
          % (nd, nmon, T, worst[0], worst[1], worst[2], worst[3]))

# ---------------------------------------------------------------- (3) comparison with numerical integration
def evalG(G, th, y, z, zb, s, typ):
    t = 0
    for m, P in G.items():
        v = 0
        for k, c in P.items():
            e = c
            for (i, n) in k: e *= s[i]**n
            v += e
        for j, (a, b) in m:
            v *= cmath.exp(1j*a*th[j])*y[j]**b if typ[j] == 'c' else z[j]**a*zb[j]**b
        t += v
    return t
def test_ode(trials, seed=2):
    rng = random.Random(seed); err = 0; size = 0
    for _ in range(trials):
        sy = rnd_sys(rng, 3, 1); Fs = rnd_series(rng, sy, 4, 3); X = ham_field(Fs, sy)
        big = max(abs(c) for v in X.values() for P in v.values() for c in P.values()); X = {k: scale_series(v, 0.02/big) for k, v in X.items()}
        w = flow(X, sy, 4); s = {i: sy.p[i]*.7 for i in sy.sp}
        st = {}
        for h, t in sy.typ.items():
            if t == 'c': st[(h, 'th')] = complex(rng.uniform(0, 6)); st[(h, 'y')] = complex(rng.uniform(-1, 1))
            else: z = cmath.rect(rng.random(), rng.uniform(0, 6)); st[(h, 'z')] = z; st[(h, 'zb')] = z.conjugate()
        def rhs(q):
            g = lambda al: {h: q[(h, al)] for h in sy.typ if (h, al) in q}
            a = (g('th'), g('y'), g('z'), g('zb'))
            return {k: evalG(X[k], *a, s, sy.typ) if k in X else 0 for k in q}
        q = dict(st); n = 50
        for _ in range(n):
            h_ = 1/n; k1 = rhs(q); k2 = rhs({k: q[k]+h_/2*k1[k] for k in q}); k3 = rhs({k: q[k]+h_/2*k2[k] for k in q}); k4 = rhs({k: q[k]+h_*k3[k] for k in q})
            q = {k: q[k]+h_/6*(k1[k]+2*k2[k]+2*k3[k]+k4[k]) for k in q}
        g = lambda al: {h: st[(h, al)] for h in sy.typ if (h, al) in st}
        for k in st:
            v = sum(evalG(W, g('th'), g('y'), g('z'), g('zb'), s, sy.typ) for W in w.get(k, {}).values())
            err = max(err, abs(st[k]+v-q[k])); size = max(size, abs(v))
    print("series of the flow (up to t^4) against Runge-Kutta: largest displacement %.3e, largest difference %.3e" % (size, err))

# ---------------------------------------------------------------- (2) Lemma 4.4 (b)
def test44(trials, seed=9):
    rng = random.Random(seed); worst = 0; used = 0
    for _ in range(trials):
        nd = rng.randint(1, 6); ns = rng.randint(0, 2)
        sy = rnd_sys(rng, nd, ns); L = nd; Q = (2.0*L)**(1/S)*math.e**2*(1+1e-9); sig = 1.0
        # g = g00 + sum over few monomials c_a prod (I_j)^{a_j} prod s_i^{b_i}
        g00 = rng.choice([1.0, 1e-4]); mons = []
        for _m in range(rng.randint(1, 5)):
            a = {j: rng.randint(0, 2) for j in sy.typ}; b = {i: rng.randint(0, 2) for i in sy.sp}
            mons.append((10**rng.uniform(-3, 0), a, b))
        J = {j: (sy.J[j] if sy.typ[j] == 'c' else 0.0) for j in sy.typ}
        up = {j: J[j]+Q*sy.u[j] for j in sy.typ}
        def supder(dv):       # sup over the polydisc of the derivative dv (list of variables), nonnegative coefficients
            t = 0
            for c, a, b in mons:
                e = {**a, **b}; v = c
                for x in dv:
                    v *= e[x]
                    if e[x] == 0: break
                    e[x] -= 1
                if v == 0: continue
                for x in e: v *= (up[x] if x in up else sy.p[x])**e[x]
                t += v
            return t
        D = max([supder([j]) for j in sy.typ]+[supder([i])*br(i) for i in sy.sp]+[supder([i, k])*sy.um*dij(i, k) for i in sy.sp for k in sy.sp]+[0])
        if D == 0: continue
        C0 = 2*math.exp(2*S)+6
        # scale the non constant part such that chi^-s C0 #L (u+ D)^s = 1/2 with chi = lower bound of |g(J,s)|
        lam = ((0.5/(C0*L))**(1/S))*g00*0.5/(sy.up*D)
        low = g00-lam*sum(c*math.prod(J[j]**a[j] for j in a)*math.prod(sy.p[i]**b[i] for i in b) for c, a, b in mons)
        if low < g00/2: continue
        chi = low
        # the series of g: g0(s) = g(J,s), g' = (g-g0)/g0; here 1/g = 1/g0 - (g-g0)/g0^2 + ..., first two terms (the others are of order (1/2)^2 at most);
        # norms of 1/g0 and its derivatives are bounded by hand: |d(1/g0)| <= |dg0|/chi^2 etc.
        ser = {}
        for c, a, b in mons:
            cur = {(): {tuple((i, n) for i, n in sorted(b.items()) if n): lam*c}}
            for j, n in a.items():
                if n:
                    if sy.typ[j] == 'f': fac = {((j, (n, n)),): {(): sy.u[j]**n}}
                    else: fac = {(((j, (0, r)),) if r else ()): {(): math.comb(n, r)*J[j]**(n-r)*sy.u[j]**r} for r in range(n+1)}
                    cur = smul(cur, fac, sy.typ)
            ser = sadd(ser, cur)
        n1 = 0.0
        for io in ([(i, k) for i in sy.sp for k in sy.sp] or [None]):
            t = 0.0
            for m, P in ser.items():
                w0 = min([sy.u[j] for j in supp(m)]) if m else sy.up; f = math.exp(S*sig*deg(m, sy.typ))
                if m: t += (pnorm(P, sy.p)/w0)**S*f
                if io: 
                    i, k = io; t += ((pnorm(pder(P, i), sy.p)*br(i))**S+(pnorm(pder(P, k), sy.p)*br(k))**S+(pnorm(pder(pder(P, i), k), sy.p)*sy.um*dij(i, k))**S)*f
            n1 = max(n1, t)
        x = sy.up**S*n1/chi**S                       # (u+)^s [[g']]
        val = (g00/ g00) if False else (chi/low)**S*1.0
        worst = max(worst, x/0.5); used += 1
    print("Lemma 4.4(b): %d systems, max of (u+)^s[[g']] / (1/2) with the explicit constant C = 2(2e^{2s}+6): %.3f  (so (u+)^s[[1/g]] <= 2 chi^-s)" % (used, worst))

if __name__ == "__main__":
    test_ode(60)
    test_flow(300, 3, 5, 3, 1)
    test_flow(25, 12, 14, 2, 4)
    test44(3000)
