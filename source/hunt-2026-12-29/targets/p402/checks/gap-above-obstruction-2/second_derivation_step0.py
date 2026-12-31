"""Step 0 of the second derivation of Proposition 4.3 (report AUDIT-GAP-ABOVE-OBSTRUCTION-2.md).

(E) exact rational arithmetic: for h(x) = p + lam*O*J(x-q) the linear map
        H w = lam^{-1} B(w,v(q)) v(p) + D_p O(w' - w_{d+2} q) + lam w_{d+2} o ,   w = (w', w_{d+1}, w_{d+2}),
    satisfies H v(x) = |h'(x)|^{-1} v(h(x)), preserves B, and the inverse is the same formula
    with p <-> q, O -> O^T.
(N) mpmath: for g = h h'^{-1} the eigenvalue z of modulus > 1 satisfies
        |z/Lam0 - 1| <= C r^s th^{-6},  Lam0 = |q-q'|^2 |p-p'|^2/(lam lam'),
        |P - p_h| , |Q - p_h'| <= C r^s th^{-6};
    printed: the largest constants C that occur (they must stay bounded when r^s -> 0).
Written by an AI agent. Numerical evidence is not proof; (E) is exact.
"""
import random
from fractions import Fraction as F
from mpmath import mp, mpf, matrix, eig, sqrt, qr, norm

random.seed(20261231)


# ---------- exact part ----------
def rat(n=9):
    return F(random.randint(-n, n), random.randint(1, n))


def mat_inv(A):
    n = len(A)
    M = [list(A[i]) + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        x = M[c][c]
        M[c] = [t / x for t in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [row[n:] for row in M]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def cayley(d):
    S = [[F(0)] * d for _ in range(d)]
    for i in range(d):
        for j in range(i):
            S[i][j] = rat(4)
            S[j][i] = -S[i][j]
    I = [[F(int(i == j)) for j in range(d)] for i in range(d)]
    A = [[I[i][j] - S[i][j] for j in range(d)] for i in range(d)]
    B = [[I[i][j] + S[i][j] for j in range(d)] for i in range(d)]
    O = mul(A, mat_inv(B))
    if random.random() < .5:                      # orientation reversing maps are allowed
        O[0] = [-t for t in O[0]]
    return O


def vv(x):
    return list(x) + [sum(t * t for t in x), F(1)]


def BB(a, b, d):
    return a[d] * b[d + 1] + a[d + 1] * b[d] - 2 * sum(a[i] * b[i] for i in range(d))


def lift(w, p, q, lam, O, d):
    y = [w[i] - w[d + 1] * q[i] for i in range(d)]
    k = [sum(O[i][j] * y[j] for j in range(d)) for i in range(d)]
    Dpk = k + [2 * sum(p[i] * k[i] for i in range(d)), F(0)]
    s = BB(w, vv(q), d) / lam
    vp = vv(p)
    out = [s * vp[i] + Dpk[i] for i in range(d + 2)]
    out[d] += lam * w[d + 1]
    return out


def exact(d):
    p, q, x = ([rat() for _ in range(d)] for _ in range(3))
    if x == q:
        return True
    lam = F(random.randint(1, 9), random.randint(10, 99))
    O = cayley(d)
    OT = [list(r) for r in zip(*O)]
    n2 = sum((x[i] - q[i]) ** 2 for i in range(d))
    z = [(x[i] - q[i]) / n2 for i in range(d)]
    hx = [p[i] + lam * sum(O[i][j] * z[j] for j in range(d)) for i in range(d)]
    left = lift(vv(x), p, q, lam, O, d)
    right = [n2 / lam * t for t in vv(hx)]
    w1, w2 = [rat() for _ in range(d + 2)], [rat() for _ in range(d + 2)]
    h1, h2 = lift(w1, p, q, lam, O, d), lift(w2, p, q, lam, O, d)
    inv = lift(h1, q, p, lam, OT, d)
    return left == right and BB(h1, h2, d) == BB(w1, w2, d) and inv == w1


# ---------- numerical part ----------
mp.dps = 80


def num_vec(d, R=0.6):
    return [mpf(random.uniform(-R, R)) for _ in range(d)]


def orth(d):
    A = matrix(d, d)
    for i in range(d):
        for j in range(d):
            A[i, j] = mpf(random.gauss(0, 1))
    Qm, _ = qr(A)
    return Qm


def vm(x):
    return list(x) + [sum(t * t for t in x), mpf(1)]


def lift_matrix(p, q, lam, O, d):
    H = matrix(d + 2, d + 2)
    vp, vq = vm(p), vm(q)
    for c in range(d + 2):
        w = [mpf(0)] * (d + 2)
        w[c] = mpf(1)
        y = [w[i] - w[d + 1] * q[i] for i in range(d)]
        k = [sum(O[i, j] * y[j] for j in range(d)) for i in range(d)]
        b = w[d] * vq[d + 1] + w[d + 1] * vq[d] - 2 * sum(w[i] * vq[i] for i in range(d))
        for i in range(d + 2):
            H[i, c] = b / lam * vp[i]
        for i in range(d):
            H[i, c] += k[i]
        H[d, c] += 2 * sum(p[i] * k[i] for i in range(d)) + lam * w[d + 1]
    return H


def dist(a, b):
    return sqrt(sum((s - t) ** 2 for s, t in zip(a, b)))


def fixed(G, d):
    """attracting fixed point and top eigenvalue by power iteration"""
    x = matrix([mpf(random.gauss(0, 1)) for _ in range(d + 2)])
    z = None
    for _ in range(60):
        y = G * x
        z = norm(y) / norm(x)
        x = y / norm(y)
    P = [x[i] / x[d + 1] for i in range(d)]
    y = G * x
    z = y[d + 1] / x[d + 1]
    return P, z


def numeric(d, rs, th):
    while True:
        p, p2, q, q2 = num_vec(d), None, num_vec(d), None
        u = num_vec(d)
        nu = dist(u, [0] * d)
        p2 = [p[i] + th * u[i] / nu for i in range(d)]
        u = num_vec(d)
        nu = dist(u, [0] * d)
        q2 = [q[i] + th * u[i] / nu for i in range(d)]
        break
    lam, lam2 = rs * mpf(random.uniform(.5, 2)), rs * mpf(random.uniform(.5, 2))
    O, O2 = orth(d), orth(d)
    H, H2i = lift_matrix(p, q, lam, O, d), lift_matrix(q2, p2, lam2, O2.T, d)
    H2, Hi = lift_matrix(p2, q2, lam2, O2, d), lift_matrix(q, p, lam, O.T, d)
    G, Gi = H * H2i, H2 * Hi
    P, z = fixed(G, d)
    Qp, zi = fixed(Gi, d)
    Lam0 = dist(q, q2) ** 2 * dist(p, p2) ** 2 / (lam * lam2)
    scale = rs * th ** (-6)
    return abs(z / Lam0 - 1) / scale, dist(P, p) / scale, dist(Qp, p2) / scale, abs(z / zi - 1)


if __name__ == "__main__":
    n = 0
    for d in (2, 3, 5, 7, 8, 10):
        for _ in range(12):
            assert exact(d)
            n += 1
    print(f"(E) exact: formula for the lift, invariance of B, inverse: {n} cases correct")
    for th in (mpf('0.5'), mpf('0.1'), mpf('0.02')):
        for rs in (mpf('1e-14'), mpf('1e-20'), mpf('1e-30')):
            worst = [mpf(0)] * 4
            for d in (5, 7, 8):
                for _ in range(6):
                    res = numeric(d, rs, th)
                    worst = [max(a, b) for a, b in zip(worst, res)]
            print(f"(N) theta={mp.nstr(th,3)}, r^s={mp.nstr(rs,3)}: C(eigenvalue)={mp.nstr(worst[0],4)}, "
                  f"C(P)={mp.nstr(worst[1],4)}, C(Q)={mp.nstr(worst[2],4)}, |z(g)/z(g^-1)-1|={mp.nstr(worst[3],3)}")
