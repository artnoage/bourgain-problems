# Exact test of Lemma 5.1: products and Poisson brackets, majorants compared coefficientwise in z = y - zeta (and shown to FAIL in y).
import random, itertools
from fractions import Fraction as F
from math import comb
from collections import defaultdict
random.seed(11)

class Frame:
    def __init__(s, modes, inner, xi, eps, zeta):
        s.modes = modes; s.d = len(modes); s.inner = inner; s.xi = xi; s.eps = eps; s.zeta = zeta   # eps = e^{-2 tau}
# functions as polynomials in (u_1,ub_1,...,u_d,ub_d): dict exps -> (coefficient rational, up to one global factor i)
def add(p, q, c=1):
    r = defaultdict(F, p)
    for k, v in q.items(): r[k] += c*v
    return {k: v for k, v in r.items() if v}
def mul(p, q):
    r = defaultdict(F)
    for a, v in p.items():
        for b, w in q.items():
            r[tuple(x+y for x, y in zip(a, b))] += v*w
    return {k: v for k, v in r.items() if v}
def der(p, j):
    r = {}
    for a, v in p.items():
        if a[j]:
            b = list(a); b[j] -= 1; r[tuple(b)] = r.get(tuple(b), 0)+v*a[j]
    return r
def bracket(p, q, d):      # without the factor -i
    r = {}
    for n in range(d):
        r = add(r, mul(der(p, 2*n), der(q, 2*n+1)))
        r = add(r, mul(der(p, 2*n+1), der(q, 2*n)), -1)
    return r
def mono(fr, m, k):        # J^m u^(k) as polynomial in u, ub
    one = {(0,)*(2*fr.d): F(1)}
    p = one
    for n in range(fr.d):
        e = [0]*(2*fr.d)
        if k[n] >= 0: e[2*n] = k[n]
        else: e[2*n+1] = -k[n]
        p = mul(p, {tuple(e): F(1)})
        e2 = [0]*(2*fr.d); e2[2*n] = 1; e2[2*n+1] = 1
        J = {tuple(e2): F(1)}
        if fr.inner[n]: J = add(J, {(0,)*(2*fr.d): -fr.xi[n]})
        for _ in range(m[n]): p = mul(p, J)
    return p
def expand(fr, p):         # -> dict (k,m) -> coeff in the frame
    out = defaultdict(F)
    for a, v in p.items():
        k = tuple(a[2*n]-a[2*n+1] for n in range(fr.d)); c = [min(a[2*n], a[2*n+1]) for n in range(fr.d)]
        rngs = [range(c[n]+1) if fr.inner[n] else [c[n]] for n in range(fr.d)]
        for m in itertools.product(*rngs):
            w = v
            for n in range(fr.d):
                if fr.inner[n]: w *= comb(c[n], m[n])*fr.xi[n]**(c[n]-m[n])
            out[(k, m)] += w
    return {k: v for k, v in out.items() if v}
def br(n): return 1+abs(n)
def t(fr, nu, k, m): return br(fr.modes[nu]) if (k[nu], m[nu]) == (0, 1) else 1
def tt(fr, nu, k, m): return br(fr.modes[nu]) if k[nu] != 0 or (k[nu], m[nu]) == (0, 1) else 1
def major(fr, ex, w):      # polynomial in y
    out = defaultdict(F)
    for (k, m), v in ex.items():
        c = abs(v)*w(k, m)
        for n in range(fr.d): c *= fr.eps[n]**m[n]
        out[tuple(abs(k[n])+2*m[n] for n in range(fr.d))] += c
    return dict(out)
def dy(p, n):
    r = {}
    for a, v in p.items():
        if a[n]:
            b = list(a); b[n] -= 1; r[tuple(b)] = v*a[n]
    return r
def toz(fr, p):            # substitute y = zeta + z for inner modes
    out = defaultdict(F)
    for a, v in p.items():
        rngs = [range(a[n]+1) if fr.inner[n] else [a[n]] for n in range(fr.d)]
        for b in itertools.product(*rngs):
            w = v
            for n in range(fr.d):
                if fr.inner[n]: w *= comb(a[n], b[n])*fr.zeta[n]**(a[n]-b[n])
            out[b] += w
    return out
def le(p, q): return all(v <= q.get(k, 0) for k, v in p.items())

def randframe(d, worst):
    modes = [random.choice([0, 1, -1, 2, 5, -7, 30, 1000]) for _ in range(d)]
    while len(set(modes)) < d: modes = [random.choice([0, 1, -1, 2, 5, -7, 30, 1000]) for _ in range(d)]
    inner = [random.random() < .6 for _ in range(d)]
    zeta = [F(random.randint(1, 30), random.randint(1, 30)) for _ in range(d)]
    xi = [zeta[n]**2/(4*br(modes[n]))*(1 if worst else F(random.randint(0, 10), 10)) if inner[n] else F(0) for n in range(d)]
    eps = [(F(1, 4) if worst else F(1, random.randint(4, 50))) if inner[n] else F(1) for n in range(d)]
    return Frame(modes, inner, xi, eps, zeta)

fails = {"prod": 0, "brk": 0}; failsy = {"prod": 0, "brk": 0}; cases = 0
def test(fr, A, B):
    """A,B: dict (k,m)->coeff in the frame"""
    global cases
    P = {}; Q = {}
    for (k, m), v in A.items(): P = add(P, mono(fr, m, k), v)
    for (k, m), v in B.items(): Q = add(Q, mono(fr, m, k), v)
    assert expand(fr, P) == {k: v for k, v in A.items() if v} and expand(fr, Q) == {k: v for k, v in B.items() if v}
    pr = expand(fr, mul(P, Q)); bb = expand(fr, bracket(P, Q, fr.d))
    for nu in range(fr.d):
        a = major(fr, A, lambda k, m: t(fr, nu, k, m)); b = major(fr, B, lambda k, m: tt(fr, nu, k, m))
        lhs = major(fr, pr, lambda k, m: t(fr, nu, k, m)); rhs = mul(a, b)
        if not le(toz(fr, lhs), toz(fr, rhs)): fails["prod"] += 1
        if not le(lhs, rhs): failsy["prod"] += 1
        lhs = major(fr, bb, lambda k, m: t(fr, nu, k, m)); rhs = {}
        for n in range(fr.d):
            rhs = add(rhs, mul(dy(a, n), dy(b, n)), 1/fr.eps[n])
        if not le(toz(fr, lhs), toz(fr, rhs)):
            fails["brk"] += 1; print("FAIL", fr.modes, fr.inner, A, B, nu)
        if not le(lhs, rhs): failsy["brk"] += 1
        cases += 1

# (1) one mode, exhaustive over exponents, worst case parameters
for inner in (True, False):
    for mode in (0, 1, 3, 100):
        z = F(3, 2)
        fr = Frame([mode], [inner], [z*z/(4*br(mode)) if inner else F(0)], [F(1, 4) if inner else F(1)], [z])
        for k in range(-4, 5):
            for m in range(0, 4):
                for k2 in range(-4, 5):
                    for m2 in range(0, 4):
                        test(fr, {((k,), (m,)): F(1)}, {((k2,), (m2,)): F(1)})
print("one mode exhaustive: cases", cases, "failures (order in z):", fails, " failures if the order were taken in y:", failsy)
# (2) several modes, random polynomials
cases = 0
for trial in range(1500):
    d = random.choice([1, 2, 2, 3])
    fr = randframe(d, random.random() < .5)
    def rnd():
        out = {}
        for _ in range(random.randint(1, 3)):
            k = tuple(random.randint(-2, 2) for _ in range(d)); m = tuple(random.choice([0, 0, 1, 1, 2]) for _ in range(d))
            out[(k, m)] = F(random.randint(-9, 9) or 1)
        return out
    test(fr, rnd(), rnd())
print("random: cases", cases, "failures (order in z):", fails, " in y:", failsy)
