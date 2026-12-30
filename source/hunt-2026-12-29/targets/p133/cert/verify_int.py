#!/usr/bin/env python3
"""
verify_int.py -- second program for CERT.md.  Pure Python integers: no numerical library, no floating point.

It proves the same statements (A), (B), (C) for the same certificate.json as verify_arb.py, by another method:
an approximate solution with an a posteriori error bound (Lemma 5 of CERT.md).

One step is  r = h (s + tau), 0 <= tau <= 1,  with h = 2^-j and an integer s >= 0.  In the variable tau the equation is
      (s+tau) v'' + v' = h^2 (s+tau) (v - v^3),        v(tau) = u(h (s+tau)).
The approximate solution is  P(tau) = 2^-F sum_n c_n tau^n  with INTEGERS c_n (any choice is allowed).  Its defect
      (s+tau) P'' + P' - h^2 (s+tau) (P - P^3)  =  2^-(3F+2j) sum_n R_n tau^n
has integer coefficients R_n, which are computed exactly.  Lemma 5 turns the defect and the errors e0, e1 of the
initial values v(0), v'(0) into error bounds on the whole step and at tau = 1.
All error bounds are integers in units of 2^-F and are rounded up.
"""
import json
import os
import time

if not __debug__:
    raise SystemExit("all checks are assert statements: run without -O")
F = 320                                 # unit 2^-F
ONE = 1 << F
K = 80                                  # degree of P
GRID = ((1, 4), (10**9, 3))             # h = 2^-4 for r <= 1, then h = 2^-3
PI_LO, PI_DEN = 31415926535897932384626433832795028841, 10**37      # PI_LO/PI_DEN < pi < (PI_LO+1)/PI_DEN


def ceil_div(a, b):
    return -((-a)//b)


def product(x, y):
    z = [0]*(len(x)+len(y)-1)
    for i, xi in enumerate(x):
        for k, yk in enumerate(y):
            z[i+k] += xi*yk
    return z


def choose_polynomial(s, j, c0, c1):
    """Rounded Taylor coefficients.  The proof uses only that they are integers and that c_0 = c0, c_1 = c1."""
    S = 1 << (2*F+2*j)
    c, sq, g = [c0, c1], [], []         # sq: coefficients of P^2;  g: coefficients of P - P^3
    for n in range(K-1):
        sq.append(sum(c[i]*c[n-i] for i in range(n+1)))
        g.append((c[n] << 2*F)-sum(c[i]*sq[n-i] for i in range(n+1)))
        if s == 0:
            c.append(g[n]//(S*(n+2)**2))
        else:
            c.append((s*g[n]+(g[n-1] if n else 0)-(n+1)**2*S*c[n+1])//(S*s*(n+1)*(n+2)))
    return c


def one_step(s, j, c0, c1, e0, e1):
    """Input: |v(0)-c0| <= e0, |v'(0)-c1| <= e1 (units 2^-F).  Output: the same at tau = 1, number of zeros of v in
    (0,1], lower and upper bound of the integral of u^2 r dr over the step (units 2^-F)."""
    S = 1 << (2*F+2*j)
    c = choose_polynomial(s, j, c0, c1)
    # exact defect
    sq = product(c, c)
    g = [-x for x in product(sq, c)]
    for n, cn in enumerate(c):
        g[n] += cn << 2*F
    size = len(g)+1
    c_ = c+[0]*(size+2-len(c))
    g_ = g+[0]
    R = [S*(s*(n+2)*(n+1)*c_[n+2]+(n+1)**2*c_[n+1])-s*g_[n]-(g_[n-1] if n else 0) for n in range(size)]
    if s == 0:
        assert c1 == 0 and e1 == 0 and R[0] == 0
    d = ceil_div(sum(abs(x) for x in R), S*max(s, 1))
    # Lemma 5
    variation = sum(abs(x) for x in c[1:])
    A = abs(c0)+variation                                               # |P| <= A
    m0 = ONE >> 20                                                      # a priori bound eta for |v-P|
    L = ceil_div(max(ONE*ONE, 3*(A+m0)**2-ONE*ONE), 1 << (F+2*j))
    assert L < 2*ONE
    m = ceil_div((2*e0+2*e1+d)*ONE, 2*ONE-L)                            # |v-P| <= m on [0,1]
    assert e0 < m0 and m < m0
    G = ceil_div(L*m, ONE)+d
    m1 = e1+G                                                           # |v'-P'| <= m1 on [0,1]
    e0_new, e1_new = e0+e1+ceil_div(G, 2), ceil_div(s*e1, s+1)+G
    c0_new, c1_new = sum(c), sum(n*x for n, x in enumerate(c))          # P(1), P'(1): exact
    # zeros in the step
    assert abs(c0) > e0 and abs(c0_new) > e0_new
    zeros = 0
    if abs(c0) <= variation+m:                                          # v may vanish: v' must not
        assert abs(c1) > sum(n*abs(x) for n, x in enumerate(c) if n >= 2)+m1
        zeros = int((c0 > 0) != (c0_new > 0))
    # integral of u^2 r dr = h^2 * integral of v^2 (s+tau) dtau
    low = sum(b*(s*(n+2)+n+1)//((n+1)*(n+2)) for n, b in enumerate(sq))
    err = (2*A*m+m*m)*(s+1)
    unit = 1 << (F+2*j)
    return c0_new, c1_new, e0_new, e1_new, zeros, (low-err)//unit, ceil_div(low+len(sq)+err, unit)


def integrate(m, width, R):
    """All beta in [m/10^50, (m+width)/10^50].  Returns the number of zeros in (0,R], u(R) and u'(R) as pairs
    (centre, error) and bounds for the integral of u^2 r over (0,R); units 2^-F."""
    c0, e0 = m*ONE//10**50, ceil_div(width*ONE, 10**50)+1
    c1 = e1 = s = zeros = low = high = 0
    j = GRID[0][1]
    for end, level in GRID:
        while j > level:                                                # double the step: s must be even
            assert s % 2 == 0
            s, j, c1, e1 = s//2, j-1, 2*c1, 2*e1
        while s < min(end, R) << j:
            c0, c1, e0, e1, z, a, b = one_step(s, j, c0, c1, e0, e1)
            s, zeros, low, high = s+1, zeros+z, low+a, high+b
    return zeros, (c0, e0), (c1 << j, e1 << j), low, high


def decimal(num, den, digits, upward):
    """num/den > 0 as a decimal string, rounded down or up."""
    q = ceil_div(num*10**digits, den) if upward else num*10**digits//den
    return f"{q//10**digits}.{q%10**digits:0{digits}d}"


def inside(low, high, claim):
    """a < low and high < b for the two decimal strings a, b of the claim; low, high are pairs (numerator, denominator)."""
    (a, ka), (b, kb) = ((int(t.replace(".", "")), 10**len(t.split(".")[1])) for t in claim)
    return a*low[1] < low[0]*ka and high[0]*kb < b*high[1]


def verify_state(k, m, r1, r_minus, r_plus, claim):
    assert m > 0 and r1 <= r_minus and r1 <= r_plus
    # (A)
    z, (u, eu), (v, ev), low, high = integrate(m, 1, r1)
    assert z == k and abs(u) > eu and abs(u)+eu < ONE and abs(v) > ev and (u > 0) != (v > 0)
    # (B):  H < 0  if and only if  2 u'^2 + u^4 < 2 u^2
    zm, (um, eum), (vm, evm), _, _ = integrate(m, 0, r_minus)
    assert zm == k and abs(um) > eum and 2*(abs(vm)+evm)**2*ONE**2+(abs(um)+eum)**4 < 2*(abs(um)-eum)**2*ONE**2
    # (C)
    zp, _, _, _, _ = integrate(m+1, 0, r_plus)
    assert zp >= k+1
    # tail (Lemma 2, with 1/kappa <= 1/kappa^2):  0 <= tail <= U^2 (r1/2 + 1/4) / (1 - U^2/2),  U = |u|+eu
    U = abs(u)+eu
    high += ceil_div(U*U*(2*r1+1)*ONE, 2*(2*ONE*ONE-U*U))
    lo, hi = 2*PI_LO*low, 2*(PI_LO+1)*high
    assert inside((lo, PI_DEN*ONE), (hi, PI_DEN*ONE), claim)
    print(f"k = {k}: zeros (A) {z}, (B) {zm} with H < 0, (C) {zp};  "
          f"mass in [{decimal(lo, PI_DEN*ONE, 22, False)}, {decimal(hi, PI_DEN*ONE, 22, True)}]")
    return low, high


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "certificate.json")))
    t0, M = time.time(), {}
    assert [st["zeros"] for st in data["states"]] == [0, 1, 2, 3]
    for st in data["states"]:
        M[st["zeros"]] = verify_state(st["zeros"], int(st["m"]), st["r1"], st["r_minus"], st["r_plus"], st["mass"])
    for st in data["states"]:
        k = st["zeros"]
        if k:
            assert inside((M[k][0], M[0][1]), (M[k][1], M[0][0]), st["ratio"])
            n = M[k][0]//M[0][1]
            assert n*M[0][1] < M[k][0] and M[k][1] < (n+1)*M[0][0]
            print(f"ratio {k}/0 in [{decimal(M[k][0], M[0][1], 20, False)}, {decimal(M[k][1], M[0][0], 20, True)}]"
                  f":  strictly between {n} and {n+1}, not an integer")
    print(f"ALL CHECKS PASSED  ({time.time()-t0:.1f} s, CPU {time.process_time():.1f} s)")
