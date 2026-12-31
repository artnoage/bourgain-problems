#!/usr/bin/env python3
"""Independent implementation of the scheme of Sections 2, 3 with EXPLICIT trees, steps and marks (exact arithmetic mod p).

d = 1, R = 1, Lambda = {0,..,L-1}, Lambda° = {1,..,L-2}.  Checked up to order N:
 (a) Lemma 3.1: after step nu all terms of degree <= 1 (mod functions of u) and all u_l y_j with k=0 vanish below 2^(nu+1)
 (b) all trees of G^+, P^+ and all rooted trees satisfy (T1)-(T4) (constituents computed from the definition),
     the root lies in no mark
 (c) number of marks: #D <= |T|-1+q (type I) and #D <= |T|-1 for the trees of U_j
 (d) identity 1 of Proposition 3.5 for all j
 (e) the hierarchies of Definition 4.1 obtained by deleting the root satisfy (T2), (T4) in the forest
"""
import sys, itertools, random
from collections import defaultdict

p = 2305843009213693921  # 2^61-31
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
MODEL = sys.argv[3] if len(sys.argv) > 3 else 'A'
rng = random.Random(7)

# square root of -1
while True:
    g = rng.randrange(2, p)
    I = pow(g, (p - 1) // 4, p)
    if I * I % p == p - 1:
        break
inv = lambda a: pow(a % p, p - 2, p)
a = [rng.randrange(1, p) for _ in range(L)]
a2 = [x * x % p for x in a]
ia2 = [inv(x) for x in a2]
om = [rng.randrange(1, p) for _ in range(L)]
R = 1
NV = 2 * L  # y_0..y_{L-1}, u_0..u_{L-1}
ZERO = (0,) * NV


def deg(m):
    return sum(m)


# ---------------- polynomials: dict exponent tuple -> residue
def padd(f, g, c=1):
    for m, v in g.items():
        w = (f.get(m, 0) + c * v) % p
        if w:
            f[m] = w
        else:
            f.pop(m, None)
    return f


def pmul(f, g, mx):
    r = defaultdict(int)
    for m1, v1 in f.items():
        d1 = sum(m1)
        for m2, v2 in g.items():
            if d1 + sum(m2) <= mx:
                m = tuple(map(int.__add__, m1, m2))
                r[m] = (r[m] + v1 * v2) % p
    return {m: v for m, v in r.items() if v}


def pder(f, i):
    r = {}
    for m, v in f.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            r[tuple(mm)] = v * m[i] % p
    return r


def pscale(f, c):
    c %= p
    return {m: v * c % p for m, v in f.items()} if c else {}


def mono(i, e=1):
    m = [0] * NV
    m[i] = e
    return tuple(m)


# ---------------- trees
# tree = (nodes, edges, marks, root): nodes = tuple of (x, kvec), edges = tuple of (i,j,s), marks = tuple of (nu,iota,tuple(sorted nodes))
def canon(nodes, edges, marks, root):
    n = len(nodes)
    idx = [i for i in range(n) if i != root]
    best = None
    # group by label to reduce the permutations
    lab = {}
    for i in idx:
        d_ = sorted(s for (u, v, s) in edges if i in (u, v))
        mk = sorted((nu, io, len(al)) for (nu, io, al) in marks if i in al)
        lab[i] = (nodes[i], tuple(d_), tuple(mk))
    order = sorted(idx, key=lambda i: lab[i])
    groups = [list(gp) for _, gp in itertools.groupby(order, key=lambda i: lab[i])]
    for perm in itertools.product(*[list(itertools.permutations(gp)) for gp in groups]):
        seq = ([root] if root is not None else []) + [i for gp in perm for i in gp]
        pos = {o: k for k, o in enumerate(seq)}
        E = tuple(sorted((min(pos[u], pos[v]), max(pos[u], pos[v]), s) for u, v, s in edges))
        Mk = tuple(sorted((nu, io, tuple(sorted(pos[q] for q in al))) for nu, io, al in marks))
        c = (E, Mk)
        if best is None or c < best[0]:
            best = (c, seq)
    c, seq = best
    return (tuple(nodes[i] for i in seq), c[0], c[1], 0 if root is not None else None)


def size(T):
    return len(T[0]) - (1 if T[3] is not None else 0)


def kT(T):
    r = [0] * L
    for x, k in T[0]:
        for j in range(L):
            r[j] += k[j]
    return tuple(r)


def Mcount(T, j):
    return sum(1 for x, k in T[0] if abs(x - j) <= R)


def dT(T):
    r = 1
    for nu, io, al in T[2]:
        s = 0
        for q in al:
            k = T[0][q][1]
            s += sum(k[j] * om[j] for j in range(L))
        s %= p
        assert s, "zero divisor"
        r = r * inv(I * s) % p
    return r


def join(T, T2, v, v2, nu):
    n = len(T[0])
    nodes = T[0] + T2[0]
    edges = T[1] + tuple((u + n, w + n, s) for u, w, s in T2[1]) + ((v, v2 + n, nu),)
    marks = T[2] + tuple((m, io, tuple(q + n for q in al)) for m, io, al in T2[2])
    return canon(nodes, edges, marks, T[3])


def mxdeg(n):
    return N - n + 2


def add_to(fam, T, f):
    if not f:
        return
    g = fam.get(T)
    if g is None:
        fam[T] = dict(f)
    else:
        padd(g, f)
        if not g:
            del fam[T]


def bracket(f, F, nu, limit=N):
    out = {}
    for T, fT in f.items():
        n1 = size(T)
        MT = [Mcount(T, j) for j in range(L)]
        dfy = [pder(fT, j) for j in range(L)]
        for T2, F2 in F.items():
            n2 = size(T2)
            if n1 + n2 > limit:
                continue
            M2 = [Mcount(T2, j) for j in range(L)]
            dFy = [pder(F2, j) for j in range(L)]
            mx = mxdeg(n1 + n2)
            A = [pmul(fT, dFy[j], mx) if dFy[j] else {} for j in range(L)]
            B = [pmul(F2, dfy[j], mx) if dfy[j] else {} for j in range(L)]
            for v, (x, k) in enumerate(T[0]):
                for v2, (x2, k2) in enumerate(T2[0]):
                    if abs(x - x2) > 2 * R:
                        continue
                    r = {}
                    for j in range(L):
                        if abs(x - j) <= R and abs(x2 - j) <= R:
                            if k[j] and A[j]:
                                padd(r, A[j], ia2[j] * I * k[j] % p * inv(M2[j]) % p)
                            if k2[j] and B[j]:
                                padd(r, B[j], -ia2[j] * I * k2[j] % p * inv(MT[j]) % p)
                    if r:
                        add_to(out, join(T, T2, v, v2, nu), r)
    return out


def DE(E, f, nu, limit=N):
    out = {}
    for T, fT in f.items():
        n1 = size(T)
        MT = [Mcount(T, j) for j in range(L)]
        dfu = [pder(fT, L + j) for j in range(L)]
        if not any(dfu):
            continue
        for T2, E2 in E.items():
            n2 = size(T2)
            if n1 + n2 > limit:
                continue
            M2 = [Mcount(T2, j) for j in range(L)]
            dEy = [pder(E2, j) for j in range(L)]
            mx = mxdeg(n1 + n2)
            A = [pmul(dfu[j], dEy[j], mx) if (dfu[j] and dEy[j]) else {} for j in range(L)]
            for v, (x, k) in enumerate(T[0]):
                for v2, (x2, k2) in enumerate(T2[0]):
                    if abs(x - x2) > 2 * R:
                        continue
                    r = {}
                    for j in range(L):
                        if abs(x - j) <= R and abs(x2 - j) <= R and A[j]:
                            padd(r, A[j], ia2[j] * inv(MT[j] * M2[j]))
                    if r:
                        add_to(out, join(T, T2, v, v2, nu), r)
    return out


def QF(F):
    out = {}
    for T, f in F.items():
        k = kT(T)
        r = {}
        for j in range(L):
            if k[j]:
                padd(r, pmul(f, {mono(L + j): 1}, mxdeg(size(T))), -I * k[j])
        add_to(out, T, r)
    return out


def comb(*terms):
    out = {}
    for c, f in terms:
        for T, g in f.items():
            add_to(out, T, pscale(g, c))
    return out


def part(f, pred_tree=None, pred_mono=None):
    out = {}
    for T, g in f.items():
        if pred_tree and not pred_tree(T):
            continue
        h = {m: v for m, v in g.items() if pred_mono is None or pred_mono(m)}
        if h:
            out[T] = h
    return out


def blk(nu):
    return lambda T: 2 ** nu <= size(T) < 2 ** (nu + 1)


is0 = lambda T: not any(kT(T))
non0 = lambda T: any(kT(T))
degis = lambda i: (lambda m: sum(m) == i)
ymono = lambda m: sum(m[:L]) == 1 and sum(m[L:]) == 0
uymono = lambda m: sum(m[:L]) == 1 and sum(m[L:]) == 1
noY = lambda m: sum(m[:L]) == 0


def addmark(f, nu, io):
    out = {}
    for T, g in f.items():
        assert not any(m[0] == nu and m[1] == io for m in T[2])
        n = len(T[0])
        add_to(out, canon(T[0], T[1], T[2] + ((nu, io, tuple(range(n))),), T[3]), g)
    return out


def function(f):
    """sum over trees -> {(order,k): polynomial}"""
    out = {}
    for T, g in f.items():
        key = (size(T), kT(T))
        h = out.setdefault(key, {})
        padd(h, g, dT(T))
    return {k: v for k, v in out.items() if v}


def comps(nodes, edges):
    par = {v: v for v in nodes}

    def fd(x):
        while par[x] != x:
            x = par[x]
        return x
    for u, v in edges:
        par[fd(u)] = fd(v)
    c = defaultdict(set)
    for v in nodes:
        c[fd(v)].add(v)
    return [frozenset(s) for s in c.values()]


def admissible(T, level=None):
    nodes, edges, marks, root = T
    n = len(nodes)
    for u, v, s in edges:
        assert abs(nodes[u][0] - nodes[v][0]) <= 2 * R
    for x, k in nodes:
        assert all(abs(x - j) <= R for j in range(L) if k[j])
    assert len(comps(range(n), [(u, v) for u, v, s in edges])) == 1 and len(edges) == n - 1
    for nu, io, al in marks:
        al = set(al)
        assert root is None or root not in al
        ks = [sum(nodes[q][1][j] for q in al) for j in range(L)]
        assert any(ks), "T2: k_alpha = 0"
        assert 2 ** nu <= len(al) < 2 ** (nu + 1), "T2: size"
        for forest in ((range(n), edges), ([v for v in range(n) if v != root], [e for e in edges if root is None or root not in e[:2]])):
            cs = comps(forest[0], [(u, v) for u, v, s in forest[1] if s < nu])
            assert all(c <= al or not (c & al) for c in cs), "T2: union of constituents"
            assert len(comps(al, [(u, v) for u, v, s in forest[1] if s <= nu and u in al and v in al])) == 1, "T2: connected"
        for nup in range(0, 8):
            assert sum(1 for u, v, s in edges if u in al and v in al and s == nup) * 2 ** nup <= 4 * len(al), "T4"
        for nu2, io2, al2 in marks:
            if (nu2, io2) == (nu, io) and set(al2) != al:
                assert not (set(al2) & al), "T3"
    assert len(set(marks)) == len(marks)
    if level is not None:
        assert all(s < level for u, v, s in edges) and all(m[0] < level for m in marks)
        for nup in range(0, 8):
            assert sum(1 for u, v, s in edges if s == nup) * 2 ** nup <= 4 * n, "level: number of edges"


def typecheck(fam, shift):
    for T, g in fam.items():
        nm = len(T[2])
        for m in g:
            q = sum(m[L:])
            assert nm <= size(T) + shift + q, "number of marks"


# ---------------- the perturbation: polynomials in |z|^2 times exponentials, so that P_{x,k}(y) is a polynomial
def one_plus_y(js):
    r = {ZERO: 1}
    for j in js:
        r = pmul(r, {ZERO: 1, mono(j): 1}, 99)
    return r


H = {}
Pmon = []  # monomials of P for the check of identity 1: (coeff, alpha, beta)
for x in range(1, L - 1):
    terms = []
    c1 = rng.randrange(1, p)
    c2 = rng.randrange(1, p)
    # z_x^2 zbar_{x+1}^2 + c.c.
    terms += [(c1, {x: 2}, {x + 1: 2}), (c1, {x + 1: 2}, {x: 2})]
    if MODEL in 'BC':
        terms += [(c2, {x: 1, x + 1: 1}, {x: 1, x + 1: 1})]  # |z_x|^2|z_{x+1}|^2
    if MODEL == 'C':
        terms += [(c2, {x: 2, x - 1: 2}, {}), (c2, {}, {x: 2, x - 1: 2})]  # not gauge invariant
    for c, al, be in terms:
        Pmon.append((c, al, be))
        k = [0] * L
        amp = c
        js = []
        for j in range(L):
            e = al.get(j, 0) + be.get(j, 0)
            assert e % 2 == 0
            amp = amp * pow(a2[j], e // 2, p) % p
            js += [j] * (e // 2)
            k[j] = be.get(j, 0) - al.get(j, 0)
        add_to(H, canon(((x, tuple(k)),), (), (), None), pscale(one_plus_y(js), amp))

G = part(H, None, lambda m: sum(m) >= 2)
Pf = part(H, None, lambda m: sum(m) <= 1)
Pf = part(Pf, None, None)


def sqrt_series(j, conj, mx):
    # a_j (1+y_j)^{1/2}
    r = {}
    c = a[j]
    half = inv(2)
    for n in range(mx + 1):
        r[mono(j, n)] = c % p
        c = c * ((half - n) % p) % p * inv(n + 1) % p
    return r


def rooted(j, k0, f):
    k = [0] * L
    if k0:
        k[j] = k0
    return {canon(((j, tuple(k)),), (), (), 0): f}


Z = [rooted(j, -1, sqrt_series(j, 0, N + 1)) for j in range(L)]
Zb = [rooted(j, +1, sqrt_series(j, 0, N + 1)) for j in range(L)]
U = [rooted(j, 0, {mono(L + j): 1}) for j in range(L)]


def expX(f, F, E, nu, start=None):
    """sum_{q>=0} X^q f / q!"""
    out = {T: dict(g) for T, g in f.items()}
    cur = f
    q = 0
    while cur:
        q += 1
        cur = comb((1, bracket(cur, F, nu)), (-1, DE(E, cur, nu)))
        for T, g in cur.items():
            add_to(out, T, pscale(g, inv(fact(q))))
    return out


def fact(q):
    r = 1
    for i in range(2, q + 1):
        r *= i
    return r


nu = 0
while 2 ** nu <= N:
    R0 = part(Pf, lambda T: blk(nu)(T) and non0(T), degis(0))
    F0 = addmark(R0, nu, 0)
    E1s = part(comb((1, part(Pf, None, degis(1))), (1, QF(F0)), (1, part(bracket(G, F0, nu), None, degis(1)))), blk(nu))
    E1 = part(E1s, is0, ymono)
    R1 = part(comb((1, E1s), (-1, part(DE(E1, G, nu), None, degis(1)))), lambda T: blk(nu)(T) and non0(T))
    F1 = addmark(R1, nu, 1)
    F = comb((1, F0), (1, F1))
    E2 = part(comb((1, G), (1, bracket(G, F, nu)), (-1, DE(E1, G, nu))), lambda T: blk(nu)(T) and is0(T), uymono)
    E = comb((1, E1), (1, E2))
    for fam in (R0, F0, E1s, R1, F1, E2):
        for T in fam:
            admissible(T)
            assert sum(1 for m in T[2] if m[0] == nu) <= 2
            assert sum(1 for e in T[1] if e[2] == nu) <= 3
    typecheck(F, 0)
    typecheck(E, -1)
    GP = comb((1, G), (1, Pf))
    g = comb((1, QF(F)), (-1, E), (-1, R0), (-1, R1))
    new = expX(GP, F, E, nu)
    # sum_{q>=1} X^{q-1} g / q!
    cur = g
    q = 1
    while cur:
        for T, h in cur.items():
            add_to(new, T, pscale(h, inv(fact(q))))
        cur = comb((1, bracket(cur, F, nu)), (-1, DE(E, cur, nu)))
        q += 1
    # drop monomials of U (k=0 and no factor y)
    red = {}
    for T, h in new.items():
        z = is0(T)
        hh = {m: v for m, v in h.items() if not (z and noY(m))}
        if hh:
            red[T] = hh
    new = red
    for T in new:
        admissible(T, nu + 1)
    typecheck(new, -1)
    # Lemma 3.1 as functions
    fn = function(new)
    for (n, k), h in fn.items():
        if n < 2 ** (nu + 1):
            for m, v in h.items():
                assert sum(m) >= 2, ("Lemma 3.1 degree<=1", nu, n, k, m)
                assert not (not any(k) and uymono(m)), ("Lemma 3.1 uy", nu, n, k, m)
    G = part(new, None, lambda m: sum(m) >= 2)
    Pf = part(new, lambda T: size(T) >= 2 ** (nu + 1), lambda m: sum(m) <= 1)
    Z = [expX(f, F, E, nu) for f in Z]
    Zb = [expX(f, F, E, nu) for f in Zb]
    U = [comb((1, expX(f, {}, E, nu))) for f in U]
    print('step', nu, 'trees in F,E:', len(F), len(E), ' H:', len(new), ' Z:', [len(f) for f in Z], ' U:', [len(f) for f in U], flush=True)
    nu += 1

# ---------------- final checks
for f in Z + Zb + U:
    for T in f:
        admissible(T)
for f in U:
    typecheck(f, -1)
at0 = lambda f: {k: h[ZERO] for k, h in function(part(f, None, lambda m: sum(m) == 0)).items()}
for f in U:
    for T, h in f.items():
        if ZERO in h:
            assert len(T[2]) <= size(T) - 1


def smul(A, B):
    r = defaultdict(int)
    for (n1, k1), v1 in A.items():
        for (n2, k2), v2 in B.items():
            if n1 + n2 <= N:
                key = (n1 + n2, tuple(map(int.__add__, k1, k2)))
                r[key] = (r[key] + v1 * v2) % p
    return {k: v for k, v in r.items() if v}


Kz = [at0(f) for f in Z]
Kb = [at0(f) for f in Zb]
Uu = [at0(f) for f in U]
tot = 0
for j in range(L):
    lhs = {(n, k): I * sum(k[i] * om[i] for i in range(L)) % p * v % p for (n, k), v in Kz[j].items()}
    rhs = defaultdict(int)
    W = dict(Uu[j])
    W[(0, (0,) * L)] = (W.get((0, (0,) * L), 0) + om[j]) % p
    for key, v in smul(W, Kz[j]).items():
        rhs[key] = (rhs[key] - I * v) % p
    for c, al, be in Pmon:
        if be.get(j, 0):
            t = {(1, (0,) * L): c * be[j] % p}
            for i, e in al.items():
                for _ in range(e):
                    t = smul(t, Kz[i])
            for i, e in be.items():
                for _ in range(e - (1 if i == j else 0)):
                    t = smul(t, Kb[i])
            for key, v in t.items():
                rhs[key] = (rhs[key] - I * v) % p
    keys = set(lhs) | set(rhs)
    for key in keys:
        assert (lhs.get(key, 0) - rhs.get(key, 0)) % p == 0, ('identity 1', j, key)
    tot += len(keys)
for j in range(L):
    assert all(not any(k) for (n, k) in Uu[j]), 'U depends on theta'
print('N', N, 'L', L, 'model', MODEL, ': Lemma 3.1, (T1)-(T4), number of marks, identity 1 verified;', tot, 'coefficients; max marks in U:',
      max([len(T[2]) for f in U for T, h in f.items() if ZERO in h] or [0]))
