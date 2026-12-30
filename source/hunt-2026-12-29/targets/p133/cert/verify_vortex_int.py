#!/usr/bin/env python3
"""
verify_vortex_int.py -- second program for CERT_VORTEX.md.  Pure Python integers: no numerical library, no floating
point.  It proves the same statements (A), (B), (C) for the same certificate_vortex.json as verify_vortex_arb.py, with
another unknown (v instead of R = r^m v) and another error estimate (Lemma 5 of CERT_VORTEX.md).

One step is  r = h x,  x = s+tau,  0 <= tau <= 1,  h = 2^-j,  s >= 0 an integer.  In the variable tau the equation is
      x v'' + (2m+1) v' = h^2 x (v - (h x)^(2m) v^3).
The approximate solution is  P(tau) = 2^-F sum_n c_n tau^n  with INTEGERS c_n (any choice is allowed).  Its defect
      x P'' + (2m+1) P' - h^2 x (P - (h x)^(2m) P^3)  =  2^-(3F+2j+2mj) sum_n D_n tau^n
has integer coefficients D_n, which are computed exactly.  Lemma 5 turns the defect and the errors e0, e1 of the initial
values v(0), v'(0) into error bounds on the whole step and at tau = 1.
All error bounds are integers in units of 2^-F and are rounded up.
"""
import json
import os
import time
from math import comb

if not __debug__:
    raise SystemExit("all checks are assert statements: run without -O")
F = 320                                 # unit 2^-F
ONE = 1 << F
K = 80                                  # degree of P
R_MAX = 120                             # (B) and (C) must be decided before this radius
PI_LO, PI_DEN = 31415926535897932384626433832795028841, 10**37      # PI_LO/PI_DEN < pi < (PI_LO+1)/PI_DEN


def ceil_div(a, b):
    return -((-a)//b)


def product(x, y):
    z = [0]*(len(x)+len(y)-1)
    for i, xi in enumerate(x):
        for k, yk in enumerate(y):
            z[i+k] += xi*yk
    return z


def power_of_x(s, k):
    """Coefficients of (s+tau)^k."""
    return [comb(k, i)*s**(k-i) for i in range(k+1)]


def choose_polynomial(m, s, j, c0, c1):
    """Rounded Taylor coefficients.  The proof uses only that they are integers and that c_0 = c0, c_1 = c1."""
    S, w = 1 << (2*F+2*j+2*m*j), power_of_x(s, 2*m)
    c, sq, cube, g = [c0, c1], [], [], []
    for n in range(K-1):
        sq.append(sum(c[i]*c[n-i] for i in range(n+1)))
        cube.append(sum(c[i]*sq[n-i] for i in range(n+1)))
        g.append((c[n] << (2*F+2*m*j))-sum(w[i]*cube[n-i] for i in range(min(n, 2*m)+1)))
        if s == 0:
            c.append(g[n]//(S*(n+2)*(n+2*m+2)))
        else:
            c.append((s*g[n]+(g[n-1] if n else 0)-(n+1)*(n+2*m+1)*S*c[n+1])//(S*s*(n+1)*(n+2)))
    return c


def one_step(m, s, j, c0, c1, e0, e1):
    """Input: |v(0)-c0| <= e0, |v'(0)-c1| <= e1 (units 2^-F).
    Output: the same at tau = 1; a lower bound of v and an upper bound of m v + x v' on the whole step (r^(1-m) R' =
    m v + x v'); lower and upper bound of the integral of R^2 r dr over the step."""
    S = 1 << (2*F+2*j+2*m*j)
    c = choose_polynomial(m, s, j, c0, c1)
    # exact defect
    sq = product(c, c)
    g = [-y for y in product(product(sq, c), power_of_x(s, 2*m))]
    for n, cn in enumerate(c):
        g[n] += cn << (2*F+2*m*j)
    size = len(g)+1
    c_, g_ = c+[0]*(size+2-len(c)), g+[0]
    D = [S*(s*(n+2)*(n+1)*c_[n+2]+(n+1)*(n+2*m+1)*c_[n+1])-s*g_[n]-(g_[n-1] if n else 0) for n in range(size)]
    if s == 0:
        assert c1 == 0 and e1 == 0 and D[0] == 0
    d = ceil_div(sum(abs(y) for y in D), S*max(s, 1))
    # Lemma 5
    variation = sum(abs(y) for y in c[1:])
    A = abs(c0)+variation                                               # |P| <= A
    m0 = 2*(e0+e1+d)+2                                                  # a priori bound for |v-P|
    L = ceil_div(max(ONE**2, ceil_div(3*(s+1)**(2*m)*(A+m0)**2, 1 << (2*m*j))-ONE**2), 1 << (F+2*j))
    assert L < 2*ONE
    mu = ceil_div((2*e0+2*e1+d)*ONE, 2*ONE-L)                           # |v-P| <= mu on [0,1]
    assert mu < m0
    G = ceil_div(L*mu, ONE)+d                                           # |v'-P'| <= e1+G on [0,1]
    e0_new, e1_new = e0+e1+ceil_div(G, 2), ceil_div(s**(2*m+1)*e1, (s+1)**(2*m+1))+G
    c0_new, c1_new = sum(c), sum(n*y for n, y in enumerate(c))          # P(1), P'(1): exact
    # signs on the whole step
    v_low = c0-variation-mu
    T = [(m+n)*c_[n]+s*(n+1)*c_[n+1] for n in range(K+1)]               # m P + x P'
    slope_high = T[0]+sum(abs(y) for y in T[1:])+m*mu+(s+1)*(e1+G)
    # integral of R^2 r dr = h^(2m+2) * integral of x^(2m+1) v^2 dtau
    q = product(sq, power_of_x(s, 2*m+1))
    low = sum(y//(n+1) for n, y in enumerate(q))
    err = (2*A*mu+mu*mu)*(s+1)**(2*m+1)
    unit = 1 << (F+j*(2*m+2))
    return c0_new, c1_new, e0_new, e1_new, v_low, slope_high, (low-err)//unit, ceil_div(low+len(q)+err, unit)


def integrate(m, n, width, r1, goal):
    """All alpha in [n/10^50, (n+width)/10^50].  h = 2^-4 for r <= 1, then h = 2^-3.  On (0,r1]: proves v > 0; at r1:
    R < 1 and R' < 0.  goal = 'A': stop at r1 and return an upper bound of R(r1) and bounds of the integral of R^2 r.
    goal = 'B': continue with v > 0 until R' > 0.  goal = 'C': continue with R' < 0 until R < 0.  Units 2^-F."""
    c0, e0 = n*ONE//10**50, ceil_div(width*ONE, 10**50)+1
    c1 = e1 = s = low = high = 0
    j = 4
    while s < R_MAX << j:
        if j == 4 and s == 16:                                          # double the step
            s, j, c1, e1 = 8, 3, 2*c1, 2*e1
        inner = s < r1 << j
        if s == r1 << j:
            assert r1**m*(c0+e0) < ONE and m*c0+s*c1+m*e0+s*e1 < 0      # R(r1) < 1, R'(r1) < 0
            if goal == 'A':
                return r1**m*(c0+e0), low, high
        c0, c1, e0, e1, v_low, slope_high, a, b = one_step(m, s, j, c0, c1, e0, e1)
        s, low, high = s+1, low+a, high+b
        if inner or goal == 'B':
            assert v_low > 0
        if not inner:
            if goal == 'B' and m*c0+s*c1-m*e0-s*e1 > 0:
                return s/2**j
            if goal == 'C':
                assert slope_high < 0
                if c0+e0 < 0:
                    return s/2**j
    raise AssertionError("not decided")


def decimal(num, den, digits, upward):
    """num/den > 0 as a decimal string, rounded down or up."""
    q = ceil_div(num*10**digits, den) if upward else num*10**digits//den
    return f"{q//10**digits}.{q%10**digits:0{digits}d}"


def inside(low, high, claim):
    """a < low and high < b for the two decimal strings a, b of the claim; low, high are pairs (numerator, denominator)."""
    (a, ka), (b, kb) = ((int(t.replace(".", "")), 10**len(t.split(".")[1])) for t in claim)
    return a*low[1] < low[0]*ka and high[0]*kb < b*high[1]


def verify_state(m, n, r1, claim):
    U, low, high = integrate(m, n, 1, r1, 'A')                          # (A)
    assert U*10**10 < ONE                                               # hence kappa >= kappa^2 > 1 - 10^-20
    rb = integrate(m, n, 0, r1, 'B')                                    # (B)
    rc = integrate(m, n+1, 0, r1, 'C')                                  # (C)
    # tail (Lemma 2, with 1/kappa <= 1/kappa^2):  0 <= tail <= U^2 (r1/2 + 1/4) / (1 - U^2)
    high += ceil_div(U*U*(2*r1+1)*ONE, 4*(ONE*ONE-U*U))
    lo, hi = 2*PI_LO*low, 2*(PI_LO+1)*high
    assert inside((lo, PI_DEN*ONE), (hi, PI_DEN*ONE), claim)
    print(f"m = {m}: (A) R > 0 on (0,{r1}], (B) R'(r_-) > 0 at r_- = {rb}, (C) R(r_+) < 0 at r_+ = {rc};  "
          f"mass in [{decimal(lo, PI_DEN*ONE, 22, False)}, {decimal(hi, PI_DEN*ONE, 22, True)}]", flush=True)
    return low, high


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "certificate_vortex.json")))
    t0, M = time.time(), {}
    assert [st["m"] for st in data["states"]] == [0, 1, 2, 3, 4]
    for st in data["states"]:
        M[st["m"]] = verify_state(st["m"], int(st["n"]), st["r1"], st["mass"])
    for st in data["states"]:
        m = st["m"]
        if m:
            k = M[m][0]//M[0][1]
            assert k*M[0][1] < M[m][0] and M[m][1] < (k+1)*M[0][0]
            assert inside((M[m][0], M[0][1]), (M[m][1], M[0][0]), st["ratio"])
            print(f"mass({m})/mass(0) in [{decimal(M[m][0], M[0][1], 20, False)}, {decimal(M[m][1], M[0][0], 20, True)}]"
                  f":  strictly between {k} and {k+1}, not an integer")
    print(f"ALL CHECKS PASSED  ({time.time()-t0:.1f} s, CPU {time.process_time():.1f} s)")
