"""Exact checks for the report:
 1. explicit counterexamples to Lemma 1.4 (a),(b),(c) for d>=3p+2 in a B-orthonormal basis f_0 (+), f_1,...,f_{d+1} (-)
 2. short proof of Lemma 1.2(a): a^c', a^e', b^c', b^e' are obtained from a^w1, b^w2, c'^e' alone
 3. Casimir operator of L2B on L2B, B^B^perp, L2B^perp: eigenvalues 2(l-2), l-1, 0 (up to a common factor)"""
import random
from fractions import Fraction as Fr
from lib_exact import *

rng = random.Random(5)


# 1. form diag(1,-1,...,-1) on Q^{d+2}; kappa on decomposables
def B(x, y):
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))


def kap(a, b, c, e):
    return B(a, c) * B(b, e) - B(a, e) * B(b, c)


for d, p in ((5, 1), (7, 1), (8, 2), (9, 2), (10, 2)):
    f = [[int(i == j) for j in range(d + 2)] for i in range(d + 2)]
    # (a)
    b0, e0, b1, e1 = f[:p + 2], f[p + 2:2 * p + 3], f[:p + 2], f[2 * p + 3:3 * p + 4]
    A = all(kap(b, e, bb, ee) == 0 for b in b0 for e in e0 for bb in b1 for ee in e1) and len(e1) == p + 1
    # (b)
    B1, E1 = f[:p + 2], f[p + 2:2 * p + 3]
    w = [2 * x + y for x, y in zip(f[0], f[p + 2])]
    BB = f[2 * p + 3:3 * p + 4] + [w]
    Bb = (len(BB) == p + 2 and B(w, w) == 3 and B(w, f[p + 2]) == -1 and
          all(kap(x, y, bb, ee) == 0 for x in BB for y in BB for bb in B1 for ee in E1))
    # (c)
    C0, C1, E2 = f[:p + 2], [f[0]] + f[p + 2:2 * p + 3], f[2 * p + 3:3 * p + 4]
    Cc = (len(C1) == p + 2 and len(E2) == p + 1 and all(B(e, x) == 0 for e in E2 for x in C0 + C1) and
          all(kap(x, y, z, t) == 0 for x in C0 for y in C0 for z in C1 for t in C1))
    print("d=%2d p=%d: (a) fails: %s, (b) fails: %s, (c) fails: %s" % (d, p, A, Bb, Cc))

# 2.
n = fail = 0
for d in (3, 5, 7):
    S = Space(d)
    for it in range(30):
        O = rot(rng, d)
        p0, q0, x0, u = [[t + fmpq(rng.randint(1, 1000), 1009) for t in rvec(rng, d)] for _ in range(4)]

        def mob(x):
            y = [s - t for s, t in zip(x, q0)]
            m = sum((s * s for s in y), fmpq(0))
            return [s + t for s, t in zip(p0, matvec(O, [s / m for s in y]))]
        if it % 2:
            pts = [mob([s + fmpq(t) * r for s, r in zip(x0, u)]) for t in (0, 1, 3, -2)]
        else:
            pts = [rvec(rng, d) for _ in range(4)]
        if len({tuple(map(str, z)) for z in pts}) < 4:
            continue
        a, b, c, e = [S.v(z) for z in pts]
        tau = S.B(a, b)
        c1, c2, e1, e2 = S.B(c, b) / tau, S.B(c, a) / tau, S.B(e, b) / tau, S.B(e, a) / tau
        cp = [z - c1 * x - c2 * y for x, y, z in zip(a, b, c)]
        ep = [z - e1 * x - e2 * y for x, y, z in zip(a, b, e)]
        w1 = [c1 * y - e1 * x for x, y in zip(cp, ep)]
        w2 = [c2 * y - e2 * x for x, y in zip(cp, ep)]
        area = S.wedge(cp, ep)
        dep = all(t == 0 for t in area)
        for (x, w) in ((a, w1), (b, w2)):
            have = [S.wedge(x, w)]
            if not dep:
                have.append(S.bracket(area, S.wedge(x, w)))
            ok = contained([S.wedge(x, cp), S.wedge(x, ep)], have, S.D)
            n += 1
            fail += not ok
print("2. short proof of Lemma 1.2(a): %d checks, %d failures" % (n, fail))

# 3.
for d, l in ((5, 4), (7, 4), (7, 5), (6, 3)):
    S = Space(d)
    Bs = lorentz(rng, S, l)
    Bp = perp(S, Bs)
    L2 = ext2(S, Bs)
    K = fmpq_mat(len(L2), len(L2), [S.kappa(x, y) for x in L2 for y in L2]).inv()

    def cas(W):
        out = [fmpq(0)] * S.D
        ad = [S.bracket(x, W) for x in L2]
        for i in range(len(L2)):
            for j in range(len(L2)):
                if K[i, j] != 0:
                    t = S.bracket(L2[i], ad[j])
                    out = [s + K[i, j] * r for s, r in zip(out, t)]
        return out
    ev = []
    for W in (rcomb(rng, L2, S.D), rcomb(rng, wedge_space(S, Bs, Bp), S.D), rcomb(rng, ext2(S, Bp), S.D)):
        Z = cas(W)
        i = next(i for i in range(S.D) if W[i] != 0)
        lam = Z[i] / W[i]
        ev.append(str(lam) if all(z == lam * w for z, w in zip(Z, W)) else "not an eigenvector")
    print("3. d=%d dim B=%d: Casimir on L2B, B^B^perp, L2B^perp: %s   (2(l-2)=%d, l-1=%d)" % (d, l, ev, 2 * (l - 2), l - 1))
