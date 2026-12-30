#!/usr/bin/env python3
"""Own certificate for Lemma A.4 (sign), with ball arithmetic (Arb via python-flint), by a method different from the paper:
 - z, alpha, eta are enclosed on small t-intervals by rigorous integration at the end points + monotonicity in t
   (z, alpha increasing, eta decreasing: signs of the integrands of the derivatives);
 - the inequality is checked directly for both signs of T, on a subdivision of (t, s/(1+s)), s = sqrt(y);
   N(s) = (1+s^2) W M - d (V +- s T)^2 is divisible by s^2; N(s)/s^2 is a polynomial of degree 8 in s,
   homogenised with s = v/(1-v):  (1-v)^8 * N(s)/s^2 > 0 for v in [0,1].
"""
from flint import arb, acb, ctx, fmpq, arb_poly, fmpz
import sys, time
ctx.prec = 100
KA = arb(fmpq(2, 25))
PI = arb.pi()
SIG = 4 - PI

def integ(f):
    v = acb.integral(lambda s, _: f(s), 0, 1)
    assert v.imag.contains(0)
    return v.real

def rho(l):
    return l*(1 - l)/(1 + l)**2

def Z(t):
    return integ(lambda s: 4*rho(s*s)*(1 + t)/(1 + s*s*t))
def AL(t):
    return integ(lambda s: 8*rho(s*s)*(3 + t - s*s*(1 - t))/((1 + s*s)*(1 + s*s*t)))
def ET(t):
    return integ(lambda s: 4*rho(s*s)*(5 + s*s)*(1 - s*s)/((1 + s*s)*(1 + s*s*t)))

# sanity: table of values
print("z(0) ok ", (Z(arb(0)) - (2*PI - 6)).contains(0), " al(1) ok", (AL(arb(1)) - arb(fmpq(4, 3))).contains(0),
      " eta(1) ok", (ET(arb(1)) - (arb(fmpq(16, 3)) - 3*PI/2)).contains(0))

def hull(a, b):
    return a.union(b)

def coeffs(t, z, al, eta):
    """coefficients of W, M, V, T/x in y, and j"""
    q = 1 + t
    d = (1 - t)/2
    m = q*z
    beta = 2 - z
    v = 6*t*t - 2*t - 1
    j0 = 2 + al + (1 - 3*t)*z/q
    j = j0 + KA*v
    g = 2 + 3*(1 + 5*t)*z/q + (2 - 4*t)*eta
    c = al + 3*KA*(1 - t*t)/2
    W = [c, al + g - j0 + KA*((-9*t*t + 18*t - 15)/2 - v), g - j0 + KA*(3*t*t - t - 2 - 2*v)]
    M = [d*c, 2*SIG - 2*KA*q**3, SIG + m + KA*q*(t*t + 14*t + 1)/4]
    V = [c, 2*beta + KA*(2*t*t - 9*t - 9), 2*beta - al + KA*(7*t*t + 6*t + 3)/2]
    T = [arb(0), 2*eta - KA*(19*t + 13), 2*eta - KA*(7*t + 1)]
    return j, d, W, M, V, T

def polymul(p, q):
    r = [arb(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for k, b in enumerate(q):
            r[i + k] = r[i + k] + a*b
    return r

def in_s(p):   # polynomial in y -> polynomial in s
    r = []
    for i, a in enumerate(p):
        r += [a, arb(0)]
    return r[:-1]

NT = 200
mins = dict(j=1e9, M1=1e9, M2=1e9, V0=1e9, V1=1e9, V2=1e9, N=1e9)
t0 = time.time()
zs = [Z(arb(fmpq(i, NT))) for i in range(NT + 1)]
als = [AL(arb(fmpq(i, NT))) for i in range(NT + 1)]
ets = [ET(arb(fmpq(i, NT))) for i in range(NT + 1)]
print("integrals done", time.time() - t0)

def low(a):
    return float(a.lower())

def check_v(P, lo, hi, depth):
    """P: list of coefficients of N/s^2 in s (degree 8). Show sum P_i v^i (1-v)^(8-i) > 0 on [lo,hi]."""
    v = hull(arb(lo), arb(hi))
    w = 1 - v
    val = arb(0)
    n = len(P) - 1
    # centered evaluation in v: use Bernstein-like direct evaluation
    for i, a in enumerate(P):
        val += a*v**i*w**(n - i)
    if val > 0:
        return low(val)
    if depth == 0:
        raise RuntimeError("not verified at v in [%s,%s]" % (lo, hi))
    mid = (lo + hi)/2
    return min(check_v(P, lo, mid, depth - 1), check_v(P, mid, hi, depth - 1))

for i in range(NT):
    t = hull(arb(fmpq(i, NT)), arb(fmpq(i + 1, NT)))
    z = hull(zs[i], zs[i + 1]); al = hull(als[i], als[i + 1]); eta = hull(ets[i], ets[i + 1])
    j, d, W, M, V, T = coeffs(t, z, al, eta)
    for n, a in (("j", j), ("M1", M[1]), ("M2", M[2]), ("V0", V[0]), ("V1", V[1]), ("V2", V[2])):
        assert a > 0, (n, i)
        mins[n] = min(mins[n], low(a))
    x = t.sqrt() if i > 0 else hull(arb(0), arb(fmpq(1, NT)).sqrt())
    WM = polymul(in_s(W), in_s(M))
    lhs = polymul([arb(1), arb(0), arb(1)], WM)
    for sign in (1, -1):
        sT = [arb(0)] + [sign*x*a for a in in_s(T)]          # s * T
        R = [ (in_s(V)[k] if k < 5 else arb(0)) + (sT[k] if k < len(sT) else arb(0)) for k in range(6)]
        RR = polymul(R, R)
        N = [ (lhs[k] if k < len(lhs) else arb(0)) - d*(RR[k] if k < len(RR) else arb(0)) for k in range(11)]
        # exact zeros: N_0 = c*dc - d c^2 = 0,  N_1 = 0
        assert N[0].contains(0) and N[1].contains(0)
        P = N[2:]
        val = check_v(P, 0.0, 1.0, 30)
        mins["N"] = min(mins["N"], val)
print("lower bounds:", mins, " time", time.time() - t0)
print("CERTIFIED: j>0, M>0, V>0 and r W M > d (V + sqrt(y)|T|)^2 for all t in [0,1], y>0")
