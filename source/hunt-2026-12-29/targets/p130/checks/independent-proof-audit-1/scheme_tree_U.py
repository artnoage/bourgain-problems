#!/usr/bin/env python3
"""Auditor's own implementation of Sections 2-3 with EXPLICIT trees (positions, vectors k(v), steps, marks, factors 1/M_T(j)).

Families are literal: the coefficients hat f_T never see omega.  Tests:
 (1) every tree in G^+,P^+ is of level nu+1 (T1)-(T4) ; every rooted tree is admissible;
 (2) number of marks = |T|-1+q (type I), also for rooted trees of u_j ;
 (3) with the SAME numbers c_T the identity 1 of Prop 3.5 and the Birkhoff test hold for several omega.
"""
import sys, random, itertools, time
from collections import defaultdict
p = 10**18 + 9
def inv(a): return pow(a % p, p - 2, p)
g = 2
while True:
    im = pow(g, (p - 1) // 4, p)
    if im * im % p == p - 1: break
    g += 1
Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
model = sys.argv[3] if len(sys.argv) > 3 else "chain"
Dmax = Nmax + 1
rnd = lambda: random.randrange(2, p - 2)
half = inv(2)
R = 1
S = 4                      # Lambda = {0,1,2,3}, Lambda° = {1,2}
def e(j): return tuple(1 if i == j else 0 for i in range(S))
def add(x, y): return tuple(i + j for i, j in zip(x, y))
zero = (0,) * S
a = [rnd() for _ in range(S)]; a2 = [x * x % p for x in a]; ia2 = [inv(x) for x in a2]
def binom_half(num, n):
    r = 1; al = num * half % p
    for i in range(n): r = r * ((al - i) % p) % p * inv(i + 1) % p
    return r
def sym(d):
    r = defaultdict(int)
    for (al, be), c in d.items():
        r[(al, be)] = (r[(al, be)] + c) % p; r[(be, al)] = (r[(be, al)] + c) % p
    return dict(r)
if model == "chain":     # hopping type terms; P_1 on sites 0,1,2 ; P_2 on sites 1,2,3
    PX = {1: sym({((0,2,0,0),(0,1,1,0)): rnd(), ((1,1,0,0),(1,1,0,0)): rnd()}),
          2: sym({((0,1,1,0),(0,0,2,0)): rnd(), ((0,1,0,1),(0,0,2,0)): rnd()})}
elif model == "nongauge":
    PX = {1: sym({((1,2,0,0),(0,0,1,0)): rnd(), ((0,1,1,0),(0,1,1,0)): rnd()}),
          2: sym({((0,2,1,0),(0,0,0,1)): rnd()})}
elif model == "small":   # few node types, allows order 5
    PX = {1: sym({((0,2,0,0),(0,1,1,0)): rnd()}), 2: sym({((0,1,1,0),(0,0,2,0)): rnd()})}
P = defaultdict(int)
for x in PX:
    for key, c in PX[x].items(): P[key] = (P[key] + c) % p
P = dict(P)

# ---------- trees ----------
class Tree:
    __slots__ = ("x", "k", "edges", "marks", "root", "key", "kT", "n")
    def __init__(s, x, k, edges, marks, root=None):
        s.x, s.k, s.edges, s.marks, s.root = x, k, edges, marks, root
        s.n = len(x) - (1 if root is not None else 0)
        kT = zero
        for v in k: kT = add(kT, v)
        s.kT = kT; s.key = canon(s)
def canon(T):
    N = len(T.x); adj = [[] for _ in range(N)]
    typ = [[] for _ in range(N)]
    for (nu, io, al) in T.marks:
        for v in al: typ[v].append((nu, io))
    lab = [(T.x[v], T.k[v], tuple(sorted(typ[v])), v == T.root) for v in range(N)]
    for (u, v, s) in T.edges:
        inside = tuple(sorted((nu, io) for (nu, io, al) in T.marks if u in al and v in al))
        adj[u].append((v, s, inside)); adj[v].append((u, s, inside))
    def rec(v, par):
        return (lab[v], tuple(sorted((s, ins, rec(w, v)) for (w, s, ins) in adj[v] if w != par)))
    if T.root is not None: return rec(T.root, -1)
    return min(rec(v, -1) for v in range(N))
def Sset(T, nodes=None):
    r = set()
    for v in (range(len(T.x)) if nodes is None else nodes): r |= {j for j in range(S) if abs(T.x[v] - j) <= R}
    return r
def M(T, j): return sum(1 for v in range(len(T.x)) if abs(T.x[v] - j) <= R)
def join(T, Tp, v, vp, nu):
    N = len(T.x); assert Tp.root is None
    return Tree(T.x + Tp.x, T.k + Tp.k, T.edges + [(u + N, w + N, s) for (u, w, s) in Tp.edges] + [(v, vp + N, nu)],
                T.marks + [(m, io, frozenset(w + N for w in al)) for (m, io, al) in Tp.marks], T.root)

# family: dict key -> [Tree, poly] ; poly: dict (m,q)->coef
def add_to(fam, T, poly):
    if not poly: return
    if T.key not in fam: fam[T.key] = [T, defaultdict(int)]
    d = fam[T.key][1]
    for key, c in poly.items(): d[key] = (d[key] + c) % p
def fclean(fam):
    out = {}
    for key, (T, d) in fam.items():
        L = Dmax - T.n
        d2 = {k: c % p for k, c in d.items() if c % p and sum(k[0]) + sum(k[1]) <= L}
        if d2: out[key] = [T, d2]
    return out
def flin(*terms):
    out = {}
    for co, f in terms:
        for T, d in f.values(): add_to(out, T, {k: co * c % p for k, c in d.items()})
    return fclean(out)
def dy(d, j): return {(m[:j] + (m[j] - 1,) + m[j + 1:], q): c * m[j] % p for (m, q), c in d.items() if m[j]}
def du(d, j): return {(m, q[:j] + (q[j] - 1,) + q[j + 1:]): c * q[j] % p for (m, q), c in d.items() if q[j]}
def pmul(d1, d2, L):
    out = defaultdict(int)
    for (m, q), c in d1.items():
        for (m2, q2), c2 in d2.items():
            if sum(m) + sum(q) + sum(m2) + sum(q2) <= L:
                out[(add(m, m2), add(q, q2))] = (out[(add(m, m2), add(q, q2))] + c * c2) % p
    return out
def fbracket(f, F, nu):
    out = {}
    byn = defaultdict(list)
    for Tp, dp in F.values(): byn[Tp.n].append((Tp, dp))
    for T, d in f.values():
        for Tp, dp in (z for m in range(Nmax - T.n + 1) for z in byn.get(m, ())):
            n = T.n + Tp.n
            for v in range(len(T.x)):
                for vp in range(len(Tp.x)):
                    if abs(T.x[v] - Tp.x[vp]) > 2 * R: continue
                    acc = defaultdict(int)
                    for j in range(S):
                        if abs(T.x[v] - j) > R or abs(Tp.x[vp] - j) > R: continue
                        if T.k[v][j]:
                            co = im * T.k[v][j] % p * inv(M(Tp, j)) % p * ia2[j] % p
                            for key, c in pmul(d, dy(dp, j), Dmax - n).items(): acc[key] = (acc[key] + co * c) % p
                        if Tp.k[vp][j]:
                            co = -im * Tp.k[vp][j] % p * inv(M(T, j)) % p * ia2[j] % p
                            for key, c in pmul(dp, dy(d, j), Dmax - n).items(): acc[key] = (acc[key] + co * c) % p
                    acc = {k: c for k, c in acc.items() if c}
                    if acc: add_to(out, join(T, Tp, v, vp, nu), acc)
    return fclean(out)
def fDE(E, f, nu):
    out = {}
    byn = defaultdict(list)
    for Tp, dp in E.values():
        assert Tp.kT == zero and all(sum(m) == 1 for (m, q) in dp)
        byn[Tp.n].append((Tp, dp))
    for T, d in f.values():
        for Tp, dp in (z for m in range(Nmax - T.n + 1) for z in byn.get(m, ())):
            n = T.n + Tp.n
            for v in range(len(T.x)):
                for vp in range(len(Tp.x)):
                    if abs(T.x[v] - Tp.x[vp]) > 2 * R: continue
                    acc = defaultdict(int)
                    for j in range(S):
                        if abs(T.x[v] - j) > R or abs(Tp.x[vp] - j) > R: continue
                        co = ia2[j] * inv(M(T, j)) % p * inv(M(Tp, j)) % p
                        for key, c in pmul(dy(dp, j), du(d, j), Dmax - n).items(): acc[key] = (acc[key] + co * c) % p
                    acc = {k: c for k, c in acc.items() if c}
                    if acc: add_to(out, join(T, Tp, v, vp, nu), acc)
    return fclean(out)
def fQ(F):
    out = {}
    for T, d in F.values():
        acc = defaultdict(int)
        for j in range(S):
            if T.kT[j]:
                for (m, q), c in d.items(): acc[(m, add(q, e(j)))] = (acc[(m, add(q, e(j)))] - im * T.kT[j] * c) % p
        add_to(out, T, acc)
    return fclean(out)
def part(f, tree_pred, mono_pred):
    out = {}
    for T, d in f.values():
        if tree_pred(T):
            d2 = {k: c for k, c in d.items() if mono_pred(k[0], k[1])}
            if d2: out[T.key] = [T, d2]
    return out
def fLinv(f, nu, io):
    out = {}
    for T, d in f.values():
        assert T.kT != zero and 2**nu <= T.n < 2**(nu + 1) and not any(m[0] == nu and m[1] == io for m in T.marks)
        T2 = Tree(T.x, T.k, T.edges, T.marks + [(nu, io, frozenset(range(len(T.x))))])
        assert T2.key not in out
        out[T2.key] = [T2, dict(d)]
    return out

# ---------- admissibility ----------
def components(N, edges, nodes=None):
    nodes = set(range(N)) if nodes is None else set(nodes); par = {v: v for v in nodes}
    def find(v):
        while par[v] != v: v = par[v]
        return v
    for (u, v, s) in edges:
        if u in nodes and v in nodes: par[find(u)] = find(v)
    comp = defaultdict(set)
    for v in nodes: comp[find(v)].add(v)
    return [frozenset(c) for c in comp.values()]
def check_admissible(T):
    N = len(T.x)
    assert len(T.edges) == N - 1 and len(components(N, T.edges)) == 1, 'tree'
    for (u, v, s) in T.edges: assert abs(T.x[u] - T.x[v]) <= 2 * R
    for (nu, io, al) in T.marks:
        kal = zero
        for v in al: kal = add(kal, T.k[v])
        assert kal != zero, "T2 k"
        assert 2**nu <= len(al) < 2**(nu + 1), "T2 size"
        for c in components(N, [ed for ed in T.edges if ed[2] < nu]): assert c <= al or not (c & al), "T2 union"
        assert len(components(N, [ed for ed in T.edges if ed[2] <= nu], al)) == 1, "T2 connected"
        assert T.root not in al, "root in mark"
        cnt = defaultdict(int)
        for (u, v, s) in T.edges:
            if u in al and v in al: cnt[s] += 1
        for s, c in cnt.items(): assert c * 2**s <= 4 * len(al), "T4"
        for (nu2, io2, al2) in T.marks:
            if (nu2, io2) == (nu, io) and al2 is not al: assert not (al & al2), "T3"
def check_level(T, nu):
    check_admissible(T)
    assert all(s < nu for (_, _, s) in T.edges) and all(m[0] < nu for m in T.marks)
    cnt = defaultdict(int)
    for ed in T.edges: cnt[ed[2]] += 1
    for s, c in cnt.items(): assert c * 2**s <= 4 * T.n
def check_marks(f, shift):     # equality #D(T) = |T| + shift + q
    for T, d in f.values():
        for (m, q) in d: assert len(T.marks) == T.n + shift + sum(q), "marks"

# ---------- start ----------
G0 = {}
for x in PX:
    for (al, be), c in PX[x].items():
        k = tuple(b - u for u, b in zip(al, be)); s = add(al, be); co = c
        for j in range(S): co = co * pow(a[j], s[j], p) % p
        d = defaultdict(int)
        for m in itertools.product(range(Dmax), repeat=S):
            if sum(m) <= Dmax - 1 and all(m[j] == 0 or s[j] for j in range(S)):
                cc = co
                for j in range(S): cc = cc * binom_half(s[j], m[j]) % p
                if cc: d[(m, zero)] = cc
        add_to(G0, Tree([x], [k], [], []), d)
notU = lambda T, m, q: not (T.kT == zero and sum(m) == 0)
def dropU(f):
    out = {}
    for T, d in f.values():
        d2 = {k: c for k, c in d.items() if notU(T, *k)}
        if d2: out[T.key] = [T, d2]
    return out
GP = dropU(fclean(G0))
def rooted(j, kind):
    if kind == "u": T = Tree([j], [zero], [], [], 0); return {T.key: [T, {(zero, e(j)): 1}]}
    s = -1 if kind == "z" else 1
    T = Tree([j], [tuple(s * x for x in e(j))], [], [], 0)
    return {T.key: [T, {(tuple(n * x for x in e(j)), zero): a[j] * binom_half(1, n) % p for n in range(Dmax + 1)}]}
Z = []; Zb = []; U = [rooted(j, "u") for j in range(S)]
dg = lambda i: (lambda m, q: sum(m) + sum(q) == i)
allT = lambda T: True
nu = 0; t0 = time.time()
while 2**nu <= Nmax:
    lo, hi = 2**nu, 2**(nu + 1); blk = lambda T: lo <= T.n < hi
    Pp = part(GP, lambda T: T.n >= lo, lambda m, q: sum(m) + sum(q) <= 1)
    G = part(GP, allT, lambda m, q: sum(m) + sum(q) >= 2)
    F0 = fLinv(part(Pp, lambda T: blk(T) and T.kT != zero, dg(0)), nu, 0); R0 = part(Pp, lambda T: blk(T) and T.kT != zero, dg(0))
    E1s = part(flin((1, part(Pp, allT, dg(1))), (1, fQ(F0)), (1, part(fbracket(G, F0, nu), allT, dg(1)))), blk, lambda m, q: True)
    E1 = part(E1s, lambda T: T.kT == zero, lambda m, q: sum(m) == 1 and sum(q) == 0)
    R1 = part(flin((1, E1s), (-1, part(fDE(E1, G, nu), allT, dg(1)))), lambda T: blk(T) and T.kT != zero, lambda m, q: True)
    F1 = fLinv(R1, nu, 1); F = flin((1, F0), (1, F1))
    E2 = part(flin((1, G), (1, fbracket(G, F, nu)), (-1, fDE(E1, G, nu))), lambda T: blk(T) and T.kT == zero, lambda m, q: sum(m) == 1 and sum(q) == 1)
    E = flin((1, E1), (1, E2))
    for f in (R0, E1s, E1, R1, E2): check_marks(f, -1)
    check_marks(F, 0)
    for f in (R0, F0, E1s, R1, F1, E2, F):
        for T, d in f.values(): check_admissible(T)
    X = lambda f: flin((1, fbracket(f, F, nu)), (-1, fDE(E, f, nu)))
    def expX(f, first=None):
        """sum_{p>=0} X^p f/p! + sum_{p>=1} X^{p-1} first/p! """
        tot = f; cur = f; r = 1
        while cur:
            cur = flin((inv(r), X(cur))); tot = flin((1, tot), (1, cur)); r += 1
        if first is not None:
            cur = first; r = 1
            while cur:
                tot = flin((1, tot), (1, cur)); r += 1; cur = flin((inv(r), X(cur)))
        return tot
    gfam = flin((1, fQ(F)), (-1, E), (-1, R0), (-1, R1))
    GP = dropU(expX(flin((1, G), (1, Pp)), gfam))                         # (3.4)
    # P^+ : drop trees with |T|<2^{nu+1} of degree <=1 (their sum vanishes by Lemma 3.1 - tested below through identity 1)
    out = {}
    ndrop = 0
    for T, d in GP.values():
        d2 = {k: c for k, c in d.items() if not (sum(k[0]) + sum(k[1]) <= 1 and T.n < hi)}
        ndrop += len(d) - len(d2)
        if d2: out[T.key] = [T, d2]
    GP = out
    for T, d in GP.values(): check_level(T, nu + 1)
    check_marks(GP, -1)
    Z = [expX(f) for f in Z]; Zb = [expX(f) for f in Zb]
    # as in the proof of Prop. 3.5: for functions of u alone X f = -D_E f  (the family bracket {f,F} sums to 0 but not tree by tree)
    def expXu(f):
        tot = f; cur = f; r = 1
        while cur:
            cur = flin((-inv(r), fDE(E, f if r == 0 else cur, nu))); tot = flin((1, tot), (1, cur)); r += 1
        return tot
    U = [expXu(f) for f in U]
    for f in Z + Zb + U:
        for T, d in f.values(): check_admissible(T)
    for f in U: check_marks(f, -1)
    print(f"step {nu}: trees F {len(F)} E1 {len(E1)} E2 {len(E2)} G+P {len(GP)} (monomials dropped from P^+ {ndrop}), rooted z {[len(f) for f in Z]} u {[len(f) for f in U]} : T1-T4, level, mark count ok [{time.time()-t0:.1f}s]", flush=True)
    nu += 1

at0 = lambda f: [(T, d[(zero, zero)]) for T, d in f.values() if (zero, zero) in d]
KT = [at0(f) for f in Z]; KbT = [at0(f) for f in Zb]; UT = [at0(f) for f in U]
print("trees with c_T != 0: u", [len(x) for x in UT], " max marks-|T| in u:", max(len(T.marks) - T.n for x in UT for T, c in x if T.n))


def pbr(f, h):
    out = [defaultdict(int) for _ in range(Nmax + 1)]
    for n1 in range(Nmax + 1):
        for n2 in range(Nmax + 1 - n1):
            o = out[n1 + n2]
            for (al, be), c in f[n1].items():
                for (al2, be2), c2 in h[n2].items():
                    cc = None
                    for j in range(S):
                        w = al[j] * be2[j] - be[j] * al2[j]
                        if w:
                            if cc is None: cc = (-im) * c % p * c2 % p; A = add(al, al2); B = add(be, be2)
                            key = (A[:j] + (A[j] - 1,) + A[j + 1:], B[:j] + (B[j] - 1,) + B[j + 1:]); o[key] = (o[key] + cc * w) % p
    return [{k: c for k, c in x.items() if c} for x in out]
def birkhoff(om, pert=0):
    def dT(T):
        r = 1
        for (m, io, al) in T.marks:
            kal = zero
            for v in al: kal = add(kal, T.k[v])
            r = r * inv(im * sum(x * y for x, y in zip(kal, om))) % p
        return r
    Un = []
    for L in UT:
        o = [0] * (Nmax + 1)
        for T, c in L:
            assert T.kT == zero
            o[T.n] = (o[T.n] + c * dT(T)) % p
        Un.append(o)
    if pert: Un[1][pert] = (Un[1][pert] + 1) % p
    HH = [defaultdict(int) for _ in range(Nmax + 1)]
    for j in range(S):
        HH[0][(e(j), e(j))] = om[j]
        for n in range(1, Nmax + 1): HH[n][(e(j), e(j))] = Un[j][n]
    for key, c in P.items(): HH[1][key] = (HH[1][key] + c) % p
    HH = [{k: c for k, c in x.items() if c} for x in HH]
    for n in range(1, Nmax + 1):
        chi = [dict() for _ in range(Nmax + 1)]
        for (al, be), c in HH[n].items():
            if al != be: chi[n][(al, be)] = (-c) * inv(im * sum(o * (x - y) for o, x, y in zip(om, al, be))) % p
        cur = HH; tot = [dict(x) for x in HH]; r = 1
        while any(cur):
            cur = pbr(cur, chi); iv = inv(r); cur = [{k: c * iv % p for k, c in x.items()} for x in cur]
            for m in range(Nmax + 1):
                for k, c in cur[m].items(): tot[m][k] = (tot[m].get(k, 0) + c) % p
            r += 1
        HH = [{k: c for k, c in x.items() if c} for x in tot]
        assert all(al == be for (al, be) in HH[n])
    bad = 0
    for n in range(1, Nmax + 1):
        for j in range(S):
            s = 0
            for (al, be), c in HH[n].items():
                if al[j]:
                    t = c * al[j] % p
                    for l in range(S): t = t * pow(a2[l], al[l] - (1 if l == j else 0), p) % p
                    s = (s + t) % p
            if s: bad += 1
    return bad, Un
for t in range(3):
    om = [rnd() for _ in range(S)]
    b, Un = birkhoff(om); b2, _ = birkhoff(om, pert=Nmax)
    print(f"omega sample {t}: explicit-tree U in the Birkhoff test: nonzero values {b} (control with U changed at the last order: {b2}); nonzero U_n {[[int(x != 0) for x in u] for u in Un]}", flush=True)
