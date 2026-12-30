#!/usr/bin/env python3
"""Referee: independent RIGOROUS verification of (A), (B), (C) and of the masses for d = 3, 4 (certificate_d34.json).

Arithmetic: MPFR intervals with directed rounding (functions of third_picard.py).  Unknowns u and q = r u':
      u' = q/r,    q' = r (u - f(u)) - (d-2) q/r,    M' = u^2 r^(d-1),      f(u) = |u|^(4/d) u.
Only Lemmas 1 and 2 of CERT_d34.md are used, not Lemmas 3 and 4 (no defect, no polynomial Z, no a priori bound m_0).
First step [0,h0], h0 = 2^-6: polynomial in r^2 plus r^(2 N0) [e], Schauder for the integral equation (2), see first_step.
Regular step: a priori box U x Q with U > 0 (Picard inclusion), Taylor polynomial at rho + Lagrange remainder on the box
   (f is analytic on U > 0).  So u has no zero in the step.
Crossing step (|u| small): Picard box with 0 in U, Q < 0; second order Taylor formula (u'' and q'' are continuous since f is C^1).
   u > 0 at the left end, u < 0 at the right end, u' < 0: exactly one zero.
Failure = exception.
"""
import json
import sys
import time
from math import comb, factorial
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpfr
import third_picard as t3
from third_picard import (DN, UP, da, ua, ds, us, dm, um, dd, ud, O, ZERO, Fail, need, pt, add, sub, mul, divpos, dot, inside, hull,
                          inflate, horner)

P1P2 = {2: (3, 1), 3: (7, 3), 4: (2, 1)}                    # p = 1 + 4/d
N = 48
N0 = 32
TOL = mpfr(2)**-200


def f_point(x, d, C):
    """u^p for u = x >= 0 in the context C (DN or UP); monotone operations, so the bound has the right direction"""
    if d == 2:
        return C.mul(C.mul(x, x), x)
    if d == 3:
        return C.mul(C.mul(x, x), C.cbrt(x))
    return C.mul(x, x)


def f(U, d):
    """enclosure of f on the interval U (f is odd and increasing)"""
    lo = f_point(U[0], d, DN) if U[0] >= 0 else -f_point(-U[0], d, UP)
    hi = f_point(U[1], d, UP) if U[1] >= 0 else -f_point(-U[1], d, DN)
    return (lo, hi)


def scale(a, w):
    """integer w times interval"""
    return (dm(a[0], w), um(a[1], w)) if w >= 0 else (dm(a[1], w), um(a[0], w))


def coeffs(d, rho, u0, q0, n_max):
    """Taylor coefficients of u, q, M at points of rho with values in u0 (> 0), q0: orders 0..n_max"""
    p1, p2 = P1P2[d]
    u, q, m, z, g, s = [u0], [q0], [ZERO], [], [], []
    rho2 = mul(rho, rho)
    w = [mul(pt(comb(d-1, j)), power(rho, d-1-j)) for j in range(d)]
    for n in range(n_max):
        s.append(dot(u, u, 0, n, n))
        if n == 0:
            z.append(f(u0, d))
        elif d == 4:
            z.append(s[n])
        elif d == 2:
            z.append(dot(u, s, 0, n, n))
        else:
            lo = hi = O
            for i in range(1, n+1):
                l, h = mul(scale(u[i], p1*i-p2*(n-i)), z[n-i])
                lo, hi = da(lo, l), ua(hi, h)
            z.append(divpos((lo, hi), scale(u0, p2*n)))
        g.append(sub(u[n], z[n]))
        r_ = mul(rho2, g[n])
        if n >= 1:
            r_ = add(r_, scale(mul(rho, g[n-1]), 2))
        if n >= 2:
            r_ = add(r_, g[n-2])
        den = scale(rho, n+1)
        q.append(divpos(sub(r_, scale(q[n], n+d-2)), den))
        u.append(divpos(sub(q[n], scale(u[n], n)), den))
        a = ZERO
        for j in range(min(n, d-1)+1):
            a = add(a, mul(w[j], s[n-j]))
        m.append(divpos(a, pt(n+1)))
    return u, q, m


def power(a, n):
    y = pt(1)
    for _ in range(n):
        y = mul(y, a)
    return y


def box(d, rho, h, u0, q0, positive):
    """Picard inclusion on [rho,rho+h]; None if not found"""
    R, T = (rho, ua(rho, h)), (O, h)
    U, Q = u0, q0
    ok = 0
    for _ in range(60):
        qr = divpos(Q, R)
        U1 = add(u0, mul(T, qr))
        Q1 = add(q0, mul(T, sub(mul(R, sub(U, f(U, d))), scale(qr, d-2))))
        if inside(U1, U) and inside(Q1, Q):
            U, Q = U1, Q1
            ok += 1
            if ok == 3:
                break
            continue
        if ok:
            break
        if not inside(U1, U):
            U = inflate(hull(U, U1), 0.1, mpfr(2)**-380)
        if not inside(Q1, Q):
            Q = inflate(hull(Q, Q1), 0.25, mpfr(2)**-380)
        if U[1] > 1000 or U[0] < -1000:
            return None
    if not ok or (positive and not U[0] > 0):
        return None
    return R, U, Q


def powcoeffs(a, n_max, d):
    """Taylor coefficients 0..n_max of f(P) = P^p from those of P (a[0] > 0; missing ones are 0)"""
    p1, p2 = P1P2[d]
    z = [f(a[0], d)]
    for n in range(1, n_max+1):
        y = ZERO
        for i in range(1, min(n, len(a)-1)+1):
            y = add(y, mul(scale(a[i], p1*i-p2*(n-i)), z[n-i]))
        z.append(divpos(y, scale(a[0], p2*n)))
    return z


def first_step(d, beta, h0):
    """[0,h0], x = r^2: u in S = { P(x) + x^N0 [e] }, P = sum_{n<N0} a_n x^n with the exact coefficients a_n(beta) (enclosures).
    The operator (2) maps S into S (checked) and is compact on C[0,h0], so it has a fixed point in S (Schauder); (2) has only one
    solution (Lemma 1), so u is in S.  f(P + eps x^N0) = sum_{n<N0} z_n x^n + x^N0 (F_N0(xi) + f'(.) eps), F_N0(xi) = Taylor
    coefficient of f(P(x)) at xi in X = [0,h0^2]."""
    p1, p2 = P1P2[d]
    x1 = pt(dm(h0, h0))
    need(dm(h0, h0) == um(h0, h0), "h0^2")
    X = (O, x1[1])
    a = [beta]
    for n in range(N0):
        z = powcoeffs(a, n, d)
        a.append(divpos(sub(a[n], z[n]), pt((2*n+2)*(2*n+d))))
    z = powcoeffs(a[:N0], N0-1, d)
    P = a[:N0]
    Px = [horner([scale(P[j], comb(j, i)) for j in range(i, N0)], X) for i in range(N0)]          # Taylor coefficients of P at xi in X
    need(bool(Px[0][0] > 0), "P > 0")
    FN = powcoeffs(Px, N0, d)[N0]
    xN = power(X, N0)
    e = inflate(a[N0], 0.5, mpfr(2)**-380)
    for _ in range(30):
        V = add(Px[0], mul(xN, e))
        need(bool(V[0] > 0), "zero in the first step")
        c = {2: mul(V, V), 3: (dm(V[0], DN.cbrt(V[0])), um(V[1], UP.cbrt(V[1]))), 4: V}[d]            # V^(p-1)
        E = add(FN, mul(divpos(scale(c, p1), pt(p2)), e))
        e1 = add(a[N0], mul(X, divpos(sub(e, E), pt((2*N0+2)*(2*N0+d)))))
        if inside(e1, e):
            break
        e = inflate(hull(e, e1), 0.5, mpfr(2)**-380)
    else:
        raise Fail("first step")
    u = add(horner(P, x1), mul(power(x1, N0), e1))
    q = add(mul(x1, horner([divpos(sub(P[n], z[n]), pt(2*n+d)) for n in range(N0)], x1)),
            mul(power(x1, N0+1), divpos(sub(e, E), pt(2*N0+d))))
    sq = [ZERO]*(2*N0-1)
    for i in range(N0):
        for j in range(N0):
            sq[i+j] = add(sq[i+j], mul(P[i], P[j]))
    hd = power(pt(h0), d)
    M = add(mul(hd, horner([divpos(sq[n], pt(2*n+d)) for n in range(2*N0-1)], x1)),
            mul(mul(hd, power(x1, N0)), divpos(mul(e, add(V, Px[0])), pt(2*N0+d))))
    return u, q, M


def mag(a):
    return max(abs(a[0]), abs(a[1]))


def integrate(d, beta, Rend):
    h0 = mpfr(2)**-6
    u, q, M = first_step(d, beta, h0)
    r, zeros, sign, steps = h0, 0, 1, 0
    h = mpfr(2)**-10
    p1, p2 = P1P2[d]
    while r < Rend:
        steps += 1
        need(bool(u[0] > 0), "sign at a grid point")
        rho = pt(r)
        if q[1] < 0 and (u[1] < mpfr(2)**-66 or (u[1] < mpfr(2)**-40 and u[1]-u[0] > u[0]/8)):
            # crossing step: h = power of two >= 2 |u/u'|
            hh = mpfr(2)**-90
            while hh < 2*u[1]*r/(-q[1]):
                hh = 2*hh
            bx = box(d, r, hh, u, q, False)
            need(bx is not None, "crossing box")
            R, U, Q = bx
            need(bool(Q[1] < 0), "u' < 0 on the crossing step")
            t, t2 = pt(hh), divpos((dm(hh, hh), um(hh, hh)), pt(2))
            qr = divpos(Q, R)
            F = sub(U, f(U, d))
            upp = sub(F, scale(divpos(qr, R), d-1))                                   # u'' = u - f(u) - (d-1) u'/r
            c = mag(U)
            fp = um(ud(mpfr(p1), mpfr(p2)), {2: um(c, c), 3: um(c, UP.cbrt(c)), 4: c}[d])       # |f'| = p |u|^(p-1)
            q1box = sub(mul(R, F), scale(qr, d-2))                                    # q'
            qpp = sub(add(F, mul(R, mul(qr, (ds(mpfr(1), fp), mpfr(1))))), scale(divpos(sub(q1box, qr), R), d-2))   # q''
            qp = sub(mul(rho, sub(u, f(u, d))), scale(divpos(q, rho), d-2))
            u1 = add(add(u, mul(t, divpos(q, rho))), mul(t2, upp))
            q1 = add(add(q, mul(t, qp)), mul(t2, qpp))
            need(bool(u1[1] < 0), "u < 0 after the crossing step")
            M = add(M, mul(t, mul((O, um(c, c)), power(R, d-1))))
            zeros += 1
            sign = -sign
            u, q = (-u1[1], -u1[0]), (-q1[1], -q1[0])
        else:
            h = min(4*h, mpfr(1)/4)
            stiff = p1*f_point(u[1], d, UP)/u[1]/p2+1                                  # choice of h only
            while 6*h*h*stiff > 1 or 3*h > r or (q[0] < 0 and -3*h*q[0] > r*u[0]):
                h = h/2
            while True:
                hh = min(h, Rend-r)
                bx = box(d, r, hh, u, q, True)
                if bx is not None:
                    cb = coeffs(d, *bx, N)
                    hN = power(pt(hh), N)
                    rem = [mul(hN, z[N]) for z in cb]
                    if max(mag(y) for y in rem) <= TOL:
                        break
                h = h/2
                need(bool(h > mpfr(2)**-90), "step size")
            cu, cq, cm = coeffs(d, rho, u, q, N-1)
            t = pt(hh)
            u, q, M = add(horner(cu, t), rem[0]), add(horner(cq, t), rem[1]), add(M, add(horner(cm, t), rem[2]))
        need(mpfr(r+hh)-r == hh and mpfr(r+hh)-hh == r, "grid")
        r = r+hh
    need(r == Rend and bool(u[0] > 0), "end point")
    return zeros, sign, u, q, M, steps


def job(a):
    d, k, m, unit, kind, R = a
    t0 = time.time()
    den = mpfr(unit)
    need(den == unit, "unit")
    lo, hi = {"A": (m, m+1), "B": (m, m), "C": (m+1, m+1)}[kind]
    beta = (dd(mpfr(lo), den), ud(mpfr(hi), den))
    try:
        return d, k, kind, integrate(d, beta, mpfr(R)), time.time()-t0
    except Fail as e:
        return d, k, kind, ("FAIL", str(e)), time.time()-t0


def tail_bound(d, U, r1):
    """Lemma 2, (4), rounded up; U = upper bound of |u(r1)|"""
    p1, p2 = P1P2[d]
    x = {2: um(U, U), 3: um(U, UP.cbrt(U)), 4: U}[d]                                 # U^(p-1)
    kap = DN.sqrt(ds(mpfr(1), ud(um(mpfr(2*p2), x), mpfr(p1+p2))))                    # 2/(p+1) = 2 p2/(p1+p2)
    s = O
    for j in range(d):
        k2 = mpfr(1)
        for _ in range(j+1):
            k2 = dm(k2, dm(mpfr(2), kap))
        s = ua(s, ud(mpfr(comb(d-1, j)*factorial(j)*r1**(d-1-j)), k2))
    return um(um(U, U), s)


if __name__ == "__main__":
    data = json.load(open("copies/certificate_d34.json"))
    shift = [int(x[6:]) for x in sys.argv[1:] if x.startswith("shift=")]
    sel = [tuple(int(y) for y in x.split(",")) for x in sys.argv[1:] if "=" not in x]
    states = [s for s in data["states"] if not sel or (s["d"], s["zeros"]) in sel]
    unit = 10**data["digits"]
    jobs = [(s["d"], s["zeros"], int(s["m"])+(shift[0] if shift else 0), unit, kind, R) for s in states
            for kind, R in (("A", s["r1"]), ("B", s["r_minus"]), ("C", s["r_plus"]))]
    res = {}
    with Pool(8) as pool:
        for d, k, kind, out, dt in pool.imap_unordered(job, jobs):
            res[d, k, kind] = out
            if out[0] == "FAIL":
                print(f"d={d} k={k} ({kind}): FAIL {out[1]} ({dt:.0f} s)")
            else:
                z, sg, u, q, M, n = out
                print(f"d={d} k={k} ({kind}): zeros {z}, {'+' if sg > 0 else '-'}u(R) in [{u[0]:.10e}, {u[1]:.10e}], steps {n} ({dt:.0f} s)")
            sys.stdout.flush()
    pi = (DN.const_pi(), UP.const_pi())
    mass = {}
    for s in states:
        d, k, r1 = s["d"], s["zeros"], s["r1"]
        for kind in "ABC":
            need(res[d, k, kind][0] != "FAIL", f"d={d} k={k} ({kind})")
        z, sg, u, q, M, _ = res[d, k, "A"]                       # u > 0 here is |u|
        need(z == k and bool(u[0] > 0) and bool(u[1] < 1) and bool(q[1] < 0), f"(A) d={d} k={k}")
        z, sg, ub, qb, _, _ = res[d, k, "B"]
        v = divpos(qb, pt(s["r_minus"]))
        v2 = mul(v, v) if (v[0] > 0 or v[1] < 0) else (O, um(mag(v), mag(v)))
        p1, p2 = P1P2[d]
        H = add(sub(divpos(v2, pt(2)), divpos(mul(ub, ub), pt(2))), divpos(scale(mul(ub, f(ub, d)), p2), pt(p1+p2)))
        need(z == k and bool(H[1] < 0), f"(B) d={d} k={k}")
        need(res[d, k, "C"][0] >= k+1, f"(C) d={d} k={k}")
        S = {2: scale(pi, 2), 3: scale(pi, 4), 4: scale(mul(pi, pi), 2)}[d]
        mass[d, k] = mul(S, add(M, (O, tail_bound(d, u[1], r1))))
        print(f"d={d} k={k}: (A) (B) (C) verified; H({s['r_minus']}) in [{H[0]:.6e}, {H[1]:.6e}]; mass in [{mass[d, k][0]:.18f}, {mass[d, k][1]:.18f}]")
    for (d, k) in sorted(mass):
        if k and (d, 0) in mass:
            y = divpos(mass[d, k], mass[d, 0])
            n = int(gmpy2.floor(y[0]))
            need(bool(n < y[0]) and bool(y[1] < n+1), "ratio")
            print(f"d={d}: ratio {k}/0 in [{y[0]:.18f}, {y[1]:.18f}]: strictly between {n} and {n+1}")
    if not shift:
        json.dump({f"{d},{k}": [[int(y) for y in x.as_integer_ratio()] for x in mass[d, k]] for d, k in mass}, open("out_third_d34.json", "w"))
    print("THIRD CHECK (d = 3, 4) PASSED")
