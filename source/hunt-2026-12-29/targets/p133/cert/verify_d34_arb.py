#!/usr/bin/env python3
"""
verify_d34_arb.py -- program for CERT_d34.md.  Ball arithmetic (python-flint / Arb).

Radial solutions of  -Delta W + W = |W|^(4/d) W  in R^d,  d = 2, 3, 4.  With p = 1 + 4/d and f(u) = |u|^(p-1) u:
      u'' + (d-1) u'/r - u + f(u) = 0,   u(0) = beta,  u'(0) = 0.
For every state of certificate_d34.json the program verifies (A), (B), (C) of Lemma 2 of CERT_d34.md:
  (A) all beta in [beta_-, beta_+]:  exactly k zeros in (0,r1],  0 < |u(r1)| < 1,  u(r1) u'(r1) < 0;
  (B) beta_- :  exactly k zeros in (0,r_minus],  H(r_minus) < 0;
  (C) beta_+ :  at least k+1 zeros in (0,r_plus];
and encloses the mass and the ratios of masses, and checks that they lie in the intervals claimed in the theorem (these are
also in certificate_d34.json).  Another data file (for example for d = 2) can be given on the command line.

One step is r = h (s+tau), 0 <= tau <= 1, v(tau) = u(r), x = s+tau.  P is a polynomial close to v, Z a polynomial close
to f(P); both are arbitrary (rounded Taylor coefficients), and the error is bounded a posteriori by Lemma 3.
On a step which contains a zero of u (a "crossing" step, extremely short) Z = 0.
"""
import json
import os
import sys
import time
from math import comb, factorial
from flint import arb, arb_poly, fmpq, ctx

if not __debug__:
    raise SystemExit("all checks are assert statements: run without -O")
ctx.prec = 256
K = 64                                                  # degree of P and Z
HMAX = fmpq(1, 8)
CROSS = fmpq(1, 10**40)                                 # when to cross a zero (choice of steps, not part of the proof)


def up(x):
    """Upper bound of a ball, as an exact number."""
    return arb(x).upper()


def inside(x, claim):
    """x lies strictly between two numbers given as decimal strings."""
    lo, hi = (fmpq(int(t.replace(".", "")), 10**len(t.split(".")[1])) for t in claim)
    return arb(lo) < x and x < arb(hi)


def norm(poly):
    """Upper bound of |poly| on [0,1]: sum of the absolute values of the coefficients."""
    return up(sum((abs(c) for c in poly.coeffs()), arb(0)))


def choose_polynomials(d, p, s, h, c0, c1, crossing):
    """Rounded Taylor coefficients of v and f(v), v > 0.  Only c_0 = c0, c_1 = c1 and exactness are used in the proof."""
    c, z = [c0, c1], []
    for n in range(K+1):
        if crossing:
            z.append(arb(0))
        elif n == 0:
            z.append((c0**p).mid())
        else:                                           # from  P Z' = p P' Z
            z.append((sum(((p*i-(n-i))*c[i]*z[n-i] for i in range(1, n+1)), arb(0))/(n*c0)).mid())
        if len(c) <= K:
            g = h*h*(c[n]-z[n])
            if s == 0:
                c.append((g/((n+2)*(n+d))).mid())
            else:
                g0 = h*h*(c[n-1]-z[n-1]) if n else arb(0)
                c.append(((g+g0/s-(n+1)*(n+d-1)*c[n+1]/s)/((n+1)*(n+2))).mid())
    return arb_poly(c), arb_poly(z)


def one_step(d, p, rho, hq, U, V, crossing):
    """U, V: balls containing u(rho), u'(rho).  Returns balls for u(rho+h), u'(rho+h) and for the integral of
    u^2 r^(d-1) over [rho, rho+h].  Not crossing: u has no zero in the step.  Crossing: u has exactly one zero."""
    if U < 0:                                           # -u is also a solution
        U1, V1, I = one_step(d, p, rho, hq, -U, -V, crossing)
        return -U1, -V1, I
    h, s = arb(hq), arb(rho/hq)
    V = V*h                                             # derivative with respect to tau
    c0, e0, c1, e1 = U.mid(), up(U.rad()), V.mid(), up(V.rad())
    P, Z = choose_polynomials(d, p, s, h, c0, c1, crossing)
    dP, x = P.derivative(), arb_poly([s, 1])
    A, var = norm(P), norm(P-P[0])                      # |P| <= A,  |P - P(0)| <= var
    low = (P[0]-var).lower()                            # P >= low
    # |Z - f(P)| <= zeta
    if crossing:
        zeta = up(A**p)
    else:
        assert low > 0
        E = P*Z.derivative()-p*dP*Z
        zeta = up(A**p*(abs(Z[0]/P[0]**p-1)+norm(E)/low**(p+1)))
    # defect:  |x P'' + (d-1) P' - h^2 x (P - Z)| <= x * (norm(R)/s or, if s = 0, norm(R))
    R = x*dP.derivative()+(d-1)*dP-h*h*x*(P-Z)
    if rho == 0:
        assert c1 == 0 and e1 == 0 and R[0] == 0
    D = up((norm(R) if rho == 0 else norm(R)/s)+h*h*zeta)
    # Lemma 3
    m0 = arb(2)**-20                                    # a priori bound eta for |v - P|
    L = up(h*h*max(arb(1), up(p*(A+m0)**(p-1)-1)))
    assert L < 2
    m = up((e0+e1+D/2)/(1-L/2))                         # |v - P| <= m on [0,1]
    assert e0 < m0 and m < m0
    G = up(L*m+D)                                       # |v' - P'| <= e1 + G on [0,1]
    U1 = P(arb(1))+arb(0, up(e0+e1+G/2))
    V1 = (dP(arb(1))+arb(0, up((s/(s+1))**(d-1)*e1+G)))/h
    if crossing:
        assert U > 0 and U1 < 0 and -dP[0] > norm(dP-dP[0])+e1+G        # v' < 0 on the whole step
    else:
        assert low > m and U1 > 0                                       # v > 0 on the whole step
    Q = P*P*x**(d-1)
    I = sum((Q[n]/(n+1) for n in range(Q.degree()+1)), arb(0))+arb(0, up((2*A*m+m*m)*(s+1)**(d-1)))
    return U1, V1, h**d*I


def choose_step(p, rho, U, V):
    """Not part of the proof: every choice of h > 0 and of the flag is allowed."""
    a, b = abs(U.mid()), abs(V.mid())
    if rho > 0 and U*V < 0 and a < b/8 and a/b*a**p < CROSS:
        h = HMAX
        while arb(h/2) > 2*a/b:
            h = h/2
        return h, True
    h = HMAX
    while not (5*arb(h)*b <= a and 6*arb(h)**2*(p*a**(p-1)+1) <= 1):
        h = h/2
    return h, False


def integrate(d, beta, r_end):
    """All initial values in the ball beta.  Number of zeros in (0,r_end], u(r_end), u'(r_end), integral of u^2 r^(d-1)."""
    p = 1+arb(4)/d
    rho, U, V, zeros, M = fmpq(0), beta, arb(0), 0, arb(0)
    while rho < r_end:
        h, crossing = choose_step(p, rho, U, V)
        h = min(h, r_end-rho)
        U, V, I = one_step(d, p, rho, h, U, V, crossing)
        rho, M, zeros = rho+h, M+I, zeros+int(crossing)
    return zeros, U, V, M


def verify_state(d, k, m, unit, r1, r_minus, r_plus):
    assert m > 0 and r1 <= r_minus and r1 <= r_plus
    p = 1+arb(4)/d
    left, right = arb(fmpq(m, unit)), arb(fmpq(m+1, unit))
    hull = arb((left+right).mid()/2, up((right-left)/2)*(1+arb(2)**-20))
    assert hull.contains(left) and hull.contains(right)
    # (A)
    z, u, v, M = integrate(d, hull, fmpq(r1))
    assert z == k and 0 < abs(u) < 1 and u*v < 0
    # (B)
    zm, um, vm, _ = integrate(d, left, fmpq(r_minus))
    H = vm**2/2-um**2/2+abs(um)**(p+1)/(p+1)
    assert zm == k and H < 0
    # (C)
    zp, _, _, _ = integrate(d, right, fmpq(r_plus))
    assert zp >= k+1
    # tail and mass
    kappa = (1-2*abs(u)**(p-1)/(p+1)).sqrt()
    tail = up(u**2*sum(comb(d-1, j)*factorial(j)*arb(r1)**(d-1-j)/(2*kappa)**(j+1) for j in range(d)))
    sphere = {2: 2*arb.pi(), 3: 4*arb.pi(), 4: 2*arb.pi()**2}[d]
    mass = sphere*(M+arb(tail/2, up(tail/2)))
    print(f"d = {d}, k = {k}: beta* in ({m}, {m+1}) / 10^{len(str(unit))-1};  (A) zeros in (0,{r1}]: {z}, "
          f"u({r1}) in {u.str(6)}, u'({r1}) in {v.str(6)}")
    print(f"    (B) zeros in (0,{r_minus}]: {zm}, H in {H.str(4)} < 0;  (C) zeros in (0,{r_plus}]: {zp};  "
          f"mass in {mass.str(20)}", flush=True)
    return mass


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "certificate_d34.json")))
    unit, t0, mass = 10**data["digits"], time.time(), {}
    if len(sys.argv) == 1:
        assert [(st["d"], st["zeros"]) for st in data["states"]] == [(3, 0), (3, 1), (3, 2), (4, 0), (4, 1), (4, 2)]
    for st in data["states"]:
        d, k = st["d"], st["zeros"]
        mass[d, k] = verify_state(d, k, int(st["m"]), unit, st["r1"], st["r_minus"], st["r_plus"])
        assert inside(mass[d, k], st["mass"])
    for st in data["states"]:
        d, k = st["d"], st["zeros"]
        if k:
            q = mass[d, k]/mass[d, 0]
            n = int(q.mid().floor().unique_fmpz())
            assert inside(q, st["ratio"]) and n < q and q < n+1
            print(f"d = {d}: ||W_{k}||^2/||W_0||^2 in {q.str(20)}:  strictly between {n} and {n+1}, not an integer")
    print(f"ALL CHECKS PASSED  ({time.time()-t0:.1f} s, CPU {time.process_time():.1f} s)")
