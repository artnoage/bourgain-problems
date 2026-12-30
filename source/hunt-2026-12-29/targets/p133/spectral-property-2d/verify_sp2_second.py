#!/usr/bin/env python3
"""
verify_sp2_second.py -- second program for SPECTRAL-PROPERTY-2D.md (pure Python integers and fractions).
No numerical library and no floating point is used.  The method differs from verify_sp2.py: no linear differential equation is solved rigorously and no
zeros are counted.  Instead the program constructs EXPLICIT piecewise polynomial functions and checks pointwise inequalities.

Notation: delta = 1/20+1/1024 = A_/B_,  B = B_-A_,  Vt_i = (V_i - delta e^{-r})/(1-delta),  so B Vt_i = B_ V_i - A_ e^{-r};
sector l, m = 2l+1.  One step is r = h (s+tau), 0 <= tau <= 1, h = 2^-j, s >= 0 an integer.  A polynomial with integer
coefficients c_n stands for 2^-F sum c_n tau^n.  All error bounds are integers in units of 2^-F, rounded up.

Checked (Section 7 of the text):
  (Q')  beta* = Q(0) in (M0, M0+1)/10^50 (shooting);  polynomials P with |Q-P| <= mu, |dQ/dtau - P'| <= mu1 on each step (Lemma 10);
  (A'),(B'),(C')  a point r0, a positive supersolution y_1 on [0,r0], a positive supersolution y_2 on [r0,oo), i.e.
        y'' + (m/r) y' <= Vt y,   and an explicit C^1 function phi = r^l chi with  L phi = f + e,  (phi, f+e) <= -kap < 0 and
        int e^2 e^r r dr <= kap/1024;
  (D'),(E')  a positive supersolution y on [0,oo).
By Section 7 these facts imply the theorem with delta_0 = 1/20.
Every check is counted (function check; no assert statement is used).  The last line is PASS or FAIL, and the exit status is 0 only for
PASS.  Version and running time are printed on stderr.
"""
import sys
import time
from fractions import Fraction as Fr

M0 = 220620086465074607478363406457894019661027452060219        # Q(0) in (M0, M0+1)/10^50
F = 320
ONE = 1 << F
K = 80                                      # degree of the polynomials for Q
KL = 48                                     # degree of the polynomials y, chi
KG = 64                                     # degree of the polynomials for the potentials
GRID = ((2, 4), (10**9, 3))                 # h = 2^-4 for r <= 2, then h = 2^-3
R = 24
A_, B_ = 261, 5120                          # delta = A_/B_ = 1/20 + 1/1024
B = B_-A_
#            name  k  l  g     r0            f = r^l g;   gA = Q,   gB = 27 Q + 34 rQ' + 7 r^2 (Q-Q^3) = 20 (Q_1 + (7/20) Q_2)
PROBLEMS = (("A'", 3, 0, "gA", Fr(5, 4)), ("B'", 1, 0, "gB", Fr(17, 8)), ("C'", 3, 1, "gA", Fr(2)),
            ("D'", 1, 1, None, None), ("E'", 3, 2, None, None))
CHECKS, FAILED = [], []                     # the texts of all checks, and of the failed ones


def check(ok, text):
    print(f"   [{'ok' if ok else 'FAILED'}] {text}", flush=True)
    CHECKS.append(text)
    if not ok:
        FAILED.append(text)


def require(ok, text):
    """A hypothesis without which the program cannot continue."""
    if not ok:
        raise ArithmeticError(text)


def ceil_div(a, b):
    return -((-a)//b)


def dec(x, digits=6):
    """A fraction as a decimal string (truncated; for printing only)."""
    x = Fr(x)
    if x == 0:
        return "0"
    sign, x, e = ("-" if x < 0 else ""), abs(x), 0
    while x < 1:
        x, e = x*10, e-1
    while x >= 10:
        x, e = x/10, e+1
    n = int(x*10**digits)
    return f"{sign}{n//10**digits}.{n%10**digits:0{digits}d}e{e:+d}"


# ---------------------------------------------------------------- polynomials with integer coefficients
def product(x, y):
    z = [0]*(len(x)+len(y)-1)
    for i, xi in enumerate(x):
        if xi:
            for k, yk in enumerate(y):
                z[i+k] += xi*yk
    return z


def times_r(c, s):
    """(s+tau) c(tau)."""
    return [s*x+y for x, y in zip(c+[0], [0]+c)]


def add(x, y):
    n = max(len(x), len(y))
    return [a+b for a, b in zip(x+[0]*(n-len(x)), y+[0]*(n-len(y)))]


def norm(c):
    """>= max |c(tau)| on [0,1]."""
    return sum(abs(x) for x in c)


def lower(c):
    """<= min c(tau) on [0,1]:  c(tau) >= c_0 + tau (c_1 - sum_{n>=2} |c_n|)."""
    return c[0]+min(0, c[1]-norm(c[2:]))


def reduce(c, bits, degree):
    """c has unit 2^-(F+bits); returns a polynomial with unit 2^-F and a bound for the error on [0,1]."""
    return [x >> bits for x in c[:degree+1]], degree+1+sum(ceil_div(abs(x), 1 << bits) for x in c[degree+1:])


# ---------------------------------------------------------------- the function Q (Lemma 10)
def q_steps(m, width, end):
    """Steps for all beta in [m/10^50, (m+width)/10^50] up to r = end.  Yields s, j, coefficients c of P, mu, mu1 (bounds of
    |v-P|, |v'-P'| on the step, v(tau) = u(h(s+tau))) and the data (value, error), (derivative, error) at tau = 1."""
    c0, e0 = m*ONE//10**50, ceil_div(width*ONE, 10**50)+1
    c1 = e1 = s = 0
    j = GRID[0][1]
    for stop, level in GRID:
        while j > level:
            require(s % 2 == 0, "change of the step at an even s")
            s, j, c1, e1 = s//2, j-1, 2*c1, 2*e1
        while s < min(stop, end) << j:
            S = 1 << (2*F+2*j)
            c, sq, g = [c0, c1], [], []
            for n in range(K-1):                                  # rounded Taylor coefficients (any integers are allowed)
                sq.append(sum(c[i]*c[n-i] for i in range(n+1)))
                g.append((c[n] << 2*F)-sum(c[i]*sq[n-i] for i in range(n+1)))
                if s == 0:
                    c.append(g[n]//(S*(n+2)**2))
                else:
                    c.append((s*g[n]+(g[n-1] if n else 0)-(n+1)**2*S*c[n+1])//(S*s*(n+1)*(n+2)))
            g = add([x << 2*F for x in c], [-x for x in product(product(c, c), c)])          # P-P^3, unit 2^-3F
            defect = add([S*x for x in ode_left(c, s, 1)], [-x for x in times_r(g, s)])       # unit 2^-(3F+2j)
            require(s > 0 or (defect[0] == 0 and e1 == 0), "defect at r = 0")
            d = ceil_div(norm(defect), S*max(s, 1))
            A, eta = norm(c), ONE >> 20
            L = ceil_div(max(ONE*ONE, 3*(A+eta)**2-ONE*ONE), 1 << (F+2*j))
            require(L < 2*ONE, "L < 2")
            mu = ceil_div((2*e0+2*e1+d)*ONE, 2*ONE-L)
            require(e0 < eta and mu < eta, "mu < eta")
            G = ceil_div(L*mu, ONE)+d
            mu1 = e1+G
            c0, c1 = sum(c), sum(n*x for n, x in enumerate(c))
            e0, e1 = e0+e1+ceil_div(G, 2), ceil_div(s*e1, s+1)+G
            yield s, j, c, mu, mu1, (c0, e0), (c1 << j, e1 << j)
            s += 1


def ode_left(c, s, m):
    """(s+tau) c'' + m c'."""
    c = c+[0, 0]
    return [s*(n+2)*(n+1)*c[n+2]+(n+1)*(n+m)*c[n+1] for n in range(len(c)-2)]


def ground_state():
    print("(Q') u_beta solves u''+u'/r-u+u^3 = 0, u(0) = beta, u'(0) = 0;  H = u'^2/2-u^2/2+u^4/4")
    done = positive = False
    positive = True
    for s, j, c, mu, _, (u, eu), (v, ev) in q_steps(M0, 0, 72):
        positive = positive and lower(c) > mu
        # H < 0 iff 2 u'^2 + u^4 < 2 u^2
        if u > eu and 2*(abs(v)+ev)**2*ONE**2+(u+eu)**4 < 2*(u-eu)**2*ONE**2:
            done = True
            break
    check(done and positive, f"beta_- = M0/10^50:      u > 0 on [0,{Fr(s+1, 1 << j)}] and H < 0 at r = {Fr(s+1, 1 << j)}")
    done = False
    for s, j, c, mu, _, (u, eu), _ in q_steps(M0+1, 0, 72):
        if u < -eu:
            done = True
            break
    check(done, f"beta_+ = (M0+1)/10^50:  u < 0 at r = {Fr(s+1, 1 << j)}")


def tables():
    """For every step on [0,R]: integer polynomials G[k] = B Vt (k = 1, 3), gA, gB with error bounds; valid for all beta."""
    out, positive = [], True
    E, eE = ONE, 0                                                # e^{-r} at the left end of the step, with error
    for s, j, c, mu, mu1, (u, eu), (v, ev) in q_steps(M0, 1, R):
        positive = positive and lower(c) > mu
        # e^{-r} = e^{-hs} e^{-h tau}
        ex = [E]
        for n in range(1, KG+1):
            ex.append(-(ex[-1]//(n << j)))
        fact = 1
        for n in range(1, KG+2):
            fact *= n
        err_e = eE+2*(KG+1)+ceil_div(E+eE, fact << j*(KG+1))
        S = [s*(n+1)*(c[n+1] if n+1 < len(c) else 0)+n*c[n] for n in range(len(c))]           # (s+tau)P' ~ r Q'
        eS = (s+1)*mu1
        A = norm(c)
        PS = product(c, S)
        ePS = ceil_div((A+mu)*eS+norm(S)*mu, ONE)                 # |Q rQ' - P S|
        G = {}
        for k in (1, 3):
            poly, err = reduce(add([B_*k*x for x in PS], [(-A_*x) << F for x in ex]), F, KG)
            G[k] = (poly, err+B_*k*ePS+A_*err_e)
        cub = add([x << 2*F for x in c], [-x for x in product(product(c, c), c)])               # P-P^3, unit 2^-3F
        big = add([(27*x+34*y) << (2*F+2*j) for x, y in zip(c, S)], [7*x for x in times_r(times_r(cub, s), s)])
        poly, err = reduce(big, 2*F+2*j, KG)
        e_cub = ceil_div(mu*(ONE*ONE+3*(A+mu)**2), ONE*ONE)
        G["gB"] = (poly, err+27*mu+34*eS+ceil_div(7*(s+1)**2*e_cub, 1 << 2*j))
        G["gA"] = (c, mu)
        out.append((s, j, G))
        E, eE = sum(ex), err_e
    q = Fr(abs(u)+eu, ONE)
    check(positive and u > eu and v < -ev and q < 1 and R*q*q <= Fr(1, 2),
          f"Q > 0 on [0,{R}], Q({R}) <= {dec(q)}, Q'({R}) < 0, {R} Q({R})^2 <= 1/2   (all beta in [M0,M0+1]/10^50)")
    return out, q, Fr(E+eE, ONE), Fr(ONE, E-eE)                    # steps, Q(R) <=, e^{-R} <=, e^R <=


# ---------------------------------------------------------------- linear equations: explicit functions and their defects (Lemma 11)
def linear_step(s, j, m, c0, c1, G, sigma, g):
    """Integer polynomial c with c(0) = c0, c'(0) = c1 which nearly solves
           B ((s+tau) y'' + m y') = h^2 (s+tau) ((G-sigma) y - B g),
    and N = sum |D_n| / max(s,1) (rounded up), D = left - right = 2^-(2F+2j) sum D_n tau^n, so |D| <= 2^-(2F+2j) N (s+tau)."""
    GG = [G[0]-sigma]+G[1:]
    c, f = [c0, c1], []
    for n in range(KL-1):
        f.append((sum(c[i]*GG[n-i] for i in range(max(0, n-len(GG)+1), n+1)) >> F)-(B*g[n] if g and n < len(g) else 0))
        if s == 0:
            c.append(f[n]//((B*(n+2)*(n+1+m)) << 2*j))
        else:
            c.append((s*f[n]+(f[n-1] if n else 0)-((B*(n+1)*(n+m)*c[n+1]) << 2*j))//((B*s*(n+1)*(n+2)) << 2*j))
    right = product(GG, c)
    if g:
        right = add(right, [(-B*x) << F for x in g])
    D = add([(B*x) << (F+2*j) for x in ode_left(c, s, m)], [-x for x in times_r(right, s)])
    require(s > 0 or D[0] == 0, "defect at r = 0")
    return c, ceil_div(norm(D), max(s, 1))


def change_step(c1, j_old, j_new):
    """The derivative with respect to tau when the step is changed."""
    return c1 << (j_old-j_new)


def supersolution(tab, k, m, r_from, r_to, y0, dy0):
    """C^1 function on [r_from, r_to], y > 0, y''+(m/r)y' <= Vt y, with y(r_from) = y0/2^F, y'(r_from) = dy0/2^F.
    Returns ok, y(r_to), y'(r_to) (exact fractions), and the minimum over the steps of the lower bounds of y."""
    c0, c1, jold, ok, low = y0, None, None, True, None
    for s, j, G in tab:
        if not (r_from <= Fr(s, 1 << j) and Fr(s+1, 1 << j) <= r_to):
            continue
        if c1 is None:
            require(Fr(s, 1 << j) == r_from and dy0 % (1 << j) == 0, "r_from is a grid point")
            c1 = dy0 >> j
        else:
            c1 = change_step(c1, jold, j)
        poly, err = G[k]
        sigma = B*ONE >> (12+2*(s >> j))                          # margin:  Vt is replaced by Vt - 2^-12 4^-floor(r)
        c, N = linear_step(s, j, m, c0, c1, poly, sigma, None)
        lo = lower(c)
        ok = ok and lo > 0 and sigma > err and N <= (sigma-err)*lo
        low = lo if low is None else min(low, lo)
        c0, c1, jold = sum(c), sum(n*x for n, x in enumerate(c)), j
        last = Fr(s+1, 1 << j)
    require(last == r_to, "r_to is a grid point")
    return ok, Fr(c0, ONE), Fr(c1 << jold, ONE), Fr(low, ONE)


def particular(tab, k, m, gname, chi0):
    """C^1 function chi on [0,R], chi(0) = chi0/2^F, chi'(0) = 0.  Returns chi(R), chi'(R), an interval for int_0^R r^m g chi dr,
    and bounds for  int_0^R |e1 chi| r^m dr  and  int_0^R e1^2 e^r r^m dr, where  e1 = -(chi''+(m/r)chi') + Vt chi - g."""
    c0, c1, jold = chi0, 0, GRID[0][1]
    lo = hi = e_chi = e_sq = Fr(0)
    for s, j, G in tab:
        c1 = change_step(c1, jold, j)
        poly, err = G[k]
        g, errg = G[gname] if gname else (None, 0)
        c, N = linear_step(s, j, m, c0, c1, poly, 0, g)
        A = norm(c)
        e1 = ceil_div(N+err*A, B*ONE)+errg                        # |e1| <= e1/2^F on the step
        right, h = Fr(s+1, 1 << j), Fr(1, 1 << j)
        if g:
            p = product(g, c)
            for _ in range(m):
                p = times_r(p, s)
            low = sum(x//(n+1) for n, x in enumerate(p))
            unit = 1 << (2*F+j*(m+1))
            rem = Fr(errg*A, ONE*ONE)*h*right**m
            lo, hi = lo+Fr(low, unit)-rem, hi+Fr(low+len(p), unit)+rem
        e_chi += h*right**m*Fr(e1*A, ONE*ONE)
        e_sq += h*right**m*Fr(e1, ONE)**2*3**(-((-s-1) >> j))      # e^r <= 3^ceil(r)
        c0, c1, jold = sum(c), sum(n*x for n, x in enumerate(c)), j
    return Fr(c0, ONE), Fr(c1 << jold, ONE), lo, hi, e_chi, e_sq


def limit(chi, dchi, l):
    """The number which has to vanish for a bounded (l = 0) or decaying (l >= 1) solution of the free equation on r >= R."""
    return R*dchi if l == 0 else chi+R*dchi/(2*l)


def verify_problem(tab, q, em, ep, name, k, l, gname, r0):
    """em >= e^{-R}, ep >= e^R."""
    m, delta = 2*l+1, Fr(A_, B_)
    vR = (k*(R+1)*q*q+delta*em)/(1-delta)                          # |Vt| <= vR e^{-(r-R)} for r >= R
    if r0 is not None:
        ok, y, dy, low = supersolution(tab, k, m, Fr(0), r0, ONE, 0)
        check(ok, f"({name}) y_1 > 0 on [0,{r0}], y_1''+({m}/r)y_1' <= Vt y_1;   y_1({r0}) = {dec(y)}, min >= {dec(low)}")
        ok, y, dy, low = supersolution(tab, k, m, r0, Fr(R), ONE >> 6, ONE)
        start = f"[{r0},{R}]"
    else:
        ok, y, dy, low = supersolution(tab, k, m, Fr(0), Fr(R), ONE, 0)
        start = f"[0,{R}]"
    # continuation to r >= R (Lemma 12)
    if l == 0:                                                    # y = y(R) (1 + theta (1 - e^{-(r-R)}))
        theta = 2*vR
        tail = dy >= theta*y and theta*(1-Fr(1, R)) >= vR*(1+theta)
        text = f"y'({R}) = {dec(dy)} >= theta y({R}), theta = {dec(theta)}"
    else:                                                         # y = a + alpha (R/r)^{2l} - theta e^{-(r-R)}
        theta = 2*vR*(abs(y)+R*abs(dy))
        alpha = (theta-dy)*R/(2*l)
        sup = y+theta+max(-alpha, 0)
        tail = y-max(alpha, 0) > 0 and theta*(1-Fr(m, R)) >= vR*sup
        text = f"inf over r >= {R} is >= {dec(y-max(alpha, 0))}"
    check(ok and tail, f"({name}) {'y_2' if r0 is not None else 'y'} > 0 on {start} and on [{R},oo), supersolution;   y({R}) = {dec(y)}, {text}")
    if r0 is None:
        return
    # the function phi: first find chi(0) (any value is allowed)
    X = particular(tab, k, m, gname, 0)
    W = particular(tab, k, m, None, ONE)
    c = -limit(X[0], X[1], l)/limit(W[0], W[1], l)
    chi, dchi, lo, hi, e_chi, e_sq = particular(tab, k, m, gname, int(c*ONE))
    # continuation to r >= R (Lemma 12):  l = 0: a + b e^{-(r-R)};   l >= 1: a (R/r)^{2l} + b e^{-(r-R)}
    b = -dchi if l == 0 else -(dchi+2*l*chi/R)/(1-Fr(2*l, R))
    a = chi-b
    gR = q if gname == "gA" else q*(27+34*(R+1)+7*R*R)             # |g| <= gR (r/R)^2 e^{-(r-R)}
    CR = abs(b)+vR*(abs(a)+abs(b))+gR                              # |g|, |e1| <= CR (r/R)^2 e^{-(r-R)} <= CR e^{-(7/8)(r-R)}
    require(R >= 16, "R >= 16")
    e_sq += ep*CR**2*R**m/(Fr(3, 4)-Fr(m, R))
    t = 2*(abs(a)+abs(b))*CR*R**m/(Fr(7, 8)-Fr(m, R))
    top = hi+e_chi+t                                              # (phi, f+e) <= top
    kap = -top
    check(kap > 0, f"({name}) (phi,f) in [{dec(lo-t, 8)}, {dec(hi+t, 8)}],  (phi,f+e) <= {dec(top, 8)} < 0   [chi(0) = {dec(c, 8)}]")
    check(kap > 0 and e_sq*1024 <= kap, f"({name}) int e^2 e^r r dr <= {dec(e_sq)} <= kap/1024 = {dec(kap/1024)}")


def main():
    t0 = time.time()
    print(__doc__.split("\n")[1])
    print(f"M0 = {M0};  R = {R};  delta = {A_}/{B_} = 1/20 + 1/1024;  unit 2^-{F}")
    require(Fr(A_, B_) == Fr(1, 20)+Fr(1, 1024), "delta = 1/20+1/1024")
    ground_state()
    tab, q, em, ep = tables()
    for p in PROBLEMS:
        verify_problem(tab, q, em, ep, *p)
    print(f"{'PASS' if not FAILED else 'FAIL'}: {len(CHECKS)} checks, {len(FAILED)} failed")
    print(f"python {sys.version.split()[0]}, CPU {time.process_time():.1f} s, wall {time.time()-t0:.1f} s", file=sys.stderr)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
