#!/usr/bin/env python3
"""Referee check (b): third RIGOROUS verification of (A), (B), (C) and of the masses, independent of both programs.

Arithmetic: intervals (lo, hi) of MPFR numbers with directed rounding (gmpy2 contexts RoundDown / RoundUp).
Unknowns:   u and p = r u':   u' = p/r,  p' = r (u - u^3),  M' = r u^2.
Regular step [rho, rho+h] (Moore):
   a priori box: if u0 + [0,h] Pi/R in U and p0 + [0,h] R (U-U^3) in Pi, R = [rho,rho+h], then Picard's operator maps
   {(u,p) continuous with values in U x Pi} into itself, so (Schauder + uniqueness) the solution stays in U x Pi.
   Taylor polynomial of degree N-1 at rho  +  Lagrange remainder h^N * (N-th Taylor coefficient on the box U x Pi x R).
First step [0,h0] (Schauder on the integral equation (2) of CERT.md), x = r^2:
   S = { sum_{n<N} a_n x^n + g(r) x^N : g(r) in I }.  T(S) in S  iff  a_N + [0,h0^2] (I - C)/(4 (N+1)^2) in I,
   where C is the enclosure of the coefficient function of x^N in u^3.
No majorants q (Lemmas 3, 4) and no defect (Lemma 5) are used.  Failure = exception (no assert statements).
"""
import json
import sys
import time
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpfr

P = 400
gmpy2.get_context().precision = P
DN = gmpy2.context(precision=P, round=gmpy2.RoundDown)
UP = gmpy2.context(precision=P, round=gmpy2.RoundUp)
da, ds, dm, dd = DN.add, DN.sub, DN.mul, DN.div
ua, us, um, ud = UP.add, UP.sub, UP.mul, UP.div
O = mpfr(0)
ZERO = (O, O)


class Fail(Exception):
    pass


def need(cond, msg):
    if cond is not True:
        raise Fail(msg)


def pt(x):
    y = mpfr(x)
    need(y == x, "inexact conversion")
    return (y, y)


def add(a, b):
    return (da(a[0], b[0]), ua(a[1], b[1]))


def sub(a, b):
    return (ds(a[0], b[1]), us(a[1], b[0]))


def mul(a, b):
    a0, a1 = a
    b0, b1 = b
    if a0 >= 0:
        if b0 >= 0:
            return (dm(a0, b0), um(a1, b1))
        if b1 <= 0:
            return (dm(a1, b0), um(a0, b1))
        return (dm(a1, b0), um(a1, b1))
    if a1 <= 0:
        if b0 >= 0:
            return (dm(a0, b1), um(a1, b0))
        if b1 <= 0:
            return (dm(a1, b1), um(a0, b0))
        return (dm(a0, b1), um(a0, b0))
    if b0 >= 0:
        return (dm(a0, b1), um(a1, b1))
    if b1 <= 0:
        return (dm(a1, b0), um(a0, b0))
    return (min(dm(a0, b1), dm(a1, b0)), max(um(a0, b0), um(a1, b1)))


def divpos(a, b):
    """a / b for b > 0"""
    need(b[0] > 0, "division")
    lo = dd(a[0], b[1]) if a[0] >= 0 else dd(a[0], b[0])
    hi = ud(a[1], b[0]) if a[1] >= 0 else ud(a[1], b[1])
    return (lo, hi)


def dot(a, b, i0, i1, n):
    """sum_{i=i0}^{i1} a_i b_{n-i}"""
    lo = hi = O
    for i in range(i0, i1+1):
        l, h = mul(a[i], b[n-i])
        lo = da(lo, l)
        hi = ua(hi, h)
    return (lo, hi)


def inside(a, b):
    return bool(b[0] <= a[0] and a[1] <= b[1])


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


def inflate(a, rel, ab):
    w = ua(um(us(a[1], a[0]), mpfr(rel)), mpfr(ab))
    return (ds(a[0], w), ua(a[1], w))


def horner(c, t):
    y = ZERO
    for x in reversed(c):
        y = add(mul(y, t), x)
    return y


INT = [pt(n) for n in range(2000)]


def first_step(beta, h0, N):
    x = mul(pt(h0), pt(h0))
    X = (O, x[1])
    a, b, c = [beta], [], []
    for n in range(N):
        b.append(dot(a, a, 0, n, n))
        c.append(dot(a, b, 0, n, n))
        a.append(divpos(sub(a[n], c[n]), INT[4*(n+1)**2] if 4*(n+1)**2 < 2000 else pt(4*(n+1)**2)))
    aN = a[N]
    I = inflate(aN, 1e-3, abs(aN[1])*mpfr("1e-3")+mpfr(2)**(-P))
    for _ in range(50):
        at = a[:N]+[I]
        B = horner([dot(at, at, n-N, N, n) for n in range(N, 2*N+1)], X)
        bt = b[:N]+[B]
        C = horner([dot(at, bt, n-N, N, n) for n in range(N, 2*N+1)], X)
        J = add(aN, divpos(mul(X, sub(I, C)), pt(4*(N+1)**2)))
        if inside(J, I):
            break
        I = inflate(hull(I, J), 0.1, 0)
    else:
        raise Fail("first step: no inclusion")
    need(horner(at, X)[0] > 0, "zero in first step?")
    u = horner(at, x)
    p = mul(x, horner([divpos(sub(a[n], c[n]), pt(2*n+2)) for n in range(N)]+[divpos(sub(I, C), pt(2*N+2))], x))
    M = mul(x, horner([divpos(bt[n], pt(2*n+2)) for n in range(N+1)], x))
    return u, p, M


def coeffs(rho, u0, p0, N):
    u, p, m, s, g = [u0], [p0], [ZERO], [], []
    for n in range(N):
        s.append(dot(u, u, 0, n, n))
        g.append(sub(u[n], dot(u, s, 0, n, n)))
        a, b = mul(rho, g[n]), mul(rho, s[n])
        if n:
            a, b = add(a, g[n-1]), add(b, s[n-1])
        p.append(divpos(a, INT[n+1]))
        m.append(divpos(b, INT[n+1]))
        u.append(divpos(sub(p[n], mul(INT[n], u[n])), mul(rho, INT[n+1])))
    return u, p, m


def box(rho, h, u0, p0):
    """a priori enclosure of (u, p) on [rho, rho+h], or None"""
    R = (rho, ua(rho, h))
    T = (O, h)
    U, Q = u0, p0
    ok = False
    for it in range(40):
        U1 = add(u0, mul(T, divpos(Q, R)))
        Q1 = add(p0, mul(T, mul(R, sub(U, mul(mul(U, U), U)))))
        if inside(U1, U) and inside(Q1, Q):
            U, Q = U1, Q1                        # the solution stays in the image too
            if ok:
                return R, U, Q
            ok = True                            # one more tightening iteration
            continue
        if ok:
            return R, U, Q
        if not inside(U1, U):
            U = inflate(hull(U, U1), 0.1, mpfr(2)**(-P+20))
        if not inside(Q1, Q):
            Q = inflate(hull(Q, Q1), 0.25, mpfr(2)**(-P+20))
        if max(abs(U[0]), abs(U[1])) > 50:
            return None
    return None


def integrate(beta, Rend, N=70, logtol=-330):
    h0 = mpfr(1)/16
    u, p, M = first_step(beta, h0, N)
    r, zeros, steps = h0, 0, 0
    tol = mpfr(2)**logtol
    h = mpfr(1)/64
    while r < Rend:
        h = min(2*h, mpfr(1)/8)
        while True:
            hh = min(h, Rend-r)                  # exact: all r, h are multiples of 2^-20
            bx = box(r, hh, u, p)
            if bx is not None:
                R, U, Q = bx
                cb = coeffs(R, U, Q, N)
                hN = pt(hh)
                hN = (dm(O+1, O+1), um(O+1, O+1))
                for _ in range(N):
                    hN = mul(hN, pt(hh))
                rem = [mul(hN, z[N]) for z in cb]
                if max(max(abs(y[0]), abs(y[1])) for y in rem) <= tol:
                    break
            h = h/2
            need(h > mpfr(2)**-12, "step size")
        rho = pt(r)
        cu, cp, cm = coeffs(rho, u, p, N-1)
        t = pt(hh)
        u1, p1 = add(horner(cu, t), rem[0]), add(horner(cp, t), rem[1])
        dM = add(horner(cm, t), rem[2])
        need(bool(u[0] > 0 or u[1] < 0) and bool(u1[0] > 0 or u1[1] < 0), "sign at a grid point")
        if U[0] <= 0 <= U[1]:
            need(bool(Q[0] > 0 or Q[1] < 0), "u and r u' may both vanish")
            zeros += int(bool(u[0] > 0) != bool(u1[0] > 0))
        u, p, M = u1, p1, add(M, dM)
        need(mpfr(r+hh)-r == hh, "grid")
        r = r+hh
        steps += 1
    return zeros, u, p, M, steps


def job(a):
    k, m, kind, R = a
    t0 = time.time()
    den = mpfr(10**50)
    need(den == 10**50, "10^50")
    lo, hi = {"A": (m, m+1), "B": (m, m), "C": (m+1, m+1)}[kind]
    beta = (dd(mpfr(lo), den), ud(mpfr(hi), den))
    try:
        z, u, p, M, steps = integrate(beta, mpfr(R))
    except Fail as e:
        return k, kind, ("FAIL", str(e)), time.time()-t0
    return k, kind, (z, u, p, M, steps), time.time()-t0


def fmt(a, n=26):
    return f"[{a[0]:.{n}e}, {a[1]:.{n}e}]"


if __name__ == "__main__":
    data = json.load(open("copies/certificate.json"))
    shift = [int(x[6:]) for x in sys.argv[1:] if x.startswith("shift=")]      # self test: wrong data must fail
    for st in data["states"]:
        st["m"] = str(int(st["m"])+(shift[0] if shift else 0))
    want = [int(x) for x in sys.argv[1:] if "=" not in x] or [0, 1]
    jobs = [(st["zeros"], int(st["m"]), kind, R) for st in data["states"] if st["zeros"] in want
            for kind, R in (("A", st["r1"]), ("B", st["r_minus"]), ("C", st["r_plus"]))]
    res = {}
    with Pool(6) as pool:
        for k, kind, out, dt in pool.imap_unordered(job, jobs):
            res[k, kind] = out
            if out[0] == "FAIL":
                print(f"k={k} ({kind}): FAIL {out[1]}  ({dt:.0f} s)")
            else:
                print(f"k={k} ({kind}): zeros {out[0]}, u(R) in {fmt(out[1], 12)}, r u' in {fmt(out[2], 12)}, steps {out[4]} ({dt:.0f} s)")
            sys.stdout.flush()
    mass = {}
    pi = (DN.const_pi(), UP.const_pi())
    for k in want:
        z, u, p, M, _ = res[k, "A"]
        need(z == k and bool(u[0] > 0 or u[1] < 0) and bool(max(abs(u[0]), abs(u[1])) < 1), "(A)")
        need(bool((u[0] > 0 and p[1] < 0) or (u[1] < 0 and p[0] > 0)), "(A) sign of u u'")
        zb, ub, pb, _, _ = res[k, "B"]
        rm = pt(72)
        vb = divpos(pb, rm)
        sq = lambda a: mul(a, a) if (a[0] >= 0 or a[1] <= 0) else (O, max(um(a[0], a[0]), um(a[1], a[1])))
        H = add(sub(divpos(sq(vb), pt(2)), divpos(sq(ub), pt(2))), divpos(sq(sq(ub)), pt(4)))
        need(zb == k and bool(H[1] < 0), "(B)")
        need(res[k, "C"][0] >= k+1, "(C)")
        U2 = um(max(abs(u[0]), abs(u[1])), max(abs(u[0]), abs(u[1])))
        kap2 = ds(mpfr(1), ud(U2, mpfr(2)))
        kap = DN.sqrt(kap2)
        tail = um(U2, ua(ud(mpfr(24), dm(mpfr(2), kap)), ud(mpfr(1), dm(mpfr(4), kap2))))
        mass[k] = mul(mul(pt(2), pi), add(M, (O, tail)))
        print(f"k={k}: (A) (B) (C) verified; H(72) in {fmt(H, 6)};\n      mass in [{mass[k][0]:.24f}, {mass[k][1]:.24f}]")
    for k in want:
        if k and 0 in mass:
            q = divpos(mass[k], mass[0])
            n = int(gmpy2.floor(q[0]))
            need(bool(n < q[0]) and bool(q[1] < n+1), "ratio")
            print(f"ratio {k}/0 in [{q[0]:.22f}, {q[1]:.22f}]: strictly between {n} and {n+1}")
    dump = {k: [[int(t) for t in x.as_integer_ratio()] for x in mass[k]] for k in mass}
    json.dump(dump, open("out_third.json", "w"))
    print("THIRD CHECK PASSED")
