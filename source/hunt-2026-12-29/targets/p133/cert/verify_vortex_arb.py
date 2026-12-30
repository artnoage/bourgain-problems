#!/usr/bin/env python3
"""
verify_vortex_arb.py -- first program for CERT_VORTEX.md (ball arithmetic: python-flint / Arb).

For an integer m >= 0 and alpha > 0 let R = R_alpha be the solution of
      R'' + R'/r - (1 + m^2/r^2) R + R^3 = 0  (r > 0),   R = r^m v,  v(0) = alpha,  v'(0) = 0   (v even and analytic).
For every state of certificate_vortex.json (integers m, n and a radius r1) put alpha_- = n/10^50, alpha_+ = (n+1)/10^50.
The program proves:
  (A) for EVERY alpha in [alpha_-, alpha_+]:  R > 0 on (0, r1],  R(r1) < 1,  R'(r1) < 0;
  (B) alpha_-: there is r_- > r1 with R > 0 on [r1, r_-] and R'(r_-) > 0;
  (C) alpha_+: there is r_+ > r1 with R' < 0 on [r1, r_+] and R(r_+) < 0.
By Lemma 2 of CERT_VORTEX.md there is alpha* in (alpha_-, alpha_+) such that R_{alpha*} is positive and exponentially
decaying, and int_{r1}^infinity R^2 r dr <= R(r1)^2 (r1/(2 kappa) + 1/(4 kappa^2)), kappa^2 = 1 - R(r1)^2.
Then it encloses the masses 2 pi int R^2 r dr and their ratios to the mass for m = 0 (the ground state), and checks that
they lie in the intervals claimed in the theorem (these are also in certificate_vortex.json).

Every number is a ball that contains the exact value; a comparison of balls is True only if it holds for all points.
"""
import json
import os
import time
from flint import arb, fmpq, ctx

if not __debug__:
    raise SystemExit("all checks are assert statements: run without -O")
ctx.prec = 400          # bits
N = 100                 # Taylor order
H0 = fmpq(1, 8)         # first step and maximal step
R_MAX = 120             # (B) and (C) must be decided before this radius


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


def first_step(m, alpha):
    """Lemma 3: v = sum a_n r^(2n).  R, R' and M = int_0^r R^2 s ds at r = H0; also R > 0 on (0, H0]."""
    a, b, c = [alpha], [], []                           # b, c: coefficients of v^2, v^3
    for n in range(N+1):
        b.append(total(a[i]*a[n-i] for i in range(n+1)))
        c.append(total(a[i]*b[n-i] for i in range(n+1)))
        a.append((a[n]-(c[n-m] if n >= m else 0))/(4*(n+1)*(n+1+m)))
    C, q, h = alpha.abs_upper(), arb(1), arb(H0)
    while not arb(1)/(4*(m+1))+C*C/(4*q**m) <= q:       # condition (8)
        q = q*fmpq(9, 8)
    x = (q*h*h).upper()
    assert alpha > 0 and x < fmpq(1, 2)
    R = h**m*(total(a[n]*h**(2*n) for n in range(N+1))+pm(C*geo(x)))
    dR = h**m/h*(total((2*n+m)*a[n]*h**(2*n) for n in range(N+1))+pm(C*(2*geo1(x)+m*geo(x))))
    M = h**(2*m+2)*(total(b[n]*h**(2*n)/(2*n+2*m+2) for n in range(N+1))+pm(C*C/2*geo(x)))
    return R, dR, M


def majorant(m, rho, u, v):
    """Lemma 4: C, q with |a_0| <= C, |a_1| <= C q and condition (10); then |a_n| <= C q^n for all n."""
    q = arb(1)
    while True:
        C, y = max(u.abs_upper(), (v/q).abs_upper()), 1/(rho*q)
        if 2*y+max(arb(1), arb(m*m)/2)*y**2+(1+y)**2*(1+C*C)/(2*q*q) <= 1:
            return C, q
        q = q*fmpq(9, 8)


def taylor_step(m, rho, h, u, v, C, q):
    """Lemma 4: R, R' at rho+h, the integral of R^2 r over [rho, rho+h], and ranges of R, R' on [rho, rho+h]."""
    a, b, g = [u, v], [], []                            # g: coefficients of R - R^3
    for n in range(N+1):
        b.append(total(a[i]*a[n-i] for i in range(n+1)))
        if n+2 <= N:
            g.append(a[n]-total(a[i]*b[n-i] for i in range(n+1)))
            s = g[n]-(n+1)*(2*n+1)*a[n+1]/rho-(n*n-m*m)*a[n]/rho**2
            if n >= 1:
                s += 2*g[n-1]/rho
            if n >= 2:
                s += g[n-2]/rho**2
            a.append(s/((n+1)*(n+2)))
    da = [n*a[n] for n in range(1, N+1)]
    x = (q*h).upper()
    ru, rv, rM = pm(C*geo(x)), pm(C/h*geo1(x)), pm(C*C*h*(rho+h)*geo(x))
    t = arb(0).union(h)                                 # the interval [0, h]
    dM = h*horner([b[n]*(rho/(n+1)+h/(n+2)) for n in range(N+1)], h)+rM
    return horner(a, h)+ru, horner(da, h)+rv, dM, horner(a, t)+ru, horner(da, t)+rv


def steps(m, r, u, v, end):
    """Steps from r to end.  Yields r, R(r), R'(r), the integral over the step, ranges of R and R' on the step."""
    while r < end:
        C, q = majorant(m, arb(r), u, v)
        h = H0
        while not q*arb(h) <= fmpq(1, 8):
            h = h/2
        h = min(h, end-r)
        u, v, dM, U, V = taylor_step(m, arb(r), arb(h), u, v, C, q)
        r = r+h
        yield r, u, v, dM, U, V


def to_r1(m, alpha, r1):
    """R(r1), R'(r1), int_0^r1 R^2 r dr for all alpha in the ball; proves R > 0 on (0, r1], R(r1) < 1, R'(r1) < 0."""
    u, v, M = first_step(m, alpha)
    for r, u, v, dM, U, V in steps(m, H0, u, v, fmpq(r1)):
        assert U > 0
        M += dM
    assert 0 < u and u < 1 and v < 0
    return u, v, M


def verify_state(m, n, r1):
    left, right = arb(fmpq(n, 10**50)), arb(fmpq(n+1, 10**50))
    # (A) all alpha in [alpha_-, alpha_+] at once
    u, v, M = to_r1(m, left.union(right), r1)
    assert u < arb(fmpq(1, 10**10))                     # hence kappa >= kappa^2 > 1 - 10^-20
    # (B)
    ub, vb, _ = to_r1(m, left, r1)
    for rb, ub, vb, _, U, V in steps(m, fmpq(r1), ub, vb, fmpq(R_MAX)):
        assert U > 0
        if vb > 0:
            break
    assert vb > 0
    # (C)
    uc, vc, _ = to_r1(m, right, r1)
    for rc, uc, vc, _, U, V in steps(m, fmpq(r1), uc, vc, fmpq(R_MAX)):
        assert V < 0
        if uc < 0:
            break
    assert uc < 0
    # tail of the mass, Lemma 2
    kappa = (1-u*u).sqrt()
    tail = (u*u*(r1/(2*kappa)+1/(4*kappa**2))).upper()
    mass = 2*arb.pi()*(M+arb(0).union(tail))
    print(f"m = {m}:  alpha* in ({n}, {n+1}) / 10^50")
    print(f"  (A) R > 0 on (0,{r1}];  R({r1}) in {u.str(8)},  R'({r1}) in {v.str(8)}")
    print(f"  (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in {vb.str(5)} > 0 at r_- = {rb}")
    print(f"  (C) alpha_+: R' < 0 on [{r1},r_+], R(r_+) in {uc.str(5)} < 0 at r_+ = {rc}")
    print(f"  mass 2 pi int R^2 r dr in {mass.str(30)}", flush=True)
    return mass


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "certificate_vortex.json")))
    t0, mass = time.time(), {}
    assert [s["m"] for s in data["states"]] == [0, 1, 2, 3, 4]
    for s in data["states"]:
        m = s["m"]
        mass[m] = verify_state(m, int(s["n"]), s["r1"])
        assert inside(mass[m], s["mass"])
    for s in data["states"]:
        m = s["m"]
        if m:
            ratio = mass[m]/mass[0]
            k = int(ratio.mid().floor().unique_fmpz())
            assert inside(ratio, s["ratio"]) and k < ratio and ratio < k+1
            print(f"mass({m})/mass(0) in {ratio.str(25)}:  strictly between {k} and {k+1}, not an integer")
    print(f"ALL CHECKS PASSED  ({time.time()-t0:.1f} s, CPU {time.process_time():.1f} s)")
