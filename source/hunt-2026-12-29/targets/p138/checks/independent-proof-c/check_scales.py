"""Exact check (Fractions) of Section 3 and of all exponent balances of PROOF.md.
Everything is piecewise linear in x = lambda_n / l_i, so it is enough to check break points and end points; where the
function is not affine between the listed points we use a fine exact grid in addition."""
from fractions import Fraction as F
import itertools

sig = F(1, 10**5)
def sigma(i): return sig * (2 - F(1, i + 1))
def phi(x): return min(F(2, 5) * x, F(11, 30) + x / 30, F(11, 20))
assert phi(F(1)) == F(2, 5) and F(11,30)+F(1,30) == F(2,5)
assert F(11,30)+F(55,10)/30 == F(11,20)
assert phi(F(46, 10)) == F(52, 100)

def eta(i, l, lam):      # l = l_i, lam = lambda_n
    return l * phi(lam / l) + sigma(i) * min(lam, F(11, 2) * l)

ok = True
def chk(name, cond):
    global ok
    if not cond:
        ok = False
        print("FAIL", name)

# scale l_0 = 1 (everything is homogeneous of degree one in (lambda, l))
L0 = F(1)
r = F(101, 100)
imax = 60
ls = [L0 * r**i for i in range(imax + 2)]
def pts(l, i):
    """break points and grid points lam >= l_0"""
    P = set()
    for ll in (ls[i], ls[i+1]):
        for x in (F(1), F(46, 10), F(55, 10)):
            P.add(ll * x)
    for j in range(0, 400):
        P.add(L0 * (1 + F(j, 40)))
    for j in range(0, 200):
        P.add(l * F(j + 1, 25))
    P |= {p + F(1, 10**9) for p in list(P)} | {p - F(1, 10**9) for p in list(P)}
    return sorted(p for p in P if p >= L0)

minmax = {}
def upd(k, v):
    a, b = minmax.get(k, (v, v))
    minmax[k] = (min(a, v), max(b, v))

for i in range(0, imax, 7):
    l, lp = ls[i], ls[i + 1]
    D = lp - l
    for lam in pts(l, i):
        e, ep = eta(i, l, lam), eta(i + 1, lp, lam)
        chk("3.1a", e <= F(40002, 100000) * lam)
        chk("3.1b", e <= F(5502, 10000) * l)
        chk("3.1 mono", ep >= e)
        if i == 0: chk("3.1c", e >= F(2, 5) * L0)
        inner = lam <= F(46, 10) * l
        innerp = lam <= F(46, 10) * lp
        tau = F(106, 100) * l - 2 * e if inner else F(0)
        taup = F(106, 100) * lp - 2 * ep if innerp else F(0)
        ups = tau + 2 * e
        if inner:
            chk("3.2 tau", tau >= F(198, 10000) * l); upd("tau/l", tau / l)
            chk("3.2 mono", taup >= tau); upd("(tau'-tau)/D", (taup - tau) / D)
            chk("3.2 inc", 2 * (ep - e) <= F(74, 100) * D)
        chk("3.3 low", ups >= F(104, 100) * l); chk("3.3 up", ups <= F(11004, 10000) * l); upd("ups/l", ups / l)
        chk("3.3 2.201", 2 * ups <= F(2201, 1000) * l)
        # beta
        b = lam - 2 * e
        chk("3.4", b >= F(1999, 10000) * lam)
        # Lemma 4.1 increments
        if lam >= lp:
            upd("inc phi-leg/D lam>=l_{i+1}", (ep - e) / D)
            chk("4.1 leg", ep - e >= F(11, 30) * D)
        if lam >= F(11, 2) * lp:
            chk("4.1 far leg", ep - e >= F(55, 100) * D)
        chk("4.1 sigma", ep - e >= (sigma(i+1) - sigma(i)) * min(lam, F(11, 2) * l))
    # (3.3) comparison of i<i'
    for ip in list(range(i + 1, min(i + 6, imax))) + [imax]:
        l2 = ls[ip]
        P = set(pts(l, i)) | set(pts(l2, ip)) | {F(46,10)*l2, F(55,10)*l2}
        for lam in P:
            def U(j, lj):
                e = eta(j, lj, lam)
                return F(106, 100) * lj if lam <= F(46, 10) * lj else 2 * e
            chk("3.3 diff", U(ip, l2) - U(i, l) >= F(7, 1000) * l); upd("(ups'-ups)/l", (U(ip, l2) - U(i, l)) / l)
            chk("3.3 vs -1", 2 * U(ip, l2) - F(16, 10) * L0 >= F(4, 10) * L0)
    # (3.4) slopes
    P = pts(l, i)
    for a, b_ in zip(P, P[1:]):
        d = (b_ - 2 * eta(i, l, b_)) - (a - 2 * eta(i, l, a))
        chk("3.4 slope", F(1999, 10000) * (b_ - a) <= d <= b_ - a)

print("ranges (floats):", {k: (float(v[0]), float(v[1])) for k, v in minmax.items()})

# exponent balances, exact
Bfac = 2200
chk("4.1: 6 legs", 6 * F(11, 30) == F(22, 10)); chk("4.1: 4 legs", 4 * F(55, 100) == F(22, 10))
chk("4.1: sigma part", sig * Bfac == F(22, 1000) == F(22, 10) / 100)
bal = {
 "6 legs at lam=l_i (norm): 12*phi(1)": -12 * phi(F(1)),
 "4 legs at 5.5: 8*.55": -8 * F(55, 100),
 "Lie series 2.06+2.2008-4.4": F(206, 100) + 2 * F(11004, 10000) - F(44, 10),
 "(7.10) 2.06-4.4": F(206, 100) - F(44, 10),
 "(7.12) chi: 2.201-2.339": F(2201, 1000) - F(2339, 1000),
 "remainder target: -4.53+4.4*1.01+0.08": -F(453, 100) + F(44, 10) * r + F(8, 100),
 "(7.4) -4.53+2.2008": -F(453, 100) + 2 * F(11004, 10000),
 "Hessian -4.53+4.4016": -F(453, 100) + 4 * F(11004, 10000),
 "Hessian i'=-1: -4.7+3.2": -F(47, 10) + F(32, 10),
 "8.1(b) -2.32+2.12": -F(232, 100) + F(212, 100),
 "8.2 2.02-2.06+0.006": 2 * r - F(206, 100) + F(6, 1000),
 "(7.6)/(7.8) -2.08+2.06": -F(208, 100) + F(206, 100),
 "7.6 inner -2.339+2.12": -F(2339, 1000) + F(212, 100),
 "9.2 inner 2.06-4.4+2.12": F(206, 100) - F(44, 10) + F(212, 100),
 "9.2 outer 2.06-4.4+2.201": F(206, 100) - F(44, 10) + F(2201, 1000),
 "9.2 far energy 2.201-4.4": F(2201, 1000) - F(44, 10),
 "9.2 i=-1: -3.2+1.6": -F(32, 10) + F(16, 10),
 "10.1: -4.4+2.2": -F(44, 10) + F(22, 10),
 "10 step1: v in U_J: -2.2+2.12": -F(22, 10) + F(212, 100),
}
for k, v in bal.items():
    print(f"{k:45s} {str(v):>14s} = {float(v):+.5f}")
    chk(k, v < 0)
# (7.2) for n newly inner at i+1: 2 eta_i(n) <= 1.0435 l_i for lam <= 4.6 l_{i+1}
m = max(2 * (phi(F(46, 10) * r) + 2 * sig * F(46, 10) * r), F(0))
print("max 2eta_i/l_i on newly inner modes:", float(m), "vs 1.06*1.01 =", float(F(106, 100) * r)); chk("7.2", m <= F(10435, 10000))
# 1-2delta_i versus the sigma gain when sigma_* lambda_0 >= 1: exp(-2/((i+1)(i+2))) <= 1-1/(4(i+2)^2)
import math
chk("delta", all(math.exp(-2/((i+1)*(i+2))) <= 1 - 1/(4*(i+2)**2) for i in range(0, 100000)))
print("2^0.01 - 1 =", 2**0.01 - 1, "<= .007")
print("ALL OK" if ok else "SOME CHECK FAILED")
