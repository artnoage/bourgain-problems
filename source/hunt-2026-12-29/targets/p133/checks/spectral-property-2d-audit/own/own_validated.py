#!/usr/bin/env python3
"""own_validated.py -- the auditor's independent validated computation.

It shares no code and no method of enclosure with the programs under audit:
  * arithmetic: intervals [lo,hi]*2^-P with Python integers lo <= hi, outward rounding (no library);
  * independent variable t = log r; unknowns (as functions of t)
        r' = r,  E' = -rE (E = e^-r),  Q' = P (P = r dQ/dr),  P' = r^2 (Q-Q^3),
        U' = Z,  Z' = (l^2+S) U,   X' = Y,  Y' = (l^2+S) X - h,   S = r^2 Vt,  Vt = (k Q P - delta E)/(1-delta),
        A' = h U,  B' = h X,  h = r^(l+2) g,   g = a Q + b P + c r^2 (Q-Q^3);
    U = r^l W, X = r^l X_text; A = int r^m g W dr, B = int r^m g X_text dr, m = 2l+1;
  * start on [0,r0], r0 = 1/8: polynomial + sup-norm error, from the integral equation (contraction), not from Cauchy estimates;
  * step: a-priori box by Picard-Lindeloef on the real line (y0+[0,tau]F(B) in B), Taylor polynomial of degree N, Lagrange remainder:
    the Taylor coefficient of order N+1 evaluated on the box;
  * tail r >= R: Jost solution J (J -> 1 at infinity for l = 0) and the constancy of the Wronskian.
"""
import sys
import time

P = 340
ONE = 1 << P
M0 = 220620086465074607478363406457894019661027452060219


# ------------------------------------------------------------------ intervals
def rat(p, q=1):
    """interval containing p/q, q > 0"""
    return (p*ONE)//q, -((-p*ONE)//q)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def smul(n, a):
    return (n*a[0], n*a[1]) if n >= 0 else (n*a[1], n*a[0])


def sdiv(a, n):
    return a[0]//n, -((-a[1])//n)


def mul(a, b):
    p = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return min(p) >> P, -((-max(p)) >> P)


def inv(b):
    if b[0] > 0:
        return (ONE*ONE)//b[1], -((-ONE*ONE)//b[0])
    if b[1] < 0:
        x = inv((-b[1], -b[0]))
        return -x[1], -x[0]
    raise ArithmeticError("division by an interval containing 0")


def div(a, b):
    return mul(a, inv(b))


def hull(a, b):
    return min(a[0], b[0]), max(a[1], b[1])


def mag(a):
    """upper bound of |a| in units 2^-P"""
    return max(-a[0], a[1], 0)


def ball(e):
    return -e, e


def umul(x, y):
    """product of non-negative upper bounds, rounded up"""
    return -((-x*y) >> P)


def udiv(x, y):
    return -((-x*ONE)//y)


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def conv(a, b, n):
    """coefficient n of the product of two power series, one rounding only"""
    lo = hi = 0
    for i in range(max(0, n-len(b)+1), min(n, len(a)-1)+1):
        x0, x1 = a[i]
        y0, y1 = b[n-i]
        if x0 >= 0:
            if y0 >= 0:
                lo += x0*y0; hi += x1*y1
            elif y1 <= 0:
                lo += x1*y0; hi += x0*y1
            else:
                lo += x1*y0; hi += x1*y1
        elif x1 <= 0:
            if y0 >= 0:
                lo += x0*y1; hi += x1*y0
            elif y1 <= 0:
                lo += x1*y1; hi += x0*y0
            else:
                lo += x0*y1; hi += x0*y0
        else:
            if y0 >= 0:
                lo += x0*y1; hi += x1*y1
            elif y1 <= 0:
                lo += x1*y0; hi += x0*y0
            else:
                lo += min(x0*y1, x1*y0); hi += max(x0*y0, x1*y1)
    return lo >> P, -((-hi) >> P)


def show(a, d=14):
    """decimal interval, rounded outwards (printing only)"""
    s = 10**d
    lo, hi = (a[0]*s) >> P, -((-a[1]*s) >> P)
    f = lambda n: ("-" if n < 0 else "")+f"{abs(n)//s}.{abs(n)%s:0{d}d}"
    return f"[{f(lo)}, {f(hi)}]"


# ------------------------------------------------------------------ start on [0, r0]: polynomial + sup-norm error
class Model:
    """{ f on [0,r0] : |f(r) - sum c_n r^n| <= e }, c_n intervals, e integer bound (units 2^-P)"""

    def __init__(self, c, e, rp):
        self.c, self.e, self.rp = c, e, rp                      # rp[n] >= r0^n
        self.norm = sum(umul(mag(x), rp[n]) for n, x in enumerate(c))+1


def model_product(f, g, D):
    n_all = len(f.c)+len(g.c)-1
    full = [conv(f.c, g.c, n) for n in range(n_all)]
    tail = sum(umul(mag(full[n]), f.rp[n]) for n in range(D+1, n_all))
    return Model(full[:D+1], umul(f.norm, g.e)+umul(g.norm, f.e)+umul(f.e, g.e)+tail+3, f.rp), full


def start(beta, r0num, r0den, D, delta, problems):
    r0 = rat(r0num, r0den)
    rp = [ONE]
    for n in range(3*D+8):
        rp.append(umul(rp[-1], r0[1]))
    r02 = rp[2]
    # Q: exact Taylor coefficients (for every beta in the interval), then contraction for u = beta + int s log(r/s)(u-u^3)ds
    q = [beta, (0, 0)]
    sq = []
    F = []
    for n in range(D-1):
        sq.append(conv(q, q, n))
        F.append(sub(q[n], conv(q, sq, n)))
        q.append(sdiv(F[n], (n+2)**2))
    q = q[:D+1]
    qq = [conv(q, q, n) for n in range(2*D+1)]
    full = [sub(q[n] if n <= D else (0, 0), conv(q, qq, n)) for n in range(3*D+1)]          # p - p^3
    d0 = sum(-(-umul(mag(full[n]), rp[n+2])//(n+2)**2) for n in range(D-1, 3*D+1))+1
    d1 = sum(-(-umul(mag(full[n]), rp[n+2])//(n+2)) for n in range(D-1, 3*D+1))+1
    A = sum(umul(mag(x), rp[n]) for n, x in enumerate(q))+1
    eQ = 2*d0+1
    lip = ONE+3*umul(A+eQ, A+eQ)+3                                                             # |d/du (u-u^3)|
    if not 4*ONE >= 2*umul(r02, lip):                                                          # r0^2/4 * lip <= 1/2
        raise ArithmeticError("contraction at 0")
    Q = Model(q, eQ, rp)
    eP = d1+umul(umul(r02, lip), eQ)//2+2
    Pm = Model([smul(n, x) for n, x in enumerate(q)], eP, rp)
    # E = exp(-r)
    ec = [(ONE, ONE)]
    for n in range(1, D+1):
        ec.append(smul(-1, sdiv(ec[-1], n)))
    fact = 1
    for n in range(1, D+2):
        fact *= n
    Em = Model(ec, -(-rp[D+1]//fact)+1, rp)
    QP, _ = model_product(Q, Pm, D)
    dp, dq = delta
    # r^2 (Q-Q^3)
    eF = umul(lip, eQ)+1
    Gc = [(0, 0), (0, 0)]+full[:D-1]
    tailG = sum(umul(mag(full[n]), rp[n+2]) for n in range(D-1, 3*D+1))
    G = Model(Gc, umul(r02, eF)+tailG+2, rp)
    val = lambda M: add(_poly(M.c, r0), ball(M.e))
    out = {"r": r0, "E": val(Em), "Q": val(Q), "P": val(Pm)}
    states = {}
    for name, k, l, g in problems:
        m = 2*l+1
        V = Model([sdiv(sub(smul(dq*k, QP.c[n]), smul(dp, ec[n])), dq-dp) for n in range(D+1)],
                  -(-(dq*k*QP.e+dp*Em.e)//(dq-dp))+1, rp)
        st = {}
        gm = None
        if g:
            a, b, c, den = g
            gm = Model([sdiv(add(add(smul(a, q[n]), smul(b, Pm.c[n])), smul(c, Gc[n])), den) for n in range(D+1)],
                       -(-(a*Q.e+b*Pm.e+c*G.e)//den)+1, rp)
        for what in ("W", "X") if g else ("W",):
            y = [(ONE, ONE) if what == "W" else (0, 0), (0, 0)]
            for n in range(D-1):
                rhs = conv(V.c, y, n)
                if what == "X":
                    rhs = sub(rhs, gm.c[n])
                y.append(sdiv(rhs, (n+2)*(n+2+2*l)))
            y = y[:D+1]
            fy = [conv(V.c, y, n) for n in range(2*D+1)]
            if what == "X":
                fy = [sub(fy[n], gm.c[n]) if n <= D else fy[n] for n in range(2*D+1)]
            Ay = sum(umul(mag(x), rp[n]) for n, x in enumerate(y))+1
            eg = gm.e if what == "X" else 0
            d0 = sum(-(-umul(mag(fy[n]), rp[n+2])//((n+2)*(n+2+2*l))) for n in range(D-1, 2*D+1))+1
            d1 = sum(-(-umul(mag(fy[n]), rp[n+2])//(n+2+2*l)) for n in range(D-1, 2*D+1))+1
            pert = umul(V.e, Ay)+eg+1
            theta = -(-umul(r02, V.norm+V.e)//(4*(l+1)))+1
            if not theta < ONE:
                raise ArithmeticError("contraction at 0 (linear)")
            e0 = udiv(d0-(-umul(r02, pert)//(4*(l+1)))+1, ONE-theta)
            e1 = d1-(-umul(r02, pert+umul(V.norm+V.e, e0))//(2*l+2))+2
            Y = Model(y, e0, rp)
            Yd = Model([smul(n, x) for n, x in enumerate(y)], e1, rp)
            v, dv = val(Y), val(Yd)                                                            # y(r0), r0 y'(r0)
            rl = (ONE, ONE)
            for _ in range(l):
                rl = mul(rl, r0)
            nm = {"W": ("U", "Z", "A"), "X": ("X", "Y", "B")}[what]
            st[nm[0]], st[nm[1]] = mul(rl, v), mul(rl, add(smul(l, v), dv))
            if g:
                pr = [conv(gm.c, y, n) for n in range(2*D+1)]
                s = (0, 0)
                pw = rl
                for _ in range(l+1):
                    pw = mul(pw, r0)                                                          # r0^(m) ... exponent m = 2l+1
                # int_0^r0 r^m g y dr = sum pr_n r0^(n+m+1)/(n+m+1)
                pn = mul(pw, r0)
                for n in range(2*D+1):
                    s = add(s, sdiv(mul(pr[n], pn), n+m+1))
                    pn = mul(pn, r0)
                err = umul(umul(gm.e, Ay+e0)+umul(gm.norm, e0)+1, rp[m+1])+1
                st[nm[2]] = add(s, ball(-(-err//(m+1))+1))
        states[name] = st
    return out, states


def _poly(c, x):
    s = (0, 0)
    for a in reversed(c):
        s = add(mul(s, x), a)
    return s


# ------------------------------------------------------------------ Taylor coefficients in t = log r
def taylor(y, states, N, delta, problems):
    """normalised derivatives up to order N of all unknowns, for all initial states in the given intervals"""
    dp, dq = delta
    r, E, Q, Pp = [y["r"]], [y["E"]], [y["Q"]], [y["P"]]
    r2 = [mul(y["r"], y["r"])]
    rj = {}
    for l in {p[2] for p in problems if p[3]}:
        x = r2[0]
        for _ in range(l):
            x = mul(x, y["r"])
        rj[l] = [x]
    sq, F, G, QP = [], [], [], []
    S = {k: [] for k in {p[1] for p in problems}}
    v = {k: [] for k in S}
    T = {p[0]: {a: [b] for a, b in states[p[0]].items()} for p in problems}
    h = {p[0]: [] for p in problems if p[3]}
    gg = {p[0]: [] for p in problems if p[3]}
    for n in range(N):
        sq.append(conv(Q, Q, n))
        F.append(sub(Q[n], conv(Q, sq, n)))
        G.append(conv(r2, F, n))
        QP.append(conv(Q, Pp, n))
        rE = conv(r, E, n)
        for k in S:
            v[k].append(sdiv(sub(smul(dq*k, QP[n]), smul(dp, E[n])), dq-dp))
            S[k].append(conv(r2, v[k], n))
        for name, k, l, g in problems:
            t = T[name]
            U, Z = t["U"], t["Z"]
            if g:
                a, b, c, den = g
                gg[name].append(sdiv(add(add(smul(a, Q[n]), smul(b, Pp[n])), smul(c, G[n])), den))
                h[name].append(conv(rj[l], gg[name], n))
                X, Y = t["X"], t["Y"]
                t["A"].append(sdiv(conv(h[name], U, n), n+1))
                t["B"].append(sdiv(conv(h[name], X, n), n+1))
                yn = sub(add(smul(l*l, X[n]), conv(S[k], X, n)), h[name][n])
                X.append(sdiv(Y[n], n+1))
                Y.append(sdiv(yn, n+1))
            zn = add(smul(l*l, U[n]), conv(S[k], U, n))
            U.append(sdiv(Z[n], n+1))
            Z.append(sdiv(zn, n+1))
        Q.append(sdiv(Pp[n], n+1))
        Pp.append(sdiv(G[n], n+1))
        E.append(smul(-1, sdiv(rE, n+1)))
        r.append(sdiv(r[n], n+1))
        r2.append(sdiv(smul(2, r2[n]), n+1))
        for l in rj:
            rj[l].append(sdiv(smul(l+2, rj[l][n]), n+1))
    return {"r": r, "E": E, "Q": Q, "P": Pp}, T


def field(y, states, delta, problems):
    """the right-hand sides on a box"""
    c, T = taylor(y, states, 1, delta, problems)
    return {a: x[1] for a, x in c.items()}, {n: {a: x[1] for a, x in t.items()} for n, t in T.items()}


def box(y, states, tau, delta, problems):
    """a-priori enclosure on [0,tau] (Picard-Lindeloef), or None"""
    step = (0, tau[1])

    def image(b, bs):
        f, fs = field(b, bs, delta, problems)
        return ({a: add(y[a], mul(step, f[a])) for a in y},
                {n: {a: add(states[n][a], mul(step, fs[n][a])) for a in states[n]} for n in states})

    def blow(a):
        w = (a[1]-a[0])//8+(1 << (P//4))
        return a[0]-w, a[1]+w
    b, bs = image(y, states)
    b = {a: blow(hull(b[a], y[a])) for a in b}
    bs = {n: {a: blow(hull(bs[n][a], states[n][a])) for a in bs[n]} for n in bs}
    for _ in range(25):
        c, cs = image(b, bs)
        if all(inside(c[a], b[a]) for a in c) and all(inside(cs[n][a], bs[n][a]) for n in cs for a in cs[n]):
            for _ in range(3):                                                             # refinement: images of enclosures
                c, cs = image(c, cs)
            return c, cs
        b = {a: b[a] if inside(c[a], b[a]) else blow(hull(b[a], c[a])) for a in b}
        bs = {n: {a: bs[n][a] if inside(cs[n][a], bs[n][a]) else blow(hull(bs[n][a], cs[n][a])) for a in bs[n]} for n in bs}
    return None


def advance(y, states, tau, N, delta, problems):
    """tau: interval > 0.  Returns the state at tau and the box, or None"""
    bx = box(y, states, tau, delta, problems)
    if bx is None:
        return None
    b, bs = bx
    c, T = taylor(y, states, N, delta, problems)
    R, RT = taylor(b, bs, N+1, delta, problems)
    t1 = (ONE, ONE)
    for _ in range(N+1):
        t1 = mul(t1, tau)
    new = {a: add(_poly(c[a], tau), mul(R[a][N+1], t1)) for a in c}
    ns = {n: {a: add(_poly(T[n][a], tau), mul(RT[n][a][N+1], t1)) for a in T[n]} for n in T}
    return new, ns, b, bs


def log1p(x):
    """enclosure of log(1+x) for an interval 0 < x < 1/2 (alternating series)"""
    s, p = (0, 0), x
    n = 1
    while mag(p) > 4 and n < 2000:
        s = add(s, sdiv(p, n) if n % 2 else smul(-1, sdiv(p, n)))
        p = mul(p, x)
        n += 1
    return add(s, ball(mag(p)+2))


def step_size(r_up):
    """tau as a dyadic rational: about min(1/8, (1/16)/r) for r < 6, (1/8)/r beyond"""
    x = r_up/ONE                                                   # float is used only to PROPOSE a step; validity is checked in box()
    t = min(1/8, 1/(16*x)) if x < 6 else 1/(8*x)
    k = max(1, int(t*(1 << 20)))
    return rat(k, 1 << 20)


def sweep(beta, delta, problems, R_end, N, D, stop=None):
    y, states = start(beta, 1, 8, D, delta, problems)
    zeros = {p[0]: [] for p in problems}
    positive = y["Q"][0] > 0
    steps = 0
    # on [0,r0]: W has no zero and Q > 0 there (checked by crude bounds in start_signs)
    while True:
        rr = y["r"]
        tau = step_size(rr[1])
        last = False
        x = div(sub(rat(R_end), rr), rr)                         # R/r - 1
        if x[1] < 2*tau[1]:
            tau, last = log1p(x), True
        while True:
            res = advance(y, states, tau, N, delta, problems)
            if res is not None:
                break
            if last:
                last = False
            tau = sdiv(tau, 2)
        new, ns, b, bs = res
        positive = positive and b["Q"][0] > 0
        for name, k, l, g in problems:
            U0, U1, Ub, Zb = states[name]["U"], ns[name]["U"], bs[name]["U"], bs[name]["Z"]
            if Ub[0] > 0 or Ub[1] < 0:
                continue
            if not (Zb[0] > 0 or Zb[1] < 0):
                raise ArithmeticError("U not certified monotone where it may vanish")
            s0, s1 = (U0[0] > 0)-(U0[1] < 0), (U1[0] > 0)-(U1[1] < 0)
            if s0 == 0 or s1 == 0:
                raise ArithmeticError("sign at a grid point")
            if s0 != s1:
                zeros[name].append((y["r"], new["r"]))
        y, states, steps = new, ns, steps+1
        if stop and stop(y):
            return y, states, zeros, positive, steps, True
        if last:
            y["r"] = rat(R_end)
            return y, states, zeros, positive, steps, False


def start_signs(beta, delta, problems, D):
    """W > 0 and Q > 0 on [0,r0]: |W-1| <= theta/(1-theta), theta = sup|Vt| r0^2/4 (Neumann series), Q >= beta - r0^2/4 * sup|u-u^3|"""
    r0 = 1/8  # noqa: only for the reader
    q, st = {}, {}
    # crude bounds: |u| <= 2 beta on [0,r0] (contraction above), |rQ'| <= r0^2/2 * (2b+8b^3), b = 9/4
    b = rat(9, 4)[1]
    supF = 2*b+8*umul(b, umul(b, b))
    r02 = rat(1, 64)[1]
    okQ = beta[0]-umul(r02, supF)//4 > 0
    supP = umul(r02, supF)//2+1
    okW = True
    for name, k, l, g in problems:
        dp, dq = delta
        supV = (dq*k*umul(2*b, supP)+dp*ONE)//(dq-dp)+1
        theta = umul(r02, supV)//(4*(l+1))+1
        okW = okW and 2*theta < ONE                                 # |W-1| <= theta/(1-theta) < 1
    return okQ, okW


# ------------------------------------------------------------------ tail
def moment(R, j, c):
    """int_R^oo r^j e^{-c(r-R)} dr, integers"""
    s, t = 0, ONE
    # sum_{i=0}^j  j!/(j-i)! R^{j-i} / c^{i+1}
    fac = 1
    from fractions import Fraction as Fr
    tot = Fr(0)
    for i in range(j+1):
        tot += Fr(fac*R**(j-i), c**(i+1))
        fac *= (j-i)
    return tot


def up(fr):
    """Fraction -> integer upper bound in units 2^-P"""
    return -((-fr.numerator*ONE)//fr.denominator)


def tail(y, st, R, delta, prob):
    from fractions import Fraction as Fr
    name, k, l, g = prob
    dl = Fr(delta[0], delta[1])
    q = Fr(mag(y["Q"]), ONE)
    e = Fr(mag(y["E"]), ONE)
    # Lemma 2: |Q| <= q e^{-(r-R)}, |P| <= (r+1) q e^{-(r-R)};  E = e^{-R} e^{-(r-R)}
    eta = (k*q*q*(moment(R, 2, 2)+moment(R, 1, 2))+dl*e*moment(R, 1, 1))/(1-dl)               # int r|Vt|
    eta1 = (k*q*q*(moment(R, 3, 2)+moment(R, 2, 2))+dl*e*moment(R, 2, 1))/(1-dl)/R              # int r log(r/R)|Vt|, log x <= x
    if g:
        a, b, c, den = g
        G = (Fr(a+b, den), Fr(b, den), Fr(c, den))
    else:
        G = (Fr(0),)*3
    gam = lambda s: q*sum(x*moment(R, j+s, 1) for j, x in enumerate(G))                         # int r^s |g|
    U, Z = st["U"], st["Z"]
    if g:
        X, Y = st["X"], st["Y"]
    if l == 0:
        if not eta1 < 1:
            raise ArithmeticError("eta1")
        J = add((ONE, ONE), ball(up(eta1/(1-eta1))))                                       # J(R)
        rJ = ball(up(eta/(1-eta1)))                                                         # R J'(R)
        Winf = sub(mul(Z, J), mul(U, rJ))                                                  # lim r W' = R(W'J-WJ')(R)
        b = (Fr(mag(Z), ONE)+Fr(mag(U), ONE)*eta)/(1-eta1)
        err = Fr(mag(U), ONE)*eta+b*eta1                                                    # |rW'-T| on [R,oo)
        T = Z
        nozero = ((U[0] > 0 and T[0] > 0) or (U[1] < 0 and T[1] < 0)) and Fr(min(abs(T[0]), abs(T[1])), ONE) > err
        if not g:
            return Winf, None, nozero
        Xinf = add(sub(mul(Y, J), mul(X, rJ)), ball(up(gam(1)/(1-eta1))))
        bX = (Fr(mag(Y), ONE)+Fr(mag(X), ONE)*eta+gam(1))/(1-eta1)
        A = add(st["A"], ball(up(Fr(mag(U), ONE)*gam(1)+b*gam(2)/R)))
        B = add(st["B"], ball(up(Fr(mag(X), ONE)*gam(1)+bX*gam(2)/R)))
        c = smul(-1, div(Xinf, Winf))
        return Winf, (c, add(B, mul(c, A))), nozero
    # l >= 1: W = r^-l U, R W'(R) = R^-l (Z - l U);  W(r) = W(R) + (R W'(R)/2l)(1-(R/r)^2l) + int (1-(s/r)^2l)/(2l) s (Vt W - g) ds
    Rl = Fr(1, R**l)
    two = 2*l
    W, dW = sdiv(U, R**l), sdiv(sub(Z, smul(l, U)), R**l)
    ws = Fr(mag(W), ONE)+Fr(mag(dW), ONE)/two
    if not eta < two:
        raise ArithmeticError("eta < 2l")
    ys = ws/(1-eta/two)
    err = ys*eta/two
    Slim = add(W, sdiv(dW, two))
    Winf = add(Slim, ball(up(err)))
    same = (W[0] > 0 and Slim[0] > 0) or (W[1] < 0 and Slim[1] < 0)
    nozero = same and Fr(min(abs(W[0]), abs(W[1])), ONE) > err and Fr(min(abs(Slim[0]), abs(Slim[1])), ONE) > err
    if not g:
        return Winf, None, nozero
    Xv, dX = sdiv(X, R**l), sdiv(sub(Y, smul(l, X)), R**l)
    xs = (Fr(mag(Xv), ONE)+Fr(mag(dX), ONE)/two+gam(1)/two)/(1-eta/two)
    Xinf = add(add(Xv, sdiv(dX, two)), ball(up((xs*eta+gam(1))/two)))
    A = add(st["A"], ball(up(ys*gam(2*l+1))))
    B = add(st["B"], ball(up(xs*gam(2*l+1))))
    c = smul(-1, div(Xinf, Winf))
    return Winf, (c, add(B, mul(c, A))), nozero


PROBLEMS = (("A", 3, 0, (1, 0, 0, 1)), ("B", 1, 0, (27, 34, 7, 20)), ("C", 3, 1, (1, 0, 0, 1)), ("D", 1, 1, None), ("E", 3, 2, None))


def main():
    t0 = time.time()
    lo, hi = rat(M0, 10**50), rat(M0+1, 10**50)
    ok = True
    # shooting: hypotheses (b), (c) of Lemma 1
    H = lambda y: (lambda q, p, r: sub(add(smul(2, mul(p, p)), mul(mul(r, r), mul(mul(q, q), mul(q, q)))), smul(2, mul(mul(r, r), mul(q, q)))))(y["Q"], y["P"], y["r"])
    if "--noshoot" not in sys.argv:
        y, _, _, pos, n, hit = sweep(lo, (0, 1), (), 72, 60, 90, stop=lambda y: H(y)[1] < 0)
        print(f"beta_-: u > 0 up to r = {show(y['r'],6)}: {pos}, H < 0 there: {hit}   ({n} steps)", flush=True)
        ok = ok and pos and hit
        y, _, _, pos, n, hit = sweep(hi, (0, 1), (), 72, 60, 90, stop=lambda y: y["Q"][1] < 0)
        print(f"beta_+: u < 0 at r = {show(y['r'],6)}: {hit}   ({n} steps)", flush=True)
        ok = ok and hit
    beta = hull(lo, hi)
    for delta in ((1, 20), (0, 1), (261, 5120)):
        R = 24
        print(f"delta = {delta[0]}/{delta[1]}")
        ss = start_signs(beta, delta, PROBLEMS, 80)
        y, st, zeros, pos, n, _ = sweep(beta, delta, PROBLEMS, R, 44, 80)
        q = y["Q"]
        good = pos and ss == (True, True) and q[0] > 0 and y["P"][1] < 0 and q[1] < ONE and 2*R*mul(q, q)[1] <= ONE
        ok = ok and good
        print(f"  Q > 0 on [0,{R}], Q({R}) = {show(q,24)}, R Q'(R) = {show(y['P'],24)}, hypotheses of Lemma 2: {good}   ({n} steps)")
        for p in PROBLEMS:
            name, k, l, g = p
            Winf, res, nozero = tail(y, st[name], R, delta, p)
            want = 1 if g else 0
            nz = zeros[name]
            this = len(nz) == want and nozero and (Winf[0] > 0 if not g else (Winf[1] < 0 or Winf[0] > 0))
            Rl = R**l
            line = f"  ({name}) zeros in (0,{R}]: {len(nz)}" + "".join(f" in ({show(a,4)}, {show(b,4)})" for a, b in nz)
            line += f"; none beyond: {nozero}; W({R}) = {show(sdiv(st[name]['U'], Rl),16)}; W_inf = {show(Winf,14)}"
            if g:
                c, K = res
                this = this and K[1] < 0
                line += f"; c = {show(c,12)}; (phi,f) = {show(K,12)}"
            print(line, "OK" if this else "NOT CERTIFIED", flush=True)
            ok = ok and this
    print("ALL CERTIFIED" if ok else "SOMETHING IS NOT CERTIFIED", f"  ({time.time()-t0:.0f} s)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
