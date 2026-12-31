# Exact test (Gaussian rationals) of the identities in the proof of Proposition 20.8:
#   {Q,h_1}+{Q_1,h_0} = -i sum_{k not in N*} (k.J*) h_1^k ,  Q_1 = -(1/lam) sum_{N*} rho_k h_1^k ,
# with {G,K} = -i sum_n (d_{z_n}G d_{zbar_n}K - d_{zbar_n}G d_{z_n}K), h_0 = lam M^2-(lam/2) sum |z|^4.
# The derivatives of Q_1 contain those of rho_k = k.J*/k.J(z).  d=2, resonances S=0.
import itertools, random, sys
from fractions import Fraction as Fr
from collections import defaultdict
random.seed(3)


class C:
    __slots__ = ("x", "y")
    def __init__(s, x, y=0): s.x, s.y = Fr(x), Fr(y)
    def __add__(s, o): o = o if isinstance(o, C) else C(o); return C(s.x + o.x, s.y + o.y)
    __radd__ = __add__
    def __neg__(s): return C(-s.x, -s.y)
    def __sub__(s, o): return s + (-o if isinstance(o, C) else C(-Fr(o)))
    def __mul__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    __rmul__ = __mul__
    def conj(s): return C(s.x, -s.y)
    def zero(s): return s.x == 0 and s.y == 0
    def __repr__(s): return "(%s + %s i)" % (float(s.x), float(s.y))


R = 2
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
n = len(pts)
cls = defaultdict(list)
for t in itertools.combinations_with_replacement(range(n), 3):
    P = [pts[i] for i in t]
    cls[(sum(p[0] for p in P), sum(p[1] for p in P), sum(p[0] ** 2 for p in P),
         sum(p[0] * p[1] for p in P), sum(p[1] ** 2 for p in P))].append(t)
mons = []
for L in cls.values():
    for A, B in itertools.combinations(L, 2):
        if set(A) & set(B): continue
        mons.append((A, B))
random.shuffle(mons)
mons = mons[:40]
lam = Fr(-7, 5)
harm = []
for A, B in mons:
    c = C(Fr(random.randint(-9, 9), 7), Fr(random.randint(-9, 9), 5))
    harm.append((A, B, c)); harm.append((B, A, c.conj()))      # real function
z = [C(Fr(random.randint(-20, 20), 13), Fr(random.randint(-20, 20), 11)) for _ in range(n)]
J = [(w * w.conj()).x for w in z]


def kap(A, B):
    k = [0] * n
    for i in A: k[i] -= 1
    for i in B: k[i] += 1
    return k


def prod(L):
    p = C(1)
    for w in L: p = p * w
    return p


def mon_grad(A, B, c):
    """value, d_z, d_zbar of c z_A zbar_B"""
    zA = [z[i] for i in A]; zB = [z[i].conj() for i in B]
    v = c * prod(zA) * prod(zB)
    d = {}; db = {}
    for t in range(3):
        d[A[t]] = d.get(A[t], C(0)) + c * prod(zA[:t] + zA[t + 1:]) * prod(zB)
        db[B[t]] = db.get(B[t], C(0)) + c * prod(zA) * prod(zB[:t] + zB[t + 1:])
    return v, d, db


def bracket(g1, g2):
    (d1, b1), (d2, b2) = g1, g2
    s = C(0)
    for i in range(n): s = s + d1[i] * b2[i] - b1[i] * d2[i]
    return C(0, -1) * s


for trial in range(6):
    Js = [x + Fr(random.randint(-30, 30), 100) for x in J]
    r = Fr(1, random.choice([3, 10, 40, 150]))
    # N* : by the definition |k.J*|>12 r ; here only needed: k.J != 0 on N*
    M = sum(J)
    g_h0 = ([z[i].conj() * (2 * lam * M - lam * J[i]) for i in range(n)], [z[i] * (2 * lam * M - lam * J[i]) for i in range(n)])
    g_Q = ([z[i].conj() * Js[i] for i in range(n)], [z[i] * Js[i] for i in range(n)])
    dh = [C(0)] * n; dbh = [C(0)] * n; dq = [C(0)] * n; dbq = [C(0)] * n
    rhs = C(0); nstar = 0; Q1 = C(0); h1 = C(0)
    for A, B, c in harm:
        k = kap(A, B)
        v, d, db = mon_grad(A, B, c)
        h1 = h1 + v
        for i, w in d.items(): dh[i] = dh[i] + w
        for i, w in db.items(): dbh[i] = dbh[i] + w
        kJs = sum(a * b for a, b in zip(k, Js)); kJ = sum(a * b for a, b in zip(k, J))
        if abs(kJs) > 12 * r and kJ != 0:
            nstar += 1
            rho = kJs / kJ
            Q1 = Q1 + v * (-rho / lam)
            for i, w in d.items(): dq[i] = dq[i] + w * (-rho / lam)
            for i, w in db.items(): dbq[i] = dbq[i] + w * (-rho / lam)
            for i in range(n):
                if k[i]:       # d rho/d zbar_i = -rho k_i z_i/(k.J)
                    dq[i] = dq[i] + v * z[i].conj() * (-rho * k[i] / kJ) * (-1 / lam)
                    dbq[i] = dbq[i] + v * z[i] * (-rho * k[i] / kJ) * (-1 / lam)
        else:
            rhs = rhs + C(0, -1) * v * kJs
    lhs = bracket(g_Q, (dh, dbh)) + bracket((dq, dbq), g_h0)
    print("harmonics", len(harm), "in N*:", nstar, " identity exact:", (lhs - rhs).zero(), " Q_1 real:", Q1.y == 0, " rhs real:", rhs.y == 0)
