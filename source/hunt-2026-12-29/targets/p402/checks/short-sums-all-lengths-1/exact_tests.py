"""Exact tests (rational arithmetic) of the identities in Sections 1 and 2 of NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md.

Random "letters" b = (p_b, q_b, lambda_b, O_b) with rational data. No group is needed for these identities.
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(20261231)


def rnd(lo=-9, hi=9, den=7):
    return Fr(random.randint(lo * den, hi * den), den)


def vec(d):
    while True:
        v = [rnd() for _ in range(d)]
        if any(v):
            return v


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def eye(d):
    return [[Fr(int(i == j)) for j in range(d)] for i in range(d)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mv(A, v):
    return [dot(r, v) for r in A]


def tr(A):
    return [list(r) for r in zip(*A)]


def sc(t, A):
    return [[t * x for x in r] for r in A]


def add(A, B):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(A, B)]


def refl(v):
    n = dot(v, v)
    d = len(v)
    return [[Fr(int(i == j)) - 2 * v[i] * v[j] / n for j in range(d)] for i in range(d)]


def orth(d, parity=None):
    k = random.choice([d, d + 1]) if parity is None else (parity + 2 * d if parity % 2 == 0 else parity + 2 * d)
    A = eye(d)
    for _ in range(k):
        A = mm(A, refl(vec(d)))
    return A


def det(A):
    A = [list(r) for r in A]
    n = len(A)
    s = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            A[i], A[p] = A[p], A[i]
            s = -s
        s *= A[i][i]
        for r in range(i + 1, n):
            if A[r][i] != 0:
                f = A[r][i] / A[i][i]
                for c in range(i, n):
                    A[r][c] -= f * A[i][c]
    return s


def rank(rows):
    A = [list(r) for r in rows]
    rk = 0
    for c in range(len(A[0])):
        p = next((r for r in range(rk, len(A)) if A[r][c] != 0), None)
        if p is None:
            continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(rk + 1, len(A)):
            if A[r][c] != 0:
                f = A[r][c] / A[rk][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[rk])]
        rk += 1
        if rk == len(A):
            break
    return rk


class Letter:
    def __init__(self, d):
        self.p, self.q = vec(d), vec(d)
        self.lam = Fr(random.randint(1, 40), 9)
        # orientation preserving <=> det O = -1; for d = 2 this is imposed
        self.O = orth(d, parity=1) if d == 2 else orth(d)

    def act(self, P):  # P = (Z, eta), last coordinate is the height
        u = sub(P[:-1], self.q)
        n = dot(u, u) + P[-1] ** 2
        w = mv(self.O, u)
        return [pi + self.lam * wi / n for pi, wi in zip(self.p, w)] + [self.lam * P[-1] / n]


def K(v):
    n = dot(v, v)
    d = len(v)
    return [[n * int(i == j) - 2 * v[i] * v[j] for j in range(d)] for i in range(d)]


def Zmat(b, y, x, tau):
    u, w = sub(b.p, y), sub(x, b.q)
    nu, nw = dot(u, u), dot(w, w)
    J1, J2 = sc(1 / nu, refl(u)), sc(1 / nw, refl(w))
    return sc(b.lam / tau, mm(mm(J1, b.O), J2)), b.lam / tau / (nu * nw)


def basisM(d, X):
    """coordinates in the space M (orthonormal up to a common factor)"""
    if d == 2:
        assert X[0][1] == X[1][0] and X[0][0] == -X[1][1]
        return [X[0][0], X[0][1]]
    return [e for r in X for e in r]


def Upoly(b, y, x, tau, n, d):
    """the polynomial map U_b^(n) of 2.2, evaluated from its polynomial expression (no division)"""
    u, w = sub(b.p, y), sub(x, b.q)
    m2 = dot(u, u) * dot(w, w)  # = (|p-y||x-q|)^2
    g = b.lam / tau
    A = sc(g, mm(mm(K(u), b.O), K(w)))  # = (|.||.|)^4 Z
    if n == 0:
        return basisM(d, A) + [m2 ** 2]
    A = sc(m2 ** (2 * (n - 1)), A)
    return basisM(d, A) + [g ** (2 * j) * m2 ** (2 * (n - j)) for j in range(1, n + 1)] + [m2 ** (2 * n)]


def gram(rows, d):
    # M is embedded in R^(d*d); for d = 2 the coordinates (x,y) of [[x,y],[y,-x]] have norm^2 2(x^2+y^2): harmless
    return det([[dot(u, v) for v in rows] for u in rows])


out = []


def report(s):
    print(s)
    out.append(s)


tau = Fr(1, 3)
for d in (2, 3, 4):
    ok = True
    for _ in range(60):
        a = Letter(d)
        P = vec(d) + [Fr(random.randint(0, 30), 7)]
        Q = vec(d) + [Fr(random.randint(0, 30), 7)]
        q0, p0 = a.q + [Fr(0)], a.p + [Fr(0)]
        if P == q0 or Q == q0 or P == Q:
            continue
        aP, aQ = a.act(P), a.act(Q)
        n1, n2 = dot(sub(P, q0), sub(P, q0)), dot(sub(Q, q0), sub(Q, q0))
        ok &= dot(sub(aP, p0), sub(aP, p0)) == a.lam ** 2 / n1
        ok &= dot(sub(aP, aQ), sub(aP, aQ)) == a.lam ** 2 * dot(sub(P, Q), sub(P, Q)) / (n1 * n2)
        ok &= aP[-1] == a.lam * P[-1] / n1
    report(f"(1.1), d={d}: three formulas for points of H^(d+1) and R^d: {ok}")

for d in (2, 3, 4):
    ok = ok2 = ok3 = True
    for _ in range(40):
        b, a = Letter(d), Letter(d)
        y, x = vec(d), vec(d)
        if y == b.p or x == b.q:
            continue
        Z, z = Zmat(b, y, x, tau)
        ok &= mm(tr(Z), Z) == sc(z * z, eye(d))
        if d == 2:
            ok2 &= det(b.O) == -1 and Z[0][1] == Z[1][0] and Z[0][0] + Z[1][1] == 0
            X = mm(a.O, Z)
            ok2 &= X[0][0] == X[1][1] and X[0][1] == -X[1][0] and det(X) > 0
        for n in range(0, 4):
            u, w = sub(b.p, y), sub(x, b.q)
            m2 = dot(u, u) * dot(w, w)
            l = 4 if n == 0 else 4 * n
            v = basisM(d, Z) + [z ** (2 * j) for j in range(1, n + 1)] + [Fr(1)]
            ok3 &= Upoly(b, y, x, tau, n, d) == [m2 ** (l // 2) * t for t in v]
    report(f"2.1, d={d}: Z^T Z = zeta^2 I: {ok}" + (f";  Z in M and O_a Z in E_0 (d=2): {ok2}" if d == 2 else "")
           + f";  U^(n) is the stated polynomial map, n=0..3: {ok3}")

for d in (2, 3):
    ok = okall = okproj = True
    D = 2 if d == 2 else d * d
    for _ in range(12):
        b = Letter(d)
        for n in range(1, 4):
            g = b.lam / tau
            en = [Fr(0)] * (D + n - 1) + [g ** (2 * n)] + [Fr(0)]
            ok &= Upoly(b, b.p, b.q, tau, n, d) == en
            okall &= Upoly(b, b.p, vec(d), tau, n, d) == en and Upoly(b, vec(d), b.q, tau, n, d) == en
    for n in range(1, 4):
        for m in range(1, min(D + n, 6) + 1):
            bs = [Letter(d) for _ in range(m)]
            b = Letter(d)
            for (y, x) in ((b.p, b.q), (b.p, vec(d))):
                U = [Upoly(c, y, x, tau, n, d) for c in bs]
                e = [Fr(0)] * (D + n - 1) + [Fr(1)] + [Fr(0)]
                V = [Upoly(c, y, x, tau, n - 1, d) for c in bs]
                Pi2 = Fr(1)
                for c in bs:
                    u, w = sub(c.p, y), sub(x, c.q)
                    if n >= 2:
                        Pi2 *= (dot(u, u) * dot(w, w)) ** 4  # (|.||.|)^4 squared
                okproj &= gram(U + [e], d) == Pi2 * gram(V, d)
    report(f"(2.2), d={d}: at (p_b,q_b): {ok};  also at (p_b,x) and (y,q_b) for arbitrary x,y: {okall};  "
           f"|Omega^(n)^e_n| = |Pi Omega^(n-1)|: {okproj}")

for d, Js, reps in ((2, (0, 1, 2, 3, 4, 5), 30), (3, (0, 1, 2, 3), 8), (4, (1, 2), 2)):
    D = 2 if d == 2 else d * d
    for J in Js:
        full = 0
        for _ in range(reps):
            y, x = vec(d), vec(d)
            rows = []
            for _ in range(D + J + 1):
                b = Letter(d)
                Z, z = Zmat(b, y, x, tau)
                rows.append(basisM(d, Z) + [z ** (2 * j) for j in range(1, J + 1)] + [Fr(1)])
            full += det(rows) != 0
        report(f"rank of (Z, zeta^2,...,zeta^(2J), 1) for {D + J + 1} random letters, d={d}, J={J}: full in {full} of {reps}")

# orientation: for d = 2 and mixed orientations the matrices Z leave the plane M
b = Letter(2)
b.O = mm(b.O, refl(vec(2)))
Z, z = Zmat(b, vec(2), vec(2), tau)
report(f"d=2, an orientation reversing letter: Z in M? {Z[0][1] == Z[1][0] and Z[0][0] == -Z[1][1]} (expected False)")

# det_E on E_0 + R^J
ok = True
for _ in range(20):
    x, y = rnd(), rnd()
    ok &= det([[x, -y], [y, x]]) == x * x + y * y
    A = [[rnd() for _ in range(3)] for _ in range(3)]
    L = [[Fr(0)] * 9 for _ in range(9)]
    for i, j in itertools.product(range(3), repeat=2):
        for k in range(3):  # (A E_ij)_{kj} = A_{ki}
            L[3 * k + j][3 * i + j] = A[k][i]
    ok &= det(L) == det(A) ** 3
report(f"det_E: |a_0|^2 = det a_0 for d=2, (det a_0)^3 for d=3: {ok}")


# polarisation of det, the alternating sum, and the chain with the test matrix I
def polar(Ys):
    d = len(Ys)
    s = Fr(0)
    for S in itertools.product((0, 1), repeat=d):
        A = sc(Fr(0), eye(len(Ys[0])))
        for e, Y in zip(S, Ys):
            if e:
                A = add(A, Y)
        s += (-1) ** (d - sum(S)) * det(A)
    return s


ok = okI = okch = True
for d in (2, 3):
    for _ in range(25):
        def el():
            if d == 2:
                x, y = rnd(), rnd()
                return [[x, -y], [y, x]]
            return [[rnd() for _ in range(3)] for _ in range(3)]
        X = el()
        Z0, Z1 = [el() for _ in range(d)], [el() for _ in range(d)]
        s = Fr(0)
        for S in itertools.product((0, 1), repeat=d):
            A = X
            for i, e in enumerate(S):
                A = add(A, Z1[i] if e else Z0[i])
            s += (-1) ** (d - sum(S)) * det(A)
        Y = [add(Z1[i], sc(Fr(-1), Z0[i])) for i in range(d)]
        ok &= s == polar(Y)
        okI &= polar([eye(d)] * d) == (2 if d == 2 else 6)
        # L_i(I) = D0(Y_1..Y_(i-1),I,...,I) and L_i(Y_i) = D0(Y_1..Y_i,I,...,I), L_i linear: additivity test
        for i in range(d):
            A, B = el(), el()
            rest = [eye(d)] * (d - i - 1)
            okch &= polar(Y[:i] + [add(A, B)] + rest) == polar(Y[:i] + [A] + rest) + polar(Y[:i] + [B] + rest)
report(f"alternating sum of det(X+...) = D0(Y_1..Y_d), independent of X: {ok};  D0(I,..,I) = d!: {okI};  linear in each slot: {okch}")

# |f u^T| restricted to E_0, d = 2
ok = True
for _ in range(20):
    f, u = vec(2), vec(2)
    a = f[0] * u[0] + f[1] * u[1]
    b_ = f[1] * u[0] - f[0] * u[1]
    ok &= (a * a + b_ * b_) / 2 == dot(f, f) * dot(u, u) / 2
report(f"d=2: squared HS norm of the projection of f u^T to E_0 = |f|^2|u|^2/2: {ok}")

open("exact_tests.txt", "w").write("\n".join(out) + "\n")
