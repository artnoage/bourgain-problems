#!/usr/bin/env python3
"""
Referee's third rigorous verification of (A), (B), (C) of Lemma 2 and of the masses (independent of both programs).

Differences: independent variable x = ln r, unknowns R and S = r R_r = dR/dx, z = r^2 = exp(2x), M' = z R^2:
      R' = S,   S' = (z + m^2) R - z R^3,   z' = 2 z            (autonomous, polynomial, no 1/r)
(check: d/dx (r R_r) = r (r R_r)_r = r^2 (R_rr + R_r/r) = (r^2 + m^2) R - r^2 R^3).
Method of Moore/Picard: a box B with y0 + [0,h] F(B) contained in B is computed; then the solution stays in B on [0,h] and
      y(h) in sum_{n<=N} y_n h^n + y_{N+1}(B) h^{N+1}            (Lagrange remainder: coefficient N+1 on the box B).
Neither the majorants of Lemma 4 nor the defect bound of Lemma 5 is used.
Arithmetic: midpoint-radius with Python integers in units of 2^-P (outward rounding), no library.
Start r0 = 1/8: series of v with |a_n| <= C (q = 1), which is checked for n <= N0 and proved by induction for n > N0.
Usage: third_log.py m [n-offset] [m2-shift]          (the two last ones are for tests that must fail)
"""
import json
import math
import sys
import time
from fractions import Fraction as Fr
from operator import mul

P = 400
ONE = 1 << P
N_CORE, N_FAR = 64, 40                  # Taylor order of a step for r < 10 and for r >= 10
N0 = 60                                 # order of the series at r = 0


def down(mid, rad):
    """units 2^-2P -> 2^-P"""
    return mid >> P, (rad >> P)+2


def divi(a, k):
    return a[0]//k, -((-a[1])//k)+1


class Ser:
    """a list of intervals mid +- rad"""

    def __init__(self, *start):
        self.m, self.r, self.a, self.b = [], [], [], []
        for s in start:
            self.add(s)

    def add(self, s):
        self.m.append(s[0])
        self.r.append(s[1])
        self.a.append(abs(s[0]))
        self.b.append(abs(s[0])+s[1])

    def __getitem__(self, i):
        return self.m[i], self.r[i]


def conv(x, y, n):
    """sum_{i<=n} x_i y_{n-i} in units 2^-2P (exact midpoint, exact radius)"""
    k = n+1
    return (sum(map(mul, x.m[:k], y.m[n::-1])),
            sum(map(mul, x.a[:k], y.r[n::-1]))+sum(map(mul, x.r[:k], y.b[n::-1])))


def coefficients(R0, S0, z0, m2, order):
    """normalized Taylor coefficients 0..order of R, S, z, M (M_0 = 0)"""
    R, S, z, M, Q, E = Ser(R0), Ser(S0), Ser(z0), Ser((0, 0)), Ser(), Ser()
    for n in range(order):
        Q.add(down(*conv(R, R, n)))
        c = down(*conv(Q, R, n))
        E.add((R.m[n]-c[0], R.r[n]+c[1]))
        w = conv(z, E, n)
        s = down(w[0]+m2*(R.m[n] << P), w[1]+m2*(R.r[n] << P))
        S.add(divi(s, n+1))
        M.add(divi(down(*conv(z, Q, n)), n+1))
        R.add(divi(S[n], n+1))
        z.add(divi((2*z.m[n], 2*z.r[n]), n+1))
    return R, S, z, M


def ip(x, y):
    return down(x[0]*y[0], abs(x[0])*y[1]+x[1]*(abs(y[0])+y[1]))


def field(B, m2):
    R, S, z = B
    c = ip(ip(R, R), R)
    e = (R[0]-c[0], R[1]+c[1])
    w = ip(z, e)
    return S, (w[0]+m2*R[0], w[1]+m2*R[1]), (2*z[0], 2*z[1])


def box(y, h, m2):
    """B with y + [0,h] F(B) in B; returned is y + [0,h] F(B), which also contains the solution on [0,h]"""
    t = (h >> 1, h >> 1)
    assert t[0]*2 == h

    def picard(B):
        out = []
        for a, f in zip(y, field(B, m2)):
            p = ip(t, f)
            out.append((a[0]+p[0], a[1]+p[1]))
        return out
    B = picard(y)
    for _ in range(200):
        B = [(a, r+(r >> 3)+1024) for a, r in B]
        C = picard(B)
        if all(abs(c[0]-b[0])+c[1] <= b[1] for b, c in zip(B, C)):
            return picard(picard(C))
        B = C
    raise AssertionError("no a priori box")


def step(y, h, m2):
    """y = (R, S, z) at x -> the same at x+h, the integral of z R^2 over the step, box on the step"""
    B = box(y, h, m2)
    N = N_CORE if y[2][0] < 100*ONE else N_FAR
    co, cb = coefficients(*y, m2, N), coefficients(*B, m2, N+1)
    out = []
    for c, d in zip(co, cb):
        acc = d[N+1]
        for n in range(N, -1, -1):
            acc = (((acc[0]*h) >> P)+c.m[n], ((acc[1]*h) >> P)+2+c.r[n])
        out.append(acc)
    return out[:3], out[3], B


def start(m, a_lo, a_hi, m2shift):
    """R, S, z, M at r0 = 1/8 for all alpha in [a_lo, a_hi] (Fractions).  Everything here in exact/outward integers."""
    mid = (a_lo+a_hi)/2
    am = (mid*ONE).__floor__()
    al = (am, ((a_hi-a_lo)/2*ONE).__ceil__()+1)
    a, b = Ser(al), Ser()
    c = Ser()
    for n in range(N0+1):
        b.add(down(*conv(a, a, n)))
        c.add(down(*conv(a, b, n)))
        k = n-m
        g = (a.m[n]-(c.m[k] if k >= 0 else 0), a.r[n]+(c.r[k] if k >= 0 else 0))
        # 4(n+1)(n+1+m) = (2n+2+m)^2 - m^2; the shift is only for tests
        den = (2*n+2+m)**2-m*m-m2shift
        a.add(divi(g, den))
    C = max(a.b)                                           # |a_n| <= C for n <= N0+1 and all alpha
    # induction for n >= N0+1 with q = 1:  |a_{n+1}| <= (C + C^3 (n+1)(n+2)/2) / (4 (n+1)^2) <= C (1/(4 (N0+2)^2) + C^2 (N0+3)/(8 (N0+2)))
    Cf = Fr(C, ONE)
    assert Fr(1, 4*(N0+2)**2)+Cf**2*Fr(N0+3, 8*(N0+2)) <= 1
    x = Fr(1, 64)
    t0 = x**(N0+1)/(1-x)                                   # sum_{n>N0} x^n
    t1 = x**(N0+1)*((N0+1)*(1-x)+x)/(1-x)**2               # sum_{n>N0} n x^n
    assert Fr(al[0]-al[1], ONE) > Cf*x/(1-x)               # v > 0 on [0, r0]

    def finite(w):
        """sum_{n<=N0} (mid_n +- rad_n) w_n x^n  with rational weights, as an outward rounded interval"""
        s = sum((Fr(p) * w(n) * x**n for n, p in enumerate(a.m[:N0+1])), Fr(0))
        e = sum((Fr(p) * w(n) * x**n for n, p in enumerate(a.r[:N0+1])), Fr(0))
        return s, e
    f = Fr(1, 8)**m
    s, e = finite(lambda n: Fr(1))
    R = (f*s, f*(e+C*t0))
    s, e = finite(lambda n: Fr(2*n+m))
    S = (f*s, f*(e+C*(2*t1+m*t0)))
    s = sum((Fr(p)*Fr(1, 2*n+2*m+2)*x**n for n, p in enumerate(b.m[:N0+1])), Fr(0))
    e = sum((Fr(p)*Fr(1, 2*n+2*m+2)*x**n for n, p in enumerate(b.r[:N0+1])), Fr(0))
    M = (f*f*x*s, f*f*x*(e+Cf*C/2*t0))
    conv_ = [(u.__floor__(), w.__ceil__()+1) for u, w in (R, S, M)]
    return (conv_[0], conv_[1], (ONE >> 6, 0)), conv_[2]


def step_size(z):
    r = math.sqrt((z[0] >> (P-60))/2**60)
    h = 1/(16*max(r, 1.0)) if r < 8 else 1/(6*r)
    return int(h*4096) << (P-12)


def run(m, a_lo, a_hi, r1, goal, m2shift=0):
    m2 = m*m+m2shift
    y, M = start(m, a_lo, a_hi, m2shift)
    x, passed, steps = Fr(0), None, 0
    while True:
        if passed is None and y[2][0]-y[2][1] >= r1*r1*ONE:                    # r1' = the first grid point with r >= r1
            passed = x
            assert y[0][0]+y[0][1] < ONE and y[1][0]+y[1][1] < 0, "R(r1') < 1, R'(r1') < 0"
            if goal == "A":
                return y, M, x, steps
        h = step_size(y[2])
        y, dM, B = step(y, h, m2)
        steps += 1
        x += Fr(h, ONE)
        M = (M[0]+dM[0], M[1]+dM[1])
        r = math.sqrt(y[2][0]/ONE)
        if passed is None or goal == "B":
            assert B[0][0]-B[0][1] > 0, f"R > 0 not proved near r = {r}"
        if passed is not None:
            if goal == "B" and y[1][0]-y[1][1] > 0:
                return y, r, passed, steps
            if goal == "C":
                assert B[1][0]+B[1][1] < 0, f"R' < 0 not proved near r = {r}"
                if y[0][0]+y[0][1] < 0:
                    return y, r, passed, steps
        assert r < 120, "not decided"


def pi_bounds():
    """Machin: pi = 16 atan(1/5) - 4 atan(1/239), alternating series"""
    def atan(k):
        s = sum(Fr((-1)**n, (2*n+1)*k**(2*n+1)) for n in range(60))
        return (s, s+Fr(1, 121*k**121))
    a, b = atan(5), atan(239)
    return 16*a[0]-4*b[1], 16*a[1]-4*b[0]


def verify(m, off=0, m2shift=0):
    t = time.process_time()
    st = json.load(open("copies/certificate_vortex.json"))["states"][m]
    assert st["m"] == m
    n, r1 = int(st["n"])+off, st["r1"]
    lo, hi = Fr(n, 10**50), Fr(n+1, 10**50)
    y, M, xA, k1 = run(m, lo, hi, r1, "A", m2shift)
    yb, rb, xB, k2 = run(m, lo, lo, r1, "B", m2shift)
    yc, rc, xC, k3 = run(m, hi, hi, r1, "C", m2shift)
    assert xA == xB == xC                                                      # the same r1' in (A), (B), (C)
    U = Fr(y[0][0]+y[0][1], ONE)
    r1u = Fr(math.isqrt((y[2][0]+y[2][1])*ONE)+1, ONE)                         # r1' <= r1u
    tail = U*U*(r1u/2+Fr(1, 4))/(1-U*U)
    p = pi_bounds()
    mass = (2*p[0]*Fr(M[0]-M[1], ONE), 2*p[1]*(Fr(M[0]+M[1], ONE)+tail))
    f = lambda q, up: (lambda s: f"{s//10**24}.{s%10**24:024d}")((q*10**24).__ceil__() if up else (q*10**24).__floor__())
    claim = [Fr(s) for s in st["mass"]]
    sci = lambda v: f"{v[0]/ONE:.9e} +/- {max(v[1], 1)/ONE:.1e}"
    print(f"m = {m} n = {n}: r1' = {float(r1u):.5f}, R(r1') = {sci(y[0])}, r1'R'(r1') = {sci(y[1])}")
    print(f"   (B) R'(r_-) > 0 at r_- = {rb:.4f}: r R' = {sci(yb[1])};  (C) R(r_+) < 0 at r_+ = {rc:.4f}: R = {sci(yc[0])}")
    print(f"   mass in [{f(mass[0], 0)}, {f(mass[1], 1)}], inside the claimed interval: {claim[0] < mass[0] and mass[1] < claim[1]}"
          f"   ({k1}+{k2}+{k3} steps, {time.process_time()-t:.1f} s)", flush=True)
    return mass


if __name__ == "__main__":
    m = int(sys.argv[1])
    off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    shift = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    try:
        v = verify(m, off, shift)
        json.dump([str(v[0]), str(v[1])], open(f"out_third_{m}.json" if not (off or shift) else "/dev/null", "w"))
    except AssertionError as e:
        print(f"m = {m} offset {off} m2shift {shift}: REJECTED: {e}", flush=True)
        sys.exit(1)
