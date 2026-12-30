"""Exact test (rational arithmetic) of Section 3.2 and of Lemma 3 of NOTE-LATTICE-WITHOUT-PARAMETERS.md.

Three sites, V arbitrary rational, b = (1,-3/2,2) of different signs, a coupling P in which every |q_j|-exponent is even, so that
the expansion at xi is a finite polynomial in y and everything is an exact finite sum over e^{i l theta} y^m with
coefficients in Q(i).  The parameter v is fixed (the eta-dependence plays no role for the algebra).

Checked exactly:
  (A) {N0,F} = -sum (V+v) d_theta F, homological equation, reality of F^(p), Z^(p);
  (B) sum_{n<=K} ad_F^n H_*/n! = N0 + Z + T',  T' = the sum of ALL terms of order p > K of the finite sum (list by orders);
  (C) the ranges |l| <= p L1 of Y^(p).
Checked in floating point (DOP853):
  (D) the equations (3.5) of H_* are i dq/dt = dH/dqbar in the coordinates (3.4), also for b_j < 0;
  (E) H_* o phi_F^1 = N0 + Z + T' + int_0^1 (1-t)^K/K! T'' o phi_F^t dt.
"""
from fractions import Fraction as Fr
from itertools import product
from math import factorial
import sys, time
import numpy as np
from scipy.integrate import solve_ivp

MODE = sys.argv[1] if len(sys.argv) > 1 else "two"
n = {"two": 2, "three": 3}[MODE]
class CQ:
    __slots__ = ("re", "im")
    def __init__(s, re=0, im=0): s.re = Fr(re); s.im = Fr(im)
    def __add__(a, b): return CQ(a.re + b.re, a.im + b.im)
    def __sub__(a, b): return CQ(a.re - b.re, a.im - b.im)
    def __mul__(a, b): return CQ(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)
    def zero(a): return a.re == 0 and a.im == 0
    def conj(a): return CQ(a.re, -a.im)
    def div(a, b):
        d = b.re * b.re + b.im * b.im
        return a * CQ(b.re / d, -b.im / d)
    def __eq__(a, b): return a.re == b.re and a.im == b.im
    def c(a): return complex(float(a.re), float(a.im))

def add(F, G, c=Fr(1)):
    H = dict(F)
    for k, x in G.items():
        y = H.get(k, CQ()) + x * CQ(c)
        if y.zero(): H.pop(k, None)
        else: H[k] = y
    return H

def scal(F, c): return {k: x * CQ(c) for k, x in F.items()}

I = [Fr(1, 40), Fr(1, 50), Fr(1, 60)][:n]
V = [Fr(3, 7), Fr(3, 7), Fr(3, 7)][:n]            # all V_j equal: the linear part is completely resonant for l with sum l = 0
b = [Fr(1), Fr(-3, 2), Fr(2)][:n]
xi = [Fr(9, 10), Fr(7, 10), Fr(11, 10)][:n]
v = [b[j] * xi[j] for j in range(n)]

def PB(F, G):
    """{F,G} = sum_k I_k^-1 (d_theta_k F d_y_k G - d_y_k F d_theta_k G)"""
    H = {}
    for (l, m), x in F.items():
        for (l2, m2), y in G.items():
            for k in range(n):
                c = l[k] * m2[k] - m[k] * l2[k]
                if c == 0: continue
                mm = [m[i] + m2[i] for i in range(n)]; mm[k] -= 1
                key = (tuple(l[i] + l2[i] for i in range(n)), tuple(mm))
                z = H.get(key, CQ()) + x * y * CQ(0, Fr(c) / I[k])
                if z.zero(): H.pop(key, None)
                else: H[key] = z
    return H
def ad(F, G): return PB(G, F)                  # ad_F G = {G,F}

def mul(F, G):
    H = {}
    for (l, m), x in F.items():
        for (l2, m2), y in G.items():
            key = (tuple(l[i] + l2[i] for i in range(n)), tuple(m[i] + m2[i] for i in range(n)))
            z = H.get(key, CQ()) + x * y
            if z.zero(): H.pop(key, None)
            else: H[key] = z
    return H
O = (0,) * n
def unit(j): return tuple(1 if i == j else 0 for i in range(n))
def Jpow(j, p):
    F = {(O, O): CQ(1)}
    lin = {(O, O): CQ(xi[j]), (O, unit(j)): CQ(I[j])}
    for _ in range(p): F = mul(F, lin)
    return F
def cosl(l):  # 2 cos(l.theta)
    return {(tuple(l), O): CQ(1), (tuple(-x for x in l), O): CQ(1)}

lam = Fr(1, 200)
# real couplings, all exponents of |q_j| even:
#   |q0|^2|q1|^2 (q0^2 q1bar^2 + cc),  |q2|^2 (q1^2 q2^2 + cc),  |q0|^2 (q0^4+cc), |q1|^2 |q2|^2 (q1^2 q2bar^2 + cc), q0^2 q1^2 q2bar^4 + cc
terms = {'two': [((1, 1), (2, -2)), ((1, 1), (2, 2)), ((1, 0), (2, 0))],
         'three': [((1, 1, 0), (2, -2, 0)), ((0, 1, 1), (0, 2, 2))]}[MODE]
P = {}
for (p, l) in terms:
    t = {(O, O): CQ(1)}
    for j in range(n): t = mul(t, Jpow(j, p[j]))
    P = add(P, scal(mul(t, cosl(l)), lam))
quart = {}
for j in range(n): quart = add(quart, {(O, tuple(2 * x for x in unit(j))): CQ(b[j] * I[j] ** 2 / 2)})
Pst = add(quart, P)
N0 = {(O, unit(j)): CQ((V[j] + v[j]) * I[j]) for j in range(n)}
Hst = add(N0, Pst)

def real(F): return all(F.get((tuple(-x for x in l), m), CQ()) == x.conj() for (l, m), x in F.items())
def dom(l): return sum(Fr(l[j]) * (V[j] + v[j]) for j in range(n))

K = {'two': 3, 'three': 2}[MODE]
Fp, Zp, Yp = {}, {}, {}
def comps(total, parts):
    if parts == 0:
        if total == 0: yield ()
        return
    for a in range(1, total - parts + 2):
        for rest in comps(total - a, parts - 1): yield (a,) + rest
memo = {}
def adchain(ps, G):
    if not ps: return G
    key = (ps, id(G))
    if key not in memo: memo[key] = ad(Fp[ps[0]], adchain(ps[1:], G))
    return memo[key]
for p in range(1, K + 1):
    Y = {}
    for nn in range(2, p + 1):
        for ps in comps(p, nn): Y = add(Y, adchain(ps, N0), Fr(1, factorial(nn)))
    for nn in range(0, p):
        for ps in comps(p - 1, nn): Y = add(Y, adchain(ps, Pst), Fr(1, factorial(nn)))
    if p == 1: assert Y == Pst
    Yp[p] = Y
    Zp[p] = {k: x for k, x in Y.items() if k[0] == O}
    Fp[p] = {k: x.div(CQ(0, dom(k[0]))) for k, x in Y.items() if k[0] != O}
    # homological equation and {N0,F}=Z-Y
    assert add(ad(Fp[p], N0), add(Zp[p], Y, -1), -1) == {}
    assert real(Y) and real(Zp[p]) and real(Fp[p])
    print("%.0fs" % time.process_time(), "p =", p, " #Y =", len(Y), " max|l| =", max(sum(map(abs, l)) for (l, m) in Y))
F, Z = {}, {}
for p in range(1, K + 1): F = add(F, Fp[p]); Z = add(Z, Zp[p])

# LHS of (3.11) without the integral
S, G = {}, Hst
for nn in range(0, K + 1):
    S = add(S, G, Fr(1, factorial(nn)))
    G = ad(F, G)
T2 = G                                         # T'' = ad_F^{K+1} H_*
# T' from the list of all terms of order > K in the finite sum
T1 = {}; orders = {}
for nn in range(0, K + 1):
    for ps in product(range(1, K + 1), repeat=nn):
        o = sum(ps)
        if nn >= 1 and o > K:
            T1 = add(T1, adchain(ps, N0), Fr(1, factorial(nn))); orders[o] = orders.get(o, 0) + 1
        if o + 1 > K:
            T1 = add(T1, adchain(ps, Pst), Fr(1, factorial(nn))); orders[o + 1] = orders.get(o + 1, 0) + 1
diff = add(add(add(S, N0, -1), Z, -1), T1, -1)
print("(B) exact identity sum_{n<=K} ad^n H/n! = N0 + Z + T' :", diff == {}, "  orders in T':", dict(sorted(orders.items())))
print("    real:", real(T1), real(T2), " sizes:", len(T1), len(T2))

# ---------- floating point parts ----------
def compile_(F):
    ls = np.array([k[0] for k in F]); ms = np.array([k[1] for k in F]); cs = np.array([x.c() for x in F.values()])
    return ls, ms, cs
def ev(C, th, y):
    ls, ms, cs = C
    return float(np.real(np.sum(cs * np.exp(1j * ls @ th) * np.prod(y[None, :] ** ms, axis=1))))
Ifl = np.array([float(x) for x in I])
def rhs(C):
    ls, ms, cs = C
    def f(t, x):
        th, y = x[:n], x[n:]
        e = cs * np.exp(1j * ls @ th)
        ym = np.prod(y[None, :] ** ms, axis=1)
        out = np.empty(2 * n)
        for k in range(n):
            mk = ms.copy(); mk[:, k] = np.maximum(ms[:, k] - 1, 0)
            dy = np.real(np.sum(e * ms[:, k] * np.prod(y[None, :] ** mk, axis=1)))
            dth = np.real(np.sum(e * 1j * ls[:, k] * ym))
            out[k] = dy / Ifl[k]; out[n + k] = -dth / Ifl[k]
        return out
    return f
CF, CH, CN, CZ, C1, C2 = map(compile_, (F, Hst, N0, Z, T1, T2))
rng = np.random.default_rng(1)
gx, gw = np.polynomial.legendre.leggauss(24); gx = (gx + 1) / 2; gw = gw / 2
print("(E) test of the normal form identity at random points (K = %d)" % K)
for trial in range(4):
    x0 = np.concatenate([rng.uniform(0, 2 * np.pi, n), rng.uniform(-1, 1, n)])
    sol = solve_ivp(rhs(CF), (0, 1), x0, method="DOP853", rtol=1e-13, atol=1e-15, dense_output=True)
    x1 = sol.y[:, -1]
    lhs = ev(CH, x1[:n], x1[n:])
    integ = sum(w * (1 - t) ** K / factorial(K) * ev(C2, *np.split(sol.sol(t), 2)) for t, w in zip(gx, gw))
    base = ev(CN, x0[:n], x0[n:]) + ev(CZ, x0[:n], x0[n:]); t1 = ev(C1, x0[:n], x0[n:])
    print("   LHS-(N0+Z) = % .6e   T' = % .6e   integral = % .6e   defect = % .1e" % (lhs - base, t1, integ, lhs - base - t1 - integ))

# (D) equations of motion in q against (3.5)
xf = np.array([float(x) for x in xi]); Vf = np.array([float(x) for x in V]); bf = np.array([float(x) for x in b]); lf = float(lam)
def P_of_q(q):
    return lf * sum(2 * np.real(np.prod([abs(q[j]) ** (2 * p[j]) * np.exp(-1j * l[j] * np.angle(q[j]) * (-1)) for j in range(n)]) ) for (p, l) in terms)
def H_of_q(q): return float(np.sum(Vf * abs(q) ** 2 + bf * abs(q) ** 4 / 2) + P_of_q(q))
def dHdqbar(q, h=1e-6):
    g = np.zeros(n, complex)
    for j in range(n):
        e = np.zeros(n, complex); e[j] = 1
        g[j] = ((H_of_q(q + h * e) - H_of_q(q - h * e)) / (2 * h) + 1j * (H_of_q(q + 1j * h * e) - H_of_q(q - 1j * h * e)) / (2 * h)) / 2
    return g
worst = 0
for trial in range(5):
    x0 = np.concatenate([rng.uniform(0, 2 * np.pi, n), rng.uniform(-1, 1, n)])
    th, y = x0[:n], x0[n:]
    q = np.sqrt(xf + Ifl * y) * np.exp(-1j * th)
    d = rhs(CH)(0, x0)
    qdot = q * (0.5 * Ifl * d[n:] / (xf + Ifl * y) - 1j * d[:n])
    worst = max(worst, np.max(abs(1j * qdot - dHdqbar(q))))
    const = H_of_q(q) - ev(CH, th, y) - float(sum(V[j] * xi[j] + b[j] * xi[j] ** 2 / 2 for j in range(n)))
    worst = max(worst, abs(const))
print("(D) max | i q' - dH/dqbar | and | H(q) - H_* - const(v) | :", worst)
