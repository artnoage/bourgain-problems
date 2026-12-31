"""Exact tests of Lemma 1.2, 1.3, 1.4 (auditor's own code)."""
import random
from lib_exact import *

rng = random.Random(2)
ok = {}


def rec(name, cond):
    a, b = ok.get(name, (0, 0))
    ok[name] = (a + bool(cond), b + 1)
    if not cond:
        print("FAIL", name)


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def nrm2(a):
    return sum((x * x for x in a), fmpq(0))


def J(a):
    m = nrm2(a)
    return [x / m for x in a]


def mob(p, lam, O, qq, x):
    return [s + lam * t for s, t in zip(p, matvec(O, J(sub(x, qq))))]


# -------------- Lemma 1.2(a)
for d in (2, 3, 5, 7, 8):
    S = Space(d)
    for it in range(12):
        # generic
        P = [rvec(rng, d) for _ in range(4)]
        # on a common circle: image of 4 points of a line under a Moebius map
        O, lam = rot(rng, d), fmpq(3, 2)
        p, qq, x0, u = [[t + fmpq(rng.randint(1, 1000), 1009) for t in rvec(rng, d)] for _ in range(4)]
        Pc = [mob(p, lam, O, qq, add(x0, [fmpq(t) * s for s in u])) for t in (0, 1, 3, -2)]
        # special ratio: a=0,b=oo,|c|=|e|, then moved by a Moebius map (a -> g(0), b -> p)
        c = [t + fmpq(rng.randint(1, 1000), 1013) for t in rvec(rng, d)]
        e = matvec(rot(rng, d), c)
        Ps = [mob(p, lam, O, qq, [fmpq(0)] * d), p, mob(p, lam, O, qq, c), mob(p, lam, O, qq, e)]
        # special ratio with e = s*rotation(c)  (c', e' independent, w1,w2 not parallel in general)
        for name, Q in (("generic", P), ("concircular", Pc), ("special ratio", Ps)):
            if len({tuple(str(t) for t in z) for z in Q}) < 4:
                continue
            vs = [S.v(z) for z in Q]
            k = rank(vs, S.n)
            if name == "special ratio":
                a, b, cc, ee = vs
                tau = S.B(a, b)
                c1, c2, e1, e2 = S.B(cc, b) / tau, S.B(cc, a) / tau, S.B(ee, b) / tau, S.B(ee, a) / tau
                rec("special ratio: (c1,e1)||(c2,e2)", c1 * e2 == c2 * e1)
            L = closure_algebra(S, [S.wedge(vs[0], vs[1]), S.wedge(vs[2], vs[3])])
            rec(f"1.2(a) {name}: algebra = L2 span", same(L, ext2(S, rref(vs, S.n)), S.D) and len(L) == k * (k - 1) // 2)
        # a=c: only a 2-dimensional algebra
        L = closure_algebra(S, [S.wedge(S.v(P[0]), S.v(P[1])), S.wedge(S.v(P[0]), S.v(P[2]))])
        rec("a=c: dimension 2 (not 3)", len(L) == 2)

# -------------- Lemma 1.2(b)
for d, l, l1 in ((5, 4, 4), (6, 4, 4), (7, 4, 4), (7, 4, 5), (8, 5, 5), (10, 5, 5)):
    S = Space(d)
    for it in range(6):
        for common in range(0, min(l, l1) + 1, 2):
            base = [S.v(rvec(rng, d, 3)) for _ in range(common)]
            B = lorentz(rng, S, l, base)
            B1 = lorentz(rng, S, l1, base)
            Bh = rref(B + B1, S.n)
            gens = ext2(S, B) + ext2(S, B1)
            A = closure_algebra(S, gens)
            rec("1.2(b): algebra(L2B+L2B1)=L2(B+B1)", same(A, ext2(S, Bh), S.D))
        # linked pair: B=Rw0+P0, B1=Rw0+P1 with orthogonal P0,P1 (needs 1+(l-1)+(l1-1)<=d+2)
        if l + l1 - 1 <= d + 2:
            w0 = add(S.v(rvec(rng, d, 3)), S.v(rvec(rng, d, 3)))
            if S.B(w0, w0) > 0:
                N = perp(S, [w0])
                P0 = rsub(rng, N, l - 1, S.n)
                N1 = perp(S, [w0] + P0)
                P1 = rsub(rng, N1, l1 - 1, S.n)
                B, B1 = [w0] + P0, [w0] + P1
                A = closure_algebra(S, ext2(S, B) + ext2(S, B1))
                rec("1.2(b): linked pair", same(A, ext2(S, rref(B + B1, S.n)), S.D))
                Bh = rref(B + B1, S.n)
        # types: V = ah L2Bh + Bh^E + C
        Bh = rref(B + B1, S.n)
        Bhp = perp(S, Bh) if len(Bh) < S.n else []
        for ah in (0, 1):
            e = rng.randint(0, len(Bhp))
            E = rsub(rng, Bhp, e, S.n)
            L2p = ext2(S, Bhp) if len(Bhp) > 1 else []
            C = rsub(rng, L2p, rng.randint(0, len(L2p)), S.D)
            V = rref((ext2(S, Bh) if ah else []) + (wedge_space(S, Bh, E) if E else []) + C, S.D)
            if not V:
                continue
            for BB in (B, B1):
                l2 = ext2(S, BB)
                bp = perp(S, BB)
                a = len(intersect(V, l2, S.D)) // len(l2)
                mid = intersect(V, wedge_space(S, BB, bp), S.D)
                rec("1.2(b): a equal", a == ah)
                if ah == 0:
                    rec("1.2(b): E equal", same(mid, wedge_space(S, BB, E), S.D) if E else not mid)

# -------------- Lemma 1.3
for d in (3, 5, 6, 7):
    S = Space(d)
    for it in range(20):
        kind = it % 4
        if kind == 0:
            O = rot(rng, d)
        elif kind == 1:  # -1
            O = [[fmpq(-int(i == j)) for j in range(d)] for i in range(d)]
        elif kind == 2:  # cyclic permutation of 3 coordinates (order 3), rest identity
            perm = [1, 2, 0] + list(range(3, d))
            O = [[fmpq(int(perm[i] == j)) for j in range(d)] for i in range(d)]
        else:  # rotation by a rational angle of infinite order in one plane, order 2 in another direction
            O = [[fmpq(int(i == j)) for j in range(d)] for i in range(d)]
            O[0][0], O[0][1], O[1][0], O[1][1] = fmpq(3, 5), fmpq(-4, 5), fmpq(4, 5), fmpq(3, 5)
            O[2][2] = fmpq(-1)
        t = fmpq(1, rng.randint(2, 5))
        # g0 = tO at 0, oo ; conjugate by a random Moebius map m: P=m(0), Q=m(oo)=p
        Om, lam = rot(rng, d), fmpq(2, 3)
        p, qq = [[t + fmpq(rng.randint(1, 1000), 1009) for t in rvec(rng, d)] for _ in range(2)]
        m = lambda w: tilde(S, p, lam, Om, qq, w)
        unit = [[fmpq(int(i == j)) for j in range(S.n)] for i in range(S.n)]
        # m acts by a matrix; g = m g0 m^-1.  We build V as Ad(m)(V0), V0 invariant under Ad(g0)
        g0 = lambda w: matvec(O, w[:d]) + [t * w[d], w[d + 1] / t]
        Ad0 = lambda X: [c for c in S.coords(
            fmpq_mat(S.n, S.n, [c for r in zip(*[g0(u) for u in unit]) for c in r]) * S.mat(X) *
            fmpq_mat(S.n, S.n, [c for r in zip(*[g0(u) for u in unit]) for c in r]).transpose())]
        o0, oo = S.v([fmpq(0)] * d), [fmpq(0)] * d + [fmpq(1), fmpq(0)]
        N = unit[:d]
        # random start vector with small support
        X = [fmpq(0)] * S.D
        for (r1, r2) in ((o0, N[rng.randrange(d)]), (oo, N[rng.randrange(d)]), (N[rng.randrange(d)], N[rng.randrange(d)]), (o0, oo)):
            if rng.random() < .7:
                X = add(X, [fmpq(rng.randint(1, 4)) * c for c in S.wedge(r1, r2)])
        if all(c == 0 for c in X):
            continue
        # smallest Ad(g0)-invariant subspace
        cur = rref([X], S.D)
        while True:
            nxt = rref(cur + [Ad0(Y) for Y in cur], S.D)
            if len(nxt) == len(cur):
                break
            cur = nxt
        gen = S.wedge(o0, oo)
        rec("1.3: ad(v(P)^v(Q)) V in V (P=0,Q=oo)", contained([S.bracket(gen, Y) for Y in cur], cur, S.D))
        # transported by m
        mm = [m(u) for u in unit]
        MM = fmpq_mat(S.n, S.n, [c for r in zip(*mm) for c in r])
        cur2 = [S.coords(MM * S.mat(Y) * MM.transpose()) for Y in cur]
        P, Q = mob(p, lam, Om, qq, [fmpq(0)] * d), p
        rec("1.3: general P,Q", contained([S.bracket(S.wedge(S.v(P), S.v(Q)), Y) for Y in cur2], cur2, S.D))

# -------------- Lemma 1.4: counterexamples for d>=3p+2
for d, p in ((5, 1), (7, 1), (8, 2), (9, 2), (10, 2), (11, 3)):
    S = Space(d)
    assert d >= 3 * p + 2
    for it in range(4):
        B = lorentz(rng, S, p + 2)
        E = rsub(rng, perp(S, B), p + 1, S.n)
        F = B + E
        E1 = rsub(rng, perp(S, F), p + 1, S.n)
        rec(f"1.4(a) fails, d={d}, p={p}", all(S.kappa(S.wedge(b, e), S.wedge(b1, e1)) == 0
                                             for b in B for e in E for b1 in B for e1 in E1))
        # (b)
        B1 = lorentz(rng, S, p + 2)
        E1 = rsub(rng, perp(S, B1), p + 1, S.n)
        Bo = rsub(rng, perp(S, B1 + E1), p + 1, S.n)
        while True:
            w = add(rcomb(rng, B1, S.n), rcomb(rng, E1, S.n))
            if S.B(w, w) > 0 and any(S.B(w, e) != 0 for e in E1):
                break
        B = Bo + [w]
        L2 = ext2(S, B)
        rec(f"1.4(b) fails, d={d}, p={p}", rank(B, S.n) == p + 2 and
            all(S.kappa(X, S.wedge(b1, e1)) == 0 for X in L2 for b1 in B1 for e1 in E1) and
            any(S.B(b, e1) != 0 for b in B for e1 in E1))
        # (c)
        while True:
            w0 = add(S.v(rvec(rng, d, 3)), S.v(rvec(rng, d, 3)))
            if S.B(w0, w0) > 0:
                break
        P0 = rsub(rng, perp(S, [w0]), p + 1, S.n)
        P1 = rsub(rng, perp(S, [w0] + P0), p + 1, S.n)
        E2 = rsub(rng, perp(S, [w0] + P0 + P1), p + 1, S.n)
        B, B1 = [w0] + P0, [w0] + P1
        rec(f"1.4(c) fails, d={d}, p={p}", rank(B, S.n) == p + 2 == rank(B1, S.n) and rank(E2, S.n) == p + 1 and
            all(S.kappa(X, Y) == 0 for X in ext2(S, B) for Y in ext2(S, B1)) and
            all(S.B(e, b) == 0 for e in E2 for b in B + B1))

# -------------- Lemma 1.4 for d<=3p+1: rank inequality used in the second derivation, on random and on
# partially orthogonal data (as many orthogonality relations as the dimension allows)
for d, p in ((5, 2), (6, 2), (7, 2), (8, 3), (9, 3), (10, 3)):
    S = Space(d)
    for it in range(12):
        B = lorentz(rng, S, p + 2)
        if d - p < p + 1:
            continue
        E = rsub(rng, perp(S, B), p + 1, S.n)
        B1 = B if it % 3 == 0 else lorentz(rng, S, p + 2, B[:rng.randint(0, p + 1)])
        # E1 in B1^perp, containing as much of (B+E)^perp as possible
        Fp = perp(S, B + E)
        I = intersect(Fp, perp(S, B1), S.n)
        E1 = list(I)[:p + 1]
        while len(E1) < p + 1:
            c = E1 + [rcomb(rng, perp(S, B1), S.n)]
            if rank(c, S.n) == len(c):
                E1 = c
        rec("d<=3p+1: (B+E)^perp has dim <=p", len(Fp) <= p)
        M = [[S.B(f, f1) for f1 in B1 + E1] for f in B + E]
        rec("rank of the form on (B+E)x(B1+E1) >= p+3", rank(M, 2 * p + 3) >= p + 3)
        rec("1.4(a) holds", any(S.kappa(S.wedge(b, e), S.wedge(b1, e1)) != 0 for b in B for e in E for b1 in B1 for e1 in E1))
        N = [[S.B(f, f1) for f1 in B1 + E1] for f in B]
        rec("rank of the form on Bx(B1+E1) >= 2", rank(N, 2 * p + 3) >= 2)
for k, (a, b) in ok.items():
    print(f"{k:55s} {a}/{b}")
