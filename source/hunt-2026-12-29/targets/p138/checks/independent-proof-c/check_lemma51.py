"""Independent exact test of Lemma 5.1 (and of (5.2), Lemma 5.3).
Functions of d modes: polynomials in (u_n, ubar_n), dict {(alpha,beta): complex rational}.  A monomial J^m u^{(k)} of the
frame is expanded in u,ubar; products / brackets are computed there from the DEFINITION of the bracket; the result is
converted back to the frame (for each k a polynomial in I, then I = xi + J) and majorised.  The inequality
[.]^nu << ... is tested coefficientwise in z (y=zeta+z for inner n, y=z for outer n)."""
from fractions import Fraction as F
from math import comb
import random, itertools, sys
random.seed(12345)

def add(A, k, v):
    if v == 0: return
    w = A.get(k, 0) + v
    if w == 0: A.pop(k, None)
    else: A[k] = w

def mul(A, B):
    R = {}
    for (a, b), x in A.items():
        for (c, d), y in B.items():
            add(R, (tuple(p + q for p, q in zip(a, c)), tuple(p + q for p, q in zip(b, d))), x * y)
    return R
def der(A, n, bar):
    R = {}
    for (a, b), x in A.items():
        t = b if bar else a
        if t[n] == 0: continue
        t2 = list(t); t2[n] -= 1
        key = (a, tuple(t2)) if bar else (tuple(t2), b)
        add(R, key, x * t[n])
    return R
def bracket_over_minus_i(G, H, d):
    """{G,F}/(-i) = sum d_u G d_ubar F - d_ubar G d_u F (real rational coefficients stay rational)"""
    R = {}
    for n in range(d):
        for key, v in mul(der(G, n, 0), der(H, n, 1)).items(): add(R, key, v)
        for key, v in mul(der(G, n, 1), der(H, n, 0)).items(): add(R, key, -v)
    return R
def mono(k, m, xi, d):
    """J^m u^{(k)}, J_n = u ubar - xi_n"""
    z = tuple([0] * d)
    A = {(tuple(max(x, 0) for x in k), tuple(max(-x, 0) for x in k)): F(1)}
    for n in range(d):
        e = tuple(1 if j == n else 0 for j in range(d))
        Jn = {(e, e): F(1)}
        if xi[n] != 0: Jn[(z, z)] = -xi[n]
        for _ in range(m[n]): A = mul(A, Jn)
    return A
def to_frame(A, xi, d):
    """u,ubar polynomial -> {(k,m): coef} with J = I - xi"""
    R = {}
    for (a, b), x in A.items():
        k = tuple(p - q for p, q in zip(a, b)); mi = [min(p, q) for p, q in zip(a, b)]
        for js in itertools.product(*[range(q + 1) for q in mi]):
            c = x
            for n in range(d): c *= comb(mi[n], js[n]) * xi[n] ** (mi[n] - js[n])
            add(R, (k, js), c)
    return R
def t(nu, k, m, w): return w[nu] if (k[nu] == 0 and m[nu] == 1) else 1
def tt(nu, k, m, w): return w[nu] if (k[nu] != 0 or m[nu] == 1) else 1

# majorants as polynomials in z
def polmul(A, B):
    R = {}
    for a, x in A.items():
        for b, y in B.items(): add(R, tuple(p + q for p, q in zip(a, b)), x * y)
    return R
def ypow(n, S, zeta, d):
    e = lambda j: tuple(j if q == n else 0 for q in range(d))
    return {e(j): F(comb(S, j)) * zeta[n] ** (S - j) for j in range(S + 1) if zeta[n] != 0 or j == S}
def major(P, nu, weight, zeta, q, w, d):
    """[P]^nu as polynomial in z;   q[n] = e^{-2 tau_n}"""
    R = {}
    for (k, m), c in P.items():
        W = 1 if nu is None else weight(nu, k, m, w)
        T = {tuple([0] * d): abs(c) * W}
        for n in range(d):
            S = abs(k[n]) + 2 * m[n]
            if S: T = polmul(T, {e: v * q[n] ** m[n] for e, v in ypow(n, S, zeta, d).items()})
        for e, v in T.items(): add(R, e, v)
    return R
def dy(A, n):
    R = {}
    for e, v in A.items():
        if e[n]:
            f = list(e); f[n] -= 1; add(R, tuple(f), v * e[n])
    return R
def dominated(A, B):
    return all(v <= B.get(e, 0) for e, v in A.items())

tests = 0; worst = 0
for trial in range(6000):
    d = random.choice([1, 1, 2, 2, 3])
    inner = [random.random() < .6 for _ in range(d)]
    w = [F(random.choice([1, 2, 3, 5, 10, 100])) for _ in range(d)]            # <n>
    zeta = [F(random.randint(1, 20), 10) if inner[n] else F(0) for n in range(d)]
    # <n> xi_n <= zeta^2/4, sharp in a third of the cases
    xi = [(zeta[n] ** 2 / 4 / w[n]) * random.choice([F(1), F(1), F(1, 2), F(0)]) if inner[n] else F(0) for n in range(d)]
    q = [random.choice([F(1, 4), F(1, 5), F(1, 50)]) if inner[n] else F(1) for n in range(d)]
    def rmono():
        k = tuple(random.randint(-3, 3) if random.random() < .7 else 0 for _ in range(d))
        m = tuple(random.randint(0, 2) if random.random() < .6 else 0 for _ in range(d))
        return k, m
    P = {rmono(): F(random.choice([1, -1, 2])) for _ in range(random.randint(1, 2))}
    G = {rmono(): F(random.choice([1, -1, 3])) for _ in range(random.randint(1, 2))}
    if random.random() < .4:      # force cancellations k' = -k
        (k, m) = next(iter(P)); G = {(tuple(-x for x in k), rmono()[1]): F(1)}
    PU, GU = {}, {}
    for (k, m), c in P.items():
        for e, v in mono(k, m, xi, d).items(): add(PU, e, v * c)
    for (k, m), c in G.items():
        for e, v in mono(k, m, xi, d).items(): add(GU, e, v * c)
    prod = to_frame(mul(PU, GU), xi, d)
    br = to_frame(bracket_over_minus_i(PU, GU, d), xi, d)
    for nu in [None] + list(range(d)):
        A = major(P, nu, t, zeta, q, w, d); B = major(G, nu, tt, zeta, q, w, d)
        lhs = major(prod, nu, t, zeta, q, w, d); rhs = polmul(A, B)
        assert dominated(lhs, rhs), ("product", P, G, nu, xi, zeta, q, w, inner)
        lhs = major(br, nu, t, zeta, q, w, d); rhs = {}
        for n in range(d):
            for e, v in polmul(dy(A, n), dy(B, n)).items(): add(rhs, e, v / q[n])     # e^{2 tau_n} = 1/q
        assert dominated(lhs, rhs), ("bracket", P, G, nu, xi, zeta, q, w, inner)
        tests += 2
print("Lemma 5.1: all", tests, "coefficientwise tests passed")

# necessity: is the order in y (not z) really false, and is t~ needed?
d = 1; xi = [F(1, 4)]; zeta = [F(1)]; q = [F(1, 4)]; w = [F(1)]
P = {((1,), (0,)): F(1)}; G = {((-1,), (0,)): F(1)}
pr = to_frame(mul(mono((1,), (0,), xi, 1), mono((-1,), (0,), xi, 1)), xi, 1)
print("u*ubar in the frame:", {k: str(v) for k, v in pr.items()}, " majorant xi + e^{-2tau} y^2, compared with y^2: constant term in y is", xi[0], "(so << fails in y, holds in z)")

# Lemma 5.3: change of frame for newly inner modes
cnt = 0
for trial in range(4000):
    d = 1; w = [F(random.choice([1, 2, 7, 100]))]; zeta = [F(random.randint(1, 30), 10)]
    xi = [zeta[0] ** 2 / 4 / w[0] * random.choice([F(1), F(1, 3)])]; q = [random.choice([F(1, 4), F(1, 9)])]
    k = (random.randint(-3, 3),); m = (random.randint(0, 4),)
    A = mono(k, m, [F(0)], 1)                              # I^m u^{(k)} (outer at step i)
    new = to_frame(A, xi, 1)
    old = {(k, m): F(1)}
    for nu in (None, 0):
        lhs = major(new, nu, t, zeta, q, w, 1)
        rhs = major(old, nu, t, zeta, [F(1)], w, 1)        # old majorant, but expanded in z of the new frame
        assert dominated(lhs, rhs), ("5.3", k, m, nu); cnt += 1
print("Lemma 5.3: all", cnt, "tests passed")
