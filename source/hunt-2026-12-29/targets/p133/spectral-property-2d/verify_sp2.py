#!/usr/bin/env python3
"""
verify_sp2.py -- first program for SPECTRAL-PROPERTY-2D.md (ball arithmetic: python-flint / Arb).

Q = u_beta* is the ground state of  u'' + u'/r - u + u^3 = 0,  u'(0) = 0.  For a rational delta in [0,1) put
      Vt_i = (V_i - delta e^{-r})/(1-delta),     V_1 = 3 Q r Q',     V_2 = Q r Q'.
For a sector l write m = 2l+1 and let W, X be the regular solutions of
      W'' + (m/r) W' = Vt W,        W(0) = 1, W'(0) = 0        (r^l W solves the homogeneous equation in the sector l),
      X'' + (m/r) X' = Vt X - g,    X(0) = 0, X'(0) = 0        (r^l X solves the equation with right side f = r^l g).
The program proves, for delta = 1/20 (used in the proof of Theorem 1) and for delta = 0 (not needed there; it is printed for the
comparison with published values, Section 9):
  (Q)  the ground state value beta* = Q(0) lies in (M0, M0+1)/10^50 (shooting, Lemma 1), and the hypotheses of Lemma 2 hold;
  (A)  L_1, l = 0, f = Q:                W has exactly one zero in (0,oo); the bounded solution phi satisfies (phi,f) < 0;
  (B)  L_2, l = 0, f = Q_1 + (7/20) Q_2:  the same;
  (C)  L_1, l = 1, f = r Q:               the same (phi = O(1/r));
  (D)  L_2, l = 1:                        W > 0 on [0,oo) and W(oo) > 0;
  (E)  L_1, l = 2:                        W > 0 on [0,oo) and W(oo) > 0.
Here (phi,f) = int_0^oo phi f r dr.  By Section 5 of the text, (A)-(E) for delta = 1/20 imply the spectral property with
delta_0 = 1/20.  Everything printed as [x +/- e] is a ball which contains the exact value; a comparison of balls is True only if
it holds for all points of the balls.  Every check is counted (function check; no assert statement is used).  The last line is PASS or
FAIL, and the exit status is 0 only for PASS.  Version and running time are printed on stderr.
"""
import sys
import time
from flint import arb, fmpq, ctx

M0 = 220620086465074607478363406457894019661027452060219        # Q(0) in (M0, M0+1)/10^50
R = fmpq(24)                                                     # end of the numerical integration
DELTAS = (fmpq(1, 20), fmpq(0))


def source(x, y, z):
    """g = x Q + y Q_1 + z Q_2, written as (a, b, c) with g = a Q + b rQ' + c r^2 (Q-Q^3)."""
    return fmpq(x)+y+z, fmpq(y)+2*z, fmpq(z)


#            name   k  l   source of g             (potential V = k Q r Q';  f = r^l g;  None: only W is needed)
PROBLEMS = (("A", 3, 0, source(1, 0, 0)), ("B", 1, 0, source(0, 1, fmpq(7, 20))), ("C", 3, 1, source(1, 0, 0)),
            ("D", 1, 1, None), ("E", 3, 2, None))
TABLE = (1, 2, 3, 4, 6, 8, 12, 16, 24)                           # points where values are printed
CHECKS, FAILED = [], []                                          # the texts of all checks, and of the failed ones


def check(ok, text):
    """Register one certified statement."""
    print(f"   [{'ok' if ok else 'FAILED'}] {text}", flush=True)
    CHECKS.append(text)
    if not ok:
        FAILED.append(text)


def require(ok, text):
    """A hypothesis without which the program cannot continue."""
    if not ok:
        raise ArithmeticError(text)


# ---------------------------------------------------------------- power series arithmetic
def conv(a, b, n):
    """Coefficient n of the product of two power series."""
    s = a[0]*b[n]
    for i in range(1, n+1):
        s += a[i]*b[n-i]
    return s


def horner(c, t):
    s = arb(0)
    for a in reversed(c):
        s = s*t+a
    return s


def times_r(a, rho):
    """(rho+t) * a(t)."""
    return [rho*a[n]+(a[n-1] if n else 0) for n in range(len(a))]


def pm(x):
    """The ball [-x, x]."""
    return arb(0, x.upper())


class Step:
    """Power series on one step [rho, rho+h], with remainders from the bounds on the complex disc |z-rho| <= vr (Lemma 8)."""

    def __init__(self, rho, h, vr, N):
        self.rho, self.h, self.vr, self.N = arb(rho), arb(h), arb(vr), N
        self.first = (rho == 0)
        x = arb(h)/arb(vr)
        require(x < 1, "h < radius of the disc")
        self.g0 = (x**(N+1)/(1-x)).upper()                       # sum_{n>N} x^n
        self.g1 = (x**(N+1)*((N+1)-N*x)/(1-x)**2).upper()        # sum_{n>N} n x^n
        self.range = arb(0).union(arb(h))                        # the interval [0,h]

    def next_coefficient(self, y, F, n, m):
        """y_{n+2} from  (rho+t) y'' + m y' = (rho+t) F."""
        if self.first:
            return F[n]/((n+2)*(n+1+m))
        s = self.rho*F[n]-(n+1)*(n+m)*y[n+1]
        if n:
            s += F[n-1]
        return s/(self.rho*((n+1)*(n+2)))

    def end(self, y, M):
        """y, y' at rho+h, for |y| <= M on the disc."""
        c = y[:self.N+1]
        return (horner(c, self.h)+pm(M*self.g0), horner([n*c[n] for n in range(1, len(c))], self.h)+pm(M/self.h*self.g1))

    def ranges(self, y, M):
        """y, y' on the whole step."""
        c = y[:self.N+1]
        return (horner(c, self.range)+pm(M*self.g0),
                horner([n*c[n] for n in range(1, len(c))], self.range)+pm(M/self.h*self.g1))

    def integral(self, a, b, M):
        """int_0^h a(t) b(t) dt, for |a b| <= M on the disc."""
        c = [conv(a, b, n)/(n+1) for n in range(self.N+1)]
        return self.h*horner(c, self.h)+pm(M*self.h*self.g0)


def disc_bounds_Q(rho, vr, q, dq):
    """Lemma 8(a): bounds M >= |Q|, M1 >= |Q'| on the disc, or None if the radius vr is too large."""
    if rho == 0:
        kap = arb(1)
    elif 2*vr <= rho:
        kap = arb(rho/(rho-vr))
    else:
        return None
    v = arb(vr)
    a, b = q.abs_upper(), dq.abs_upper()
    m0 = a+v*kap*b
    if not v*v*kap*(1+4*m0*m0) <= fmpq(1, 2):
        return None
    M = (2*m0).upper()
    for _ in range(6):                                           # every iterate is again a bound
        M = (m0+v*v*kap*(M+M**3)).upper()
    return M, (kap*(b+v*(M+M**3))).upper(), kap


# ---------------------------------------------------------------- the ground state (Lemmas 1, 2)
def integrate_Q(beta, r_end, N, stop):
    """Integrates u_beta alone until stop(r, u, u') is True.  Returns r and whether u > 0 was certified on all of [0,r]."""
    r, q, dq, positive = fmpq(0), beta, arb(0), True
    while r < r_end:
        vr = fmpq(1, 2)
        while disc_bounds_Q(r, vr, q, dq) is None:
            vr = vr/2
        M, _, _ = disc_bounds_Q(r, vr, q, dq)
        h = vr/8
        st = Step(r, h, vr, N)
        a, sq, F = [q, dq], [], []
        for n in range(N-1):
            sq.append(conv(a, a, n))
            F.append(a[n]-conv(a, sq, n))
            a.append(st.next_coefficient(a, F, n, 1))
        if positive and not st.ranges(a, M)[0] > 0:
            positive = False
        q, dq = st.end(a, M)
        r = r+h
        if stop(r, q, dq):
            return r, positive, q, dq
    return None, positive, q, dq


def ground_state():
    print("(Q) ground state: u_beta solves u''+u'/r-u+u^3 = 0, u(0) = beta, u'(0) = 0;  H = u'^2/2-u^2/2+u^4/4")
    ctx.prec = 400
    lo, hi = arb(fmpq(M0, 10**50)), arb(fmpq(M0+1, 10**50))
    r, pos, q, dq = integrate_Q(lo, 72, 100, lambda r, q, dq: dq*dq/2-q*q/2+q**4/4 < 0)
    check(r is not None and pos, f"beta_- = M0/10^50:      u > 0 on [0,{r}] and H({r}) < 0:  H = {(dq*dq/2-q*q/2+q**4/4).str(5)}")
    r, pos, q, dq = integrate_Q(hi, 72, 100, lambda r, q, dq: q < 0)
    check(r is not None, f"beta_+ = (M0+1)/10^50:  u({r}) < 0:  u = {q.str(5)}")
    return lo.union(hi)


# ---------------------------------------------------------------- one sweep for all linear problems
def sweep(beta, delta, problems, N=56, N_first=170):
    """Integrates Q (for every beta in the ball) and W, X, int r^m W g, int r^m X g for all problems from 0 to R."""
    d, sources = arb(delta), {p[3] for p in problems if p[3]}
    r, q, dq = fmpq(0), beta, arb(0)
    S = {p[0]: dict(W=arb(1), dW=arb(0), X=arb(0), dX=arb(0), IW=arb(0), IX=arb(0), zeros=[]) for p in problems}
    q_positive, steps, table = True, 0, []
    while r < R:
        # ---- radius of the disc and bounds on it (Lemma 8)
        vr = fmpq(1, 8) if r == 0 else fmpq(1, 2)
        while True:
            B = disc_bounds_Q(r, vr, q, dq)
            if B is not None:
                MQ, MdQ, kap = B
                far = arb(r+vr)
                MS = far*MdQ                                      # |z Q'(z)|
                Mg = {(a, b, c): arb(abs(a))*MQ+arb(abs(b))*MS+arb(abs(c))*far**2*(MQ+MQ**3) for a, b, c in sources}
                MV = {k: ((k*MQ*MS+d*(-arb(r-vr)).exp())/(1-d)).upper() for k in (1, 3)}
                v = arb(vr)
                if all(v*v*kap**(2*l+1)*MV[k] <= fmpq(1, 2) for _, k, l, _ in problems):
                    break
            vr = vr/2
        h = vr/2 if r == 0 else min(vr/8, r.p//r.q+1-r)          # every integer is a grid point
        n_max = N_first if r == 0 else N
        st = Step(r, h, vr, n_max)
        rho = st.rho
        # ---- power series
        a, s, sq, F, e = [q, dq], [], [], [], [(-rho).exp()]
        V, gg = {1: [], 3: []}, {g: [] for g in sources}
        Y = {p[0]: ([S[p[0]]["W"], S[p[0]]["dW"]], [], [S[p[0]]["X"], S[p[0]]["dX"]], []) for p in problems}
        for n in range(n_max+1):
            s.append((rho*a[n+1]*(n+1)+n*a[n]))                   # s = r Q'
            sq.append(conv(a, a, n))
            F.append(a[n]-conv(a, sq, n))                         # F = Q - Q^3
            qs = conv(a, s, n)
            for k in V:
                V[k].append((k*qs-d*e[n])/(1-d))
            e.append(-e[n]/(n+1))
            r2F = rho*rho*F[n]+(2*rho*F[n-1] if n >= 1 else 0)+(F[n-2] if n >= 2 else 0)
            for g in sources:
                gg[g].append(g[0]*a[n]+g[1]*s[n]+g[2]*r2F)        # Q_1 = Q+s,  Q_2 = Q+2s+r^2(Q-Q^3)
            a.append(st.next_coefficient(a, F, n, 1))
            for name, k, l, g in problems:
                w, Fw, x, Fx = Y[name]
                Fw.append(conv(V[k], w, n))
                w.append(st.next_coefficient(w, Fw, n, 2*l+1))
                if g:
                    Fx.append(conv(V[k], x, n)-gg[g][n])
                    x.append(st.next_coefficient(x, Fx, n, 2*l+1))
        # ---- values at the end of the step, zeros, integrals
        if not st.ranges(a, MQ)[0] > 0:
            q_positive = False
        for name, k, l, g in problems:
            m, z = 2*l+1, S[name]
            w, _, x, _ = Y[name]
            mu = kap**m
            den = 1-v*v*mu*MV[k]
            MW = ((z["W"].abs_upper()+v*mu*z["dW"].abs_upper())/den).upper()
            U, dU = st.ranges(w, MW)
            W1, dW1 = st.end(w, MW)
            require((z["W"] > 0 or z["W"] < 0) and (W1 > 0 or W1 < 0), "sign of W at a grid point is not certified")
            if U.contains(0):                                     # otherwise no zero in this step
                require(not dU.contains(0), "W is not certified as monotone in a step where it may vanish")
                if (z["W"] > 0) != (W1 > 0):
                    z["zeros"].append((r, r+h))                    # W strictly monotone: exactly one zero
            z["W"], z["dW"] = W1, dW1
            if g:
                MX = ((z["X"].abs_upper()+v*mu*z["dX"].abs_upper()+v*v*mu*Mg[g])/den).upper()
                rg = gg[g][:n_max+1]
                for _ in range(m):
                    rg = times_r(rg, rho)
                Mrg = far**m*Mg[g]
                z["IW"] += st.integral(w, rg, MW*Mrg)
                z["IX"] += st.integral(x, rg, MX*Mrg)
                z["X"], z["dX"] = st.end(x, MX)
        q, dq = st.end(a, MQ)
        r, steps = r+h, steps+1
        if r in TABLE:
            table.append((r, q, dq, {name: (z["W"], z["X"]) for name, z in S.items()}))
    require(r == R, "the last grid point is R")
    return q, dq, q_positive, S, steps, table


# ---------------------------------------------------------------- the half line r >= R (Lemmas 2, 9)
def moment(j, c):
    """int_R^oo r^j e^{-c(r-R)} dr."""
    t, s = arb(1)/c, arb(0)
    for i in range(j+1):
        s += t*arb(R)**(j-i)
        t = t*(j-i)/c
    return s


def tail(z, k, l, g, q, delta):
    """Lemma 9 for one problem, z = values at R, q = Q(R).  Returns the limits Winf, Xinf (of rW', rX' if l = 0, of W, X if l >= 1), the
    integrals of r^m g W, r^m g X over (0,oo), whether it is certified that W has no zero in [R,oo), and a text."""
    d, Ra, m = arb(delta), arb(R), 2*l+1
    qR = q.abs_upper()                                            # |Q| <= qR e^{-(r-R)}, |r Q'| <= (r+1) qR e^{-(r-R)}   (Lemma 2)
    eR = (-Ra).exp()
    W, dW, X, dX = z["W"], z["dW"], z["X"], z["dX"]
    # eta >= int_R^oo r |Vt| dr,   eta1 >= int_R^oo r |Vt| log(r/R) dr
    eta = ((k*qR**2*(moment(2, 2)+moment(1, 2))+d*eR*moment(1, 1))/(1-d)).upper()
    eta1 = ((k*qR**2*(moment(3, 2)+moment(2, 2))+d*eR*moment(2, 1))/(1-d)/Ra).upper()
    # |g| <= qR e^{-(r-R)} sum_j G[j] r^j
    a, b, c = (abs(x) for x in g) if g else (fmpq(0),)*3
    G = (a+b, b, c)
    gam = (qR*sum(arb(x)*moment(j+1, 1) for j, x in enumerate(G))).upper()                       # int r |g|
    gam1 = (qR*sum(arb(x)*moment(j+2, 1) for j, x in enumerate(G))/Ra).upper()                   # int r |g| log(r/R)
    gamm = (qR*sum(arb(x)*moment(j+m, 1) for j, x in enumerate(G))).upper()                      # int r^m |g|
    if l == 0:
        require(eta1 < 1, "eta1 < 1")
        T, TX = Ra*dW, Ra*dX
        aW, aX = W.abs_upper(), X.abs_upper()
        bW = ((T.abs_upper()+aW*eta)/(1-eta1)).upper()
        bX = ((TX.abs_upper()+aX*eta+gam)/(1-eta1)).upper()
        errW, errX = aW*eta+bW*eta1, aX*eta+bX*eta1+gam
        no_zero = W*T > 0 and T.abs_lower() > errW.upper()
        text = f"W({R}) = {W.str(12)}, {R} W'({R}) = {T.str(12)}, |change of rW'| <= {errW.upper().str(3)}"
        return T+pm(errW), TX+pm(errX), z["IW"]+pm(aW*gam+bW*gam1), z["IX"]+pm(aX*gam+bX*gam1), no_zero, text
    two_l = 2*l
    require(eta < two_l, "eta < 2l")
    W8, X8 = W+Ra*dW/two_l, X+Ra*dX/two_l
    wst = ((W.abs_upper()+Ra*dW.abs_upper()/two_l)/(1-eta/two_l)).upper()
    xst = ((X.abs_upper()+Ra*dX.abs_upper()/two_l+gam/two_l)/(1-eta/two_l)).upper()
    errW, errX = (wst*eta/two_l).upper(), ((xst*eta+gam)/two_l).upper()
    no_zero = W*W8 > 0 and W.abs_lower() > errW and W8.abs_lower() > errW
    text = f"W({R}) = {W.str(12)}, W({R})+{R}W'({R})/{two_l} = {W8.str(12)}, error <= {errW.str(3)}"
    return W8+pm(errW), X8+pm(errX), z["IW"]+pm(wst*gamm), z["IX"]+pm(xst*gamm), no_zero, text


def tails_and_conclusion(q, S, delta):
    """The statements (A)-(E).  Returns c with phi = r^l (X + c W) for each problem with a source."""
    c_phi = {}
    for name, k, l, g in PROBLEMS:
        Winf, Xinf, IW, IX, no_zero, text = tail(S[name], k, l, g, q, delta)
        want, found = 1 if g else 0, S[name]["zeros"]
        label = "lim r W'" if l == 0 else "W(oo)"
        check(len(found) == want, f"({name}) W has exactly {want} zero(s) in (0,{R}]" + "".join(f", r0 in ({a}, {b})" for a, b in found))
        check(no_zero, f"({name}) no zero in [{R},oo): {text}")
        if g is None:
            check(Winf > 0, f"({name}) {label} = {Winf.str(12)} > 0")
            continue
        check(Winf < 0 or Winf > 0, f"({name}) {label} = {Winf.str(12)} is not 0")
        c = -Xinf/Winf                                            # phi = r^l (X + c W)
        K = IX+c*IW
        check(K < 0, f"({name}) (phi,f) = {K.str(12)} < 0      [phi = r^{l}(X + cW), c = {c.str(12)}]")
        c_phi[name] = c
    return c_phi


def print_table(table, c_phi):
    """Certified values; W belongs to the solution r^l W, phi = r^l (X + c W)."""
    print("   values:")
    for r, q, dq, val in table:
        print(f"   r = {str(r):3s} Q = {q.str(8)}, Q' = {dq.str(8)}")
        for name, k, l, g in PROBLEMS:
            W, X = val[name]
            phi = f", phi = {(arb(r)**l*(X+c_phi[name]*W)).str(8)}" if name in c_phi else ""
            print(f"           ({name}) W = {W.str(8)}{phi}")


def main():
    t0 = time.time()
    print(__doc__.split("\n")[1])
    print(f"Q(0) in (M0, M0+1)/10^50 with M0 = {M0};  R = {R}")
    beta = ground_state()
    for delta in DELTAS:
        ctx.prec = 300
        print(f"delta = {delta}   ({'used in the proof of Theorem 1' if delta == fmpq(1, 20) else 'not needed for Theorem 1'})")
        q, dq, positive, S, steps, table = sweep(beta, delta, PROBLEMS)
        qR = q.abs_upper()
        check(positive and q > 0 and dq < 0 and qR*qR*arb(R) <= fmpq(1, 2) and qR < 1,
              f"(Q) Q > 0 on [0,{R}], Q({R}) = {q.str(8)}, Q'({R}) = {dq.str(8)} < 0, {R} Q({R})^2 <= 1/2   ({steps} steps)")
        print_table(table, tails_and_conclusion(q, S, delta))
    print(f"{'PASS' if not FAILED else 'FAIL'}: {len(CHECKS)} checks, {len(FAILED)} failed")
    print(f"python {sys.version.split()[0]}, CPU {time.process_time():.1f} s, wall {time.time()-t0:.1f} s", file=sys.stderr)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
