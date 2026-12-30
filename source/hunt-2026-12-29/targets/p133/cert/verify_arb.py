#!/usr/bin/env python3
"""
verify_arb.py -- first program for CERT.md (ball arithmetic: python-flint / Arb).

u_beta denotes the solution of   u'' + u'/r - u + u^3 = 0 (r > 0),  u(0) = beta,  u'(0) = 0,
and H = u'^2/2 - u^2/2 + u^4/4.  For k = 0,1,2,3 the file certificate.json contains an integer m and radii
r1 < r_minus, r_plus.  With beta_- = m/10^50 and beta_+ = (m+1)/10^50 the program proves:

  (A) for EVERY beta in [beta_-, beta_+]:  u_beta has exactly k zeros in (0, r1],  0 < |u_beta(r1)| < 1
      and u_beta(r1) u_beta'(r1) < 0;
  (B) u_{beta_-} has exactly k zeros in (0, r_minus] and H < 0 at r = r_minus;
  (C) u_{beta_+} has at least k+1 zeros in (0, r_plus].

By Lemma 2 of CERT.md there is beta* in (beta_-, beta_+) such that u_{beta*} has exactly k zeros in (0, infinity) and
decays exponentially, and int_{r1}^infinity u^2 r dr <= u(r1)^2 (r1/(2 kappa) + 1/(4 kappa^2)), kappa^2 = 1 - u(r1)^2/2.
The integrator encloses u, u' and M(r) = int_0^r u^2 s ds; its error bounds are Lemma 3 (first step, power series
at r = 0) and Lemma 4 (Taylor steps).  Every number below is a ball that contains the exact value; a comparison
of balls is True only if it holds for all points of the balls.  At the end the program checks that the masses and their
ratios lie in the intervals claimed in the theorem (these are also in certificate.json).
"""
import json
import os
import time
from flint import arb, fmpq, ctx

if not __debug__:
    raise SystemExit("all checks are assert statements: run without -O")
ctx.prec = 400          # bits
N = 100                 # Taylor order (degree N in r - rho; degree N in r^2 for the first step)
H0 = fmpq(1, 8)         # first step and maximal step


def geo(x):
    """Upper bound of  sum_{n>N} x^n  (0 < x < 1)."""
    return (x**(N+1)/(1-x)).upper()


def geo1(x):
    """Upper bound of  sum_{n>N} n x^n  (0 < x < 1)."""
    return (x**(N+1)*((N+1)-N*x)/(1-x)**2).upper()


def pm(x):
    """The ball [-x, x]."""
    return arb(0, x)


def total(terms):
    return sum(terms, arb(0))


def horner(coeffs, t):
    s = arb(0)
    for c in reversed(coeffs):
        s = s*t+c
    return s


def inside(x, claim):
    """x lies strictly between two numbers given as decimal strings."""
    lo, hi = (fmpq(int(t.replace(".", "")), 10**len(t.split(".")[1])) for t in claim)
    return arb(lo) < x and x < arb(hi)


def first_step(beta, h):
    """Lemma 3: u(h), u'(h), M(h) from u = sum a_n r^(2n); also proves that u has no zero in [0, h]."""
    a, b = [beta], []                                   # b = coefficients of u^2, c = coefficient of u^3
    for n in range(N+1):
        b.append(total(a[i]*a[n-i] for i in range(n+1)))
        c = total(a[i]*b[n-i] for i in range(n+1))
        a.append((a[n]-c)/(4*(n+1)**2))
    C = beta.abs_upper()
    x = ((1+C*C)/4*h*h).upper()                         # x = q h^2 with q = (1+C^2)/4
    assert beta > 0 and x < fmpq(1, 2)
    u = total(a[n]*h**(2*n) for n in range(N+1)) + pm(C*geo(x))
    v = total(2*n*a[n]*h**(2*n-1) for n in range(1, N+1)) + pm(2*C/h*geo1(x))
    M = total(b[n]*h**(2*n+2)/(2*n+2) for n in range(N+1)) + pm(C*C*h*h/2*geo(x))
    return u, v, M


def majorant(rho, u, v):
    """Lemma 4: C, q with |a_0| <= C, |a_1| <= C q and condition (9); then |a_n| <= C q^n for all n."""
    q = arb(1)
    while True:
        C = max(u.abs_upper(), (v/q).abs_upper())
        if (1/q**2+1/(rho*q**3))*(1+C*C)/2+1/(rho*q) <= 1:
            return C, q
        q = q*fmpq(9, 8)


def taylor_step(rho, h, u, v, C, q):
    """Lemma 4: u, u' at rho+h, the integral of u^2 r over [rho, rho+h], and ranges of u, u' on [rho, rho+h]."""
    a, b, c = [u, v], [], []
    for n in range(N+1):
        b.append(total(a[i]*a[n-i] for i in range(n+1)))
        if n+2 <= N:
            c.append(total(a[i]*b[n-i] for i in range(n+1)))
            s = a[n]-c[n]-(n+1)**2*a[n+1]/rho
            if n >= 1:
                s += (a[n-1]-c[n-1])/rho
            a.append(s/((n+1)*(n+2)))
    da = [n*a[n] for n in range(1, N+1)]
    x = (q*h).upper()
    ru, rv, rM = pm(C*geo(x)), pm(C/h*geo1(x)), pm(C*C*h*(rho+h)*geo(x))
    t = arb(0).union(h)                                 # the interval [0, h]
    dM = h*horner([b[n]*(rho/(n+1)+h/(n+2)) for n in range(N+1)], h)+rM
    return horner(a, h)+ru, horner(da, h)+rv, dM, horner(a, t)+ru, horner(da, t)+rv


def integrate(beta, R):
    """Encloses u(R), u'(R), M(R) and counts the zeros of u in (0, R], for all beta in the given ball."""
    assert R >= H0
    u, v, M = first_step(beta, arb(H0))
    r, zeros = H0, 0
    while r < R:
        C, q = majorant(arb(r), u, v)
        h = H0
        while not q*arb(h) <= fmpq(1, 8):
            h = h/2
        h = min(h, R-r)
        u1, v1, dM, U, V = taylor_step(arb(r), arb(h), u, v, C, q)
        assert (u > 0 or u < 0) and (u1 > 0 or u1 < 0)  # certified signs at both ends
        if U.contains(0):                               # otherwise no zero in this step
            assert not V.contains(0)                    # u strictly monotone: one zero iff the end signs differ
            zeros += int((u > 0) != (u1 > 0))
        u, v, M, r = u1, v1, M+dM, r+h
    return zeros, u, v, M


def verify_state(k, m, r1, r_minus, r_plus):
    assert m > 0 and r1 <= r_minus and r1 <= r_plus
    beta_minus, beta_plus = arb(fmpq(m, 10**50)), arb(fmpq(m+1, 10**50))
    # (A) all beta in [beta_-, beta_+] at once
    z, u, v, M = integrate(beta_minus.union(beta_plus), fmpq(r1))
    assert z == k and 0 < abs(u) and abs(u) < 1 and u*v < 0
    # (B)
    zm, um, vm, _ = integrate(beta_minus, fmpq(r_minus))
    Hm = vm**2/2-um**2/2+um**4/4
    assert zm == k and Hm < 0
    # (C)
    zp, up, vp, _ = integrate(beta_plus, fmpq(r_plus))
    assert zp >= k+1
    # tail of the mass, Lemma 2
    kappa = (1-u*u/2).sqrt()
    tail = (u*u*(r1/(2*kappa)+1/(4*kappa**2))).upper()
    mass = 2*arb.pi()*(M+arb(0).union(tail))
    print(f"k = {k}:  beta* in ({m}, {m+1}) / 10^50")
    print(f"  (A) zeros in (0,{r1}]: {z};  u({r1}) in {u.str(8)},  u'({r1}) in {v.str(8)}")
    print(f"  (B) beta_-: zeros in (0,{r_minus}]: {zm};  H({r_minus}) in {Hm.str(5)} < 0")
    print(f"  (C) beta_+: zeros in (0,{r_plus}]: {zp}")
    print(f"  mass ||W_{k}||^2 in {mass.str(30)}")
    return mass


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "certificate.json")))
    t0, mass = time.time(), {}
    assert [s["zeros"] for s in data["states"]] == [0, 1, 2, 3]
    for s in data["states"]:
        k = s["zeros"]
        mass[k] = verify_state(k, int(s["m"]), s["r1"], s["r_minus"], s["r_plus"])
        assert inside(mass[k], s["mass"])
    for s in data["states"]:
        k = s["zeros"]
        if k:
            ratio = mass[k]/mass[0]
            n = int(ratio.mid().floor().unique_fmpz())
            assert inside(ratio, s["ratio"]) and n < ratio and ratio < n+1
            print(f"||W_{k}||^2/||W_0||^2 in {ratio.str(25)}:  strictly between {n} and {n+1}, not an integer")
    print(f"ALL CHECKS PASSED  ({time.time()-t0:.1f} s, CPU {time.process_time():.1f} s)")
