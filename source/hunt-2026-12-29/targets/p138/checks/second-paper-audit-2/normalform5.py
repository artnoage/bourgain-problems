"""Five modes, |n| <= 2.  f(y) = b y + c y^2.  Exact rational arithmetic.
1. Lemma 3.1: construct H^kappa by the recipe of the proof, test H = H^{M}, test (3.4), b_kappa.
2. Step -1: F_{-1}, remainder in degree 6 (leading part {P-(1/2)Q_K, F_{-1}}).
3. coefficient of the exact resonance k* = 2e_{-1}+e_2-2e_1-e_{-2} in P_0 (degree 6): must vanish for c=0 (integrable cubic NLS)."""
import itertools, random
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
random.seed(3)
N = 2
modes = list(range(-N, N + 1)); nm = len(modes); idx = {n: j for j, n in enumerate(modes)}

# polynomials: dict {(a,b): coef} for u^a ubar^b with exponent tuples
def add(p, q, f=1):
    r = defaultdict(Fr, p)
    for K, c in q.items(): r[K] += f * c
    return {K: c for K, c in r.items() if c != 0}
def mul(p, q):
    r = defaultdict(Fr)
    for (a, b), c in p.items():
        for (a2, b2), d in q.items():
            r[(tuple(x + y for x, y in zip(a, a2)), tuple(x + y for x, y in zip(b, b2)))] += c * d
    return {K: c for K, c in r.items() if c != 0}
Z = (0,) * nm
def unit(j, e=1): return tuple(e if i == j else 0 for i in range(nm))
def I(j, e=1): return {(unit(j, e), unit(j, e)): Fr(1)}
def const(c): return {(Z, Z): Fr(c)} if c else {}
def power(p, e):
    r = const(1)
    for _ in range(e): r = mul(r, p)
    return r

def mean_power(r):
    """(1/2pi) int |u|^{2r}: coefficient (r!)^2/(alpha! beta!)"""
    combos = [c for c in itertools.combinations_with_replacement(range(nm), r)]
    by = defaultdict(list)
    for c in combos:
        al = [0] * nm
        for j in c: al[j] += 1
        co = Fr(factorial(r))
        for x in al: co /= factorial(x)
        by[sum(modes[j] for j in c)].append((tuple(al), co))
    p = {}
    for s, L in by.items():
        for (a, ca) in L:
            for (b, cb) in L: p[(a, b)] = ca * cb
    return p

def frozen(p, r, kappa):
    """replace M by kappa following the proof of Lemma 3.1"""
    groups = {}
    for (a, b), c in p.items():
        k = tuple(x - y for x, y in zip(a, b)); m = tuple(min(x, y) for x, y in zip(a, b))
        S = tuple(1 if (k[j], m[j]) == (0, 1) else 0 for j in range(nm)); m0 = tuple(x - y for x, y in zip(m, S))
        if (k, m0) in groups: assert groups[(k, m0)] == c
        groups[(k, m0)] = c
    out = {}
    for (k, m0), c in groups.items():
        W = [j for j in range(nm) if k[j] != 0 or m0[j] != 0]; R = [j for j in range(nm) if j not in W]
        t = r - sum(abs(x) for x in k) // 2 - sum(m0)
        if t > len(R): continue
        p1 = const(kappa)
        for j in W: p1 = add(p1, I(j), -1)
        ps = [None, p1]
        for e in range(2, t + 1):
            q = {}
            for j in R: q = add(q, I(j, e))
            ps.append(q)
        # Newton: t e_t = sum_{i=1}^t (-1)^{i-1} e_{t-i} p_i
        e = [const(1)]
        for s in range(1, t + 1):
            q = {}
            for i in range(1, s + 1): q = add(q, mul(e[s - i], ps[i]), Fr((-1) ** (i - 1)))
            e.append({K: v / s for K, v in q.items()})
        base = {(tuple(max(x, 0) + y for x, y in zip(k, m0)), tuple(max(-x, 0) + y for x, y in zip(k, m0))): c}
        out = add(out, mul(base, e[t]))
    return out

def evalp(p, u):
    s = 0
    for (a, b), c in p.items():
        t = complex(c)
        for j in range(nm):
            if a[j]: t *= u[j] ** a[j]
            if b[j]: t *= u[j].conjugate() ** b[j]
        s += t
    return s

def split(p):
    """p as {k: {m: c}} in the frame -1 (J = I)"""
    d = defaultdict(dict)
    for (a, b), c in p.items():
        d[tuple(x - y for x, y in zip(a, b))][tuple(min(x, y) for x, y in zip(a, b))] = c
    return d
def der(p, j, bar):
    r = defaultdict(Fr)
    for (a, b), c in p.items():
        v = b if bar else a
        if v[j]:
            v2 = tuple(x - (1 if i == j else 0) for i, x in enumerate(v)); r[(a, v2) if bar else (v2, b)] += c * v[j]
    return dict(r)
def br(p, q):
    """returns {p,q}/(-i)"""
    r = {}
    for j in range(nm):
        r = add(r, mul(der(p, j, False), der(q, j, True))); r = add(r, mul(der(p, j, True), der(q, j, False)), -1)
    return r
def deg(K): return sum(K[0]) + sum(K[1])
def part(p, d): return {K: c for K, c in p.items() if deg(K) == d}

m4, m6 = mean_power(2), mean_power(3)
def build(b, c, kappa):
    H = {}
    for j, n in enumerate(modes): H = add(H, I(j), Fr(n * n))
    V = add({K: Fr(b) / 2 * v for K, v in frozen(m4, 2, kappa).items()}, {K: Fr(c) / 3 * v for K, v in frozen(m6, 3, kappa).items()})
    return add(H, V), V

# test of Lemma 3.1
for _ in range(5):
    u = [complex(random.gauss(0, .3), random.gauss(0, .3)) for _ in modes]
    M = sum(abs(x) ** 2 for x in u)
    direct = sum(n * n * abs(x) ** 2 for n, x in zip(modes, u)) + evalp(m4, u).real / 2 + 2 * evalp(m6, u).real / 3
    Hk, _ = build(1, 2, Fr(M))
    assert abs(evalp(Hk, u) - direct) < 1e-12
Hk, V = build(1, 2, Fr(1, 7))
for k, d in split(V).items():
    for m in d:
        if k == Z and sum(m) == 0: continue
        assert all((k[j], m[j]) != (0, 1) for j in range(nm)), 'pair (0,1)'
bk = {-2 * d[m] for k, d in split(V).items() if k == Z for m in d if sum(m) == 2}
print('Lemma 3.1 ok; b_kappa =', bk, ' expected b+6 c kappa =', Fr(1) + 12 * Fr(1, 7))

def step_minus1(b, c, kappa, sextic_only=True):
    Hk, V = build(b, c, kappa)
    V = {K: v for K, v in V.items() if deg(K) > 0}
    V4 = part(V, 4); V6 = part(V, 6)
    Q = {K: v for K, v in V4.items() if K[0] != K[1]}
    # F_{-1} = sum i q_k/(k.n^2) u^(k);  store F/i
    F = {}
    for (a, bb), v in Q.items():
        kn2 = sum((x - y) * n * n for x, y, n in zip(a, bb, modes)); assert abs(kn2) >= 2
        F[(a, bb)] = v / kn2
    # {G, F} with F = i*F': = -i * i * br = br(G,F')
    # degree 6 part of the remainder R_{-1} = int_0^1 {P-(1-t)Q,F} o Phi^t dt : {V4 - Q/2, F}
    R6 = br(add(V4, Q, Fr(-1, 2)), F)
    P06 = add(V6, R6)
    # check homological equation {h_{-1},F} = -Q
    h = {}
    for j, n in enumerate(modes): h = add(h, I(j), Fr(n * n))
    assert add(br(h, F), Q) == {}
    return V4, V6, Q, F, R6, P06

kst = tuple({-1: 2, 2: 1, 1: -2, -2: -1}.get(n, 0) for n in modes)
if __name__ == '__main__':
    for b, c in [(1, 0), (1, 1), (1, -1), (2, 3), (3, 0)]:
        for kappa in [Fr(0), Fr(1, 10)]:
            V4, V6, Q, F, R6, P06 = step_minus1(b, c, kappa)
            d = split(P06); res = {k: x for k, x in d.items() if k != Z and sum(t * n * n for t, n in zip(k, modes)) == 0}
            print(f'b={b} c={c} kappa={kappa}: resonant sextic terms of P_0:', {k: {m: str(v) for m, v in x.items()} for k, x in res.items()})
    V4, V6, Q, F, R6, P06 = step_minus1(1, 1, Fr(0))
    print('number of monomials: Q', len(Q), 'P^sharp', len(V6), 'P_0 (deg 6)', len(P06))
    d = split(P06)
    print('Z^(-1) sextic part:', {m: str(v) for m, v in d[Z].items()})
