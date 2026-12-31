#!/usr/bin/env python3
"""Exact rational tests for Section 9 (outside Sections 2 to 5).

(1) Lemma 9.2: the identities (9.3), (9.4), (9.5) and the last claim.
(2) Lemma 9.1(d): dim L_x(V) = a p + dim E.
(3) Lemma 9.4: the condition d <= 3p+1 is needed in (a) and (c): for d = 3p+2 there
    are examples in which the forbidden orthogonality holds.
(4) The scaling used in finding F1: the lift M of a similarity x -> Rx+x0 preserves the
    form, M v(x) = R^{-1} v(Rx+x0), and L_{sx}(Ad(M)X) = R L_x(X).
Conventions as in Section 2: B(o,t) = o_{d+1}t_{d+2}+o_{d+2}t_{d+1}-2<o',t'>,
(a^b)w = B(b,w)a - B(a,w)b, kappa(a^b,c^e) = B(a,c)B(b,e)-B(a,e)B(b,c).
All arithmetic is in Fractions.
"""
import random
from fractions import Fraction as Fr
from itertools import combinations

random.seed(402)


def rf():
    q = random.randint(1001, 1999)
    return Fr(random.randint(-9 * q, 9 * q), q)


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), Fr(0))


def add(u, v):
    return [a + b for a, b in zip(u, v)]


def scal(c, u):
    return [c * a for a in u]


def BB(o, t, d):
    return o[d] * t[d + 1] + o[d + 1] * t[d] - 2 * dot(o[:d], t[:d])


def vv(x):
    return list(x) + [dot(x, x), Fr(1)]


def Dx(x, k):
    return list(k) + [2 * dot(x, k), Fr(0)]


def wedge(a, b):
    return [a[i] * b[j] - a[j] * b[i] for i, j in combinations(range(len(a)), 2)]


def act(X, w, d):
    """X in coordinates of the basis e_i ^ e_j, acting on w"""
    n = d + 2
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    g = [BB(I[i], w, d) for i in range(n)]
    out = [Fr(0)] * n
    for c, (i, j) in zip(X, combinations(range(n), 2)):
        if c:
            out[i] += c * g[j]
            out[j] -= c * g[i]
    return out


def bracket(X, Y, d):
    n = d + 2
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    XI = [act(X, I[i], d) for i in range(n)]
    out = [Fr(0)] * (n * (n - 1) // 2)
    for c, (i, j) in zip(Y, combinations(range(n), 2)):
        if c:
            out = add(out, scal(c, add(wedge(XI[i], I[j]), wedge(I[i], XI[j]))))
    return out


def kap(X, Y, d):
    n = d + 2
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    G = [[BB(I[i], I[j], d) for j in range(n)] for i in range(n)]
    idx = list(combinations(range(n), 2))
    s = Fr(0)
    for a, (i, j) in zip(X, idx):
        if a:
            for b, (k, l) in zip(Y, idx):
                if b:
                    s += a * b * (G[i][k] * G[j][l] - G[i][l] * G[j][k])
    return s


def Lx(x, X, d):
    I = [[Fr(int(i == j)) for j in range(d)] for i in range(d)]
    return [kap(X, wedge(vv(x), Dx(x, I[i])), d) for i in range(d)]


def rank(rows):
    M = [list(r) for r in rows]
    r = 0
    if not M:
        return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r


def solve(A, b):
    """solve A z = b for square nonsingular A"""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        f = M[c][c]
        M[c] = [x / f for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                g = M[i][c]
                M[i] = [x - g * y for x, y in zip(M[i], M[c])]
    return [row[n] for row in M]


def perp_part(w, basis, d):
    """w minus its projection to span(basis) along the orthogonal complement"""
    A = [[BB(a, b, d) for b in basis] for a in basis]
    c = solve(A, [BB(a, w, d) for a in basis])
    for ci, b in zip(c, basis):
        w = add(w, scal(-ci, b))
    return w


count = {}


def ok(name, cond):
    if not cond:
        raise AssertionError(name)
    count[name] = count.get(name, 0) + 1


# (1) Lemma 9.2
for d in (2, 3, 4, 5, 7):
    for _ in range(8 if d < 7 else 3):
        a, b, c, e = (vv([rf() for _ in range(d)]) for _ in range(4))
        tau = BB(a, b, d)
        X, Y = wedge(a, b), wedge(c, e)
        c1, c2 = BB(c, b, d) / tau, BB(c, a, d) / tau
        e1, e2 = BB(e, b, d) / tau, BB(e, a, d) / tau
        cp = add(c, add(scal(-c1, a), scal(-c2, b)))
        ep = add(e, add(scal(-e1, a), scal(-e2, b)))
        ok("c', e' in N", all(BB(u, t, d) == 0 for u in (cp, ep) for t in (a, b)))
        w1 = add(scal(c1, ep), scal(-e1, cp))
        adY = bracket(X, Y, d)
        ad2Y = bracket(X, adY, d)
        ok("(9.3) first", wedge(a, w1) == scal(1 / (2 * tau ** 2), add(ad2Y, scal(tau, adY))))
        rhs = add(add(Y, scal(-1 / tau ** 2, ad2Y)), scal(-(c1 * e2 - c2 * e1), X))
        ok("(9.3) second", wedge(cp, ep) == rhs)
        ww = -BB(w1, w1, d)
        cw = -BB(cp, w1, d)
        rhs = add(scal(cw, wedge(a, w1)), scal(-c1, bracket(wedge(cp, ep), wedge(a, w1), d)))
        ok("(9.4)", scal(ww, wedge(a, cp)) == rhs)
        ok("(9.5)", ww == 2 * c1 * e1 * BB(c, e, d)
           == 2 * BB(c, b, d) * BB(e, b, d) * BB(c, e, d) / tau ** 2 and ww > 0)
        ok("a^c = c2 X + a^c'", wedge(a, c) == add(scal(c2, X), wedge(a, cp)))

# (2) Lemma 9.1(d)
for d, p in ((4, 2), (5, 2), (6, 2), (7, 2), (7, 3)):
    for e in range(0, min(d - p, p + 2) + 1):
        pts = [[rf() for _ in range(d)] for _ in range(p + 2)]
        B = [vv(x) for x in pts]
        E = [perp_part([rf() for _ in range(d + 2)], B, d) for _ in range(e)]
        x = pts[0]
        BE = [wedge(b, ee) for b in B for ee in E]
        BB2 = [wedge(b, bb) for b, bb in combinations(B, 2)]
        P = [perp_part([rf() for _ in range(d + 2)], B, d) for _ in range(d - p)]
        MM = [wedge(u, t) for u, t in combinations(P, 2)]
        ok("9.1(d), a = 0", rank([Lx(x, w, d) for w in BE] + [[Fr(0)] * d]) == e)
        ok("9.1(d), a = 1", rank([Lx(x, w, d) for w in BE + BB2]) == p + e)
        ok("9.1(d), L_x = 0 on the exterior square of the complement",
           all(not any(Lx(x, w, d)) for w in MM))

# (3) d = 3p+2: orthogonal frame t (positive), f_1, ..., f_{d+1} (negative)
for p in (1, 2, 3):
    d = 3 * p + 2
    z = [Fr(0)] * d
    t = z + [Fr(1), Fr(1)]
    f = [[Fr(int(i == j)) for j in range(d)] + [Fr(0), Fr(0)] for i in range(d)] + [z + [Fr(1), Fr(-1)]]
    ok("orthogonal frame", all(BB(u, w, d) == 0 for u, w in combinations([t] + f, 2))
       and BB(t, t, d) > 0 and all(BB(u, u, d) < 0 for u in f))
    F1, F2, F3 = f[:p + 1], f[p + 1:2 * p + 2], f[2 * p + 2:3 * p + 3]
    ok("three blocks of dimension p+1", len(F1) == len(F2) == len(F3) == p + 1 and 3 * p + 3 == d + 1)
    B, B1 = [t] + F1, [t] + F2
    ok("(c) fails for d = 3p+2: two linked spheres and a third space orthogonal to both",
       all(kap(wedge(u, w), wedge(g, h), d) == 0 for u, w in combinations(B, 2) for g, h in combinations(B1, 2))
       and all(BB(u, w, d) == 0 for u in F3 for w in B + B1))
    ok("(a) fails for d = 3p+2 (B = B_1)",
       all(kap(wedge(u, w), wedge(g, h), d) == 0 for u in B for w in F2 for g in B for h in F3))

# (4) similarity
for d in (2, 3, 5):
    for _ in range(5):
        R = abs(rf()) + 1
        x0 = [rf() for _ in range(d)]
        n = d + 2
        # M v(x) = R^{-1} v(Rx+x0): columns from v(x) = (x,|x|^2,1)
        def M(w):
            wp, h, l = w[:d], w[d], w[d + 1]
            y = add(wp, scal(l / R, x0))
            return y + [R * h + 2 * dot(x0, wp) + l * dot(x0, x0) / R, l / R]
        x = [rf() for _ in range(d)]
        s = add(scal(R, x), x0)
        ok("similarity: M v(x) = R^-1 v(sx)", M(vv(x)) == scal(1 / R, vv(s)))
        u, w, g, h = ([rf() for _ in range(n)] for _ in range(4))
        ok("similarity preserves the form", BB(M(u), M(w), d) == BB(u, w, d))
        ok("similarity: L_{sx} Ad(M) = R L_x", Lx(s, wedge(M(u), M(w)), d) == scal(R, Lx(x, wedge(u, w), d)))

for k, v in count.items():
    print(f"{k}: exact in {v} cases")
print("ALL PASSED")
