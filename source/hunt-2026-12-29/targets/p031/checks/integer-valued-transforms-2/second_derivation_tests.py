"""
Exact tests of the SECOND derivation of Lemma G(b) (Sections 6.1 and 6.3 of the report).
Integer arithmetic only.

 S1  short proof of (7.4): fan triangulation from the smallest index, discrete intermediate value, Cramer's rule
 S2  (G2) by Cramer's rule: in each case w = z_m+t(z_m'-z_m) is written explicitly as a nonnegative combination of at
     most four vectors of the sequence; all coefficients are computed exactly and their signs are checked for t = T and t = -T,
     on families of model sequences with random exponents (all types and subcases).
"""
from itertools import combinations
from fractions import Fraction as Fr
from math import lcm
import random

def det(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0]))

def to_int(X):
    m = 1
    for x in X:
        for c in x: m = lcm(m, Fr(c).denominator)
    return [tuple(int(Fr(c)*m) for c in x) for x in X]

def comb(e, X):
    r = [0, 0, 0]
    for i, c in e.items():
        for k in range(3): r[k] += c*X[i][k]
    return tuple(r)

# ------------------------------------------------------------------ S1
def fan(e, X, F):
    """returns (o,k,l) and the three Cramer numerators >= 0, or None; F sorted"""
    x = comb(e, X); o = F[0]
    S = [det(X[k], X[l], x) for k, l in zip(F, F[1:])]; Sinf = det(X[F[-1]], X[o], x)
    if not (all(s >= 0 for s in S) and Sinf >= 0 and (any(s > 0 for s in S) or Sinf > 0)): return None
    K = F[1:]
    sig = [det(X[o], X[k], x) for k in K]
    assert sig[0] == S[0] and sig[-1] == -Sinf
    i = max(i for i in range(len(K)-1) if sig[i] >= 0)
    k, l = K[i], K[i+1]
    c = (det(x, X[k], X[l]), det(X[o], x, X[l]), det(X[o], X[k], x))
    assert all(v >= 0 for v in c) and any(v > 0 for v in c), c
    d = det(X[o], X[k], X[l]); assert d > 0
    assert all(d*x[r] == c[0]*X[o][r]+c[1]*X[k][r]+c[2]*X[l][r] for r in range(3))
    return (o, k, l), c

# ------------------------------------------------------------------ models with random exponents
def seqs(rng, n, base):
    """yield (name, X): random members of every class"""
    B = Fr(base)
    inc = lambda lo, hi: [sum(rng.randint(lo, hi) for _ in range(1)) for _ in range(n)]
    def cum(lo, hi):
        r, s = [], 0
        for _ in range(n):
            s += rng.randint(lo, hi); r.append(s)
        return r
    # (down,*,up)
    for nm, sg in (("beta sim", 0), ("beta up", 1), ("beta down", -1)):
        a, b, c = cum(3, 6), cum(1, 2), cum(3, 6)
        # third exponents grow faster than b, first ones decrease faster than b
        X = [(B**(-a[j]*3), B**(sg*b[j]), B**(3*c[j])) for j in range(n)]
        yield ("A "+nm, X)
    # all up
    s, t = cum(1, 3), cum(2, 5)
    yield ("B1 all up", [(B**s[j], B**(s[j]+t[j]), B**(s[j]+2*t[j])) for j in range(n)])
    # sim, up, up
    t = cum(1, 3)
    yield ("B2 (-)(g)", [(Fr(1), B**t[j], B**(2*t[j])) for j in range(n)])
    big = [B**((3*n+8)*(j+1)) for j in range(n)]
    def wt(d): return [((1+d[j]), (1+d[j])*big[j], (1+d[j])*big[j]**2) for j in range(n)]
    u = cum(1, 2); top = u[-1]+3
    yield ("B2 (+)(g)", wt([B**(u[j]-top) for j in range(n)]))
    yield ("B2 (-)(g)", wt([-B**(u[j]-top) for j in range(n)]))
    yield ("B2 (+)(s)", wt([-B**(-u[j]-1) for j in range(n)]))
    yield ("B2 (-)(s)", wt([B**(-u[j]-1) for j in range(n)]))

def cramer(w, X, tri):
    """numerators of the coefficients of w in the basis X[tri], and the (positive) denominator"""
    g, h, k = tri
    d = det(X[g], X[h], X[k]); assert d > 0
    return [det(w, X[h], X[k]), det(X[g], w, X[k]), det(X[g], X[h], w)], d

def absorb(e, X, tri):
    """w = sum e_h x_h; each negative term h (not a vertex of the triangle) is replaced by its Cramer expansion in tri;
       returns the exact coefficients (as Fractions) of the final combination"""
    out = {}
    for h, c in e.items():
        if c >= 0 or h in tri: out[h] = out.get(h, 0)+Fr(c)
        else:
            num, d = cramer(X[h], X, tri)
            for v, q in zip(tri, num): out[v] = out.get(v, 0)+Fr(c*q, d)
    return out

def S2(rng, reps, n=9, base=2**14):
    count = {}
    for _ in range(reps):
        for name, X0 in seqs(rng, n, base):
            X = to_int(X0)
            assert all(det(X[i], X[j], X[k]) > 0 for i, j, k in combinations(range(n), 3)), name
            nn = rng.randint(2, 6); T = nn+1
            # five to seven indices in general position with free places
            idx = sorted(rng.sample(range(n), 6))
            for t in (T, -T):
                if name.startswith("A"):
                    o, a, i, j, c, o2 = idx
                    e = {a: 1, i: -(1-t), j: -t, c: 1}
                    if name.endswith("up"):      co = absorb(e, X, (a, c, o2))
                    elif name.endswith("down"):  co = absorb(e, X, (o, a, c))
                    else:
                        num, d = cramer(comb(e, X), X, (o, i, o2)); co = {k: Fr(v, d) for k, v in zip((o, i, o2), num)}
                elif name == "B1 all up":
                    i, j, b, o, c = idx[:5]
                    e = {i: -(1-t), j: -t, b: 1, c: 1}
                    co = absorb(e, X, (b, o, c))
                elif name == "B2 (+)(g)":
                    i, j, b, o, c = idx[:5]
                    e = {i: -(1-t), j: -t, b: 1, c: 1}; tri = (i, o, c)
                    num, d = cramer(comb(e, X), X, tri); co = {k: Fr(v, d) for k, v in zip(tri, num)}
                elif name == "B2 (+)(s)":
                    if t > 0: a, i, j, o, c = idx[:5]; tri = (a, o, c)
                    else:     a, i, j, c, o = idx[:5]; tri = (j, c, o)
                    e = {a: -1, i: 1-t, j: t, c: 1}
                    num, d = cramer(comb(e, X), X, tri); co = {k: Fr(v, d) for k, v in zip(tri, num)}
                elif name == "B2 (-)(g)":
                    i, j, b, c, o = idx[:5]
                    e = {i: 1-t, j: t, b: -1, c: 1}; tri = (b, c, o)
                    num, d = cramer(comb(e, X), X, tri); co = {k: Fr(v, d) for k, v in zip(tri, num)}
                elif name == "B2 (-)(s)":
                    if t > 0: a, i, j, c, o = idx[:5]; tri = (j, c, o)
                    else:     a, i, j, o, c = idx[:5]; tri = (a, o, c)
                    e = {a: 1, i: -(1-t), j: -t, c: 1}
                    num, d = cramer(comb(e, X), X, tri); co = {k: Fr(v, d) for k, v in zip(tri, num)}
                w = comb(e, X)
                assert all(v >= 0 for v in co.values()) and any(v > 0 for v in co.values()), (name, t, co)
                for r in range(3):
                    assert sum(Fr(v)*X[k][r] for k, v in co.items()) == w[r]
                count[name] = count.get(name, 0)+1
    print("S2 ok; explicit nonnegative representations checked:", count)

def S1(rng, reps):
    hit = tot = 0
    for _ in range(reps):
        n = rng.randint(3, 8)
        ts = sorted(rng.sample(range(-40, 40), n))
        X = [tuple(rng.randint(1, 60)*c for c in (1, t, t*t)) for t in ts]
        X = []
        for t in ts:
            s = rng.randint(1, 60); X.append((s, s*t, s*t*t))
        e = {i: rng.choice([-2, -1, 0, 0, 1, 1, 2]) for i in range(n)}
        tot += 1; hit += fan(e, X, list(range(n))) is not None
    print("S1 ok: fan proof of (7.4):", hit, "of", tot, "random cases satisfy the hypothesis; Cramer representation exact in each")

if __name__ == "__main__":
    rng = random.Random(31122026)
    S1(rng, 20000)
    S2(rng, 150)
