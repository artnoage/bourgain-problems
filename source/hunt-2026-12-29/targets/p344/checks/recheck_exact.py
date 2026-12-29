"""Exact tests for the paper p344-lossless-subcritical-decoupling-paraboloid.tex (own code, equation numbers of the PDF).

Only integers, fractions.Fraction and sympy are used. A failed assertion stops the script. These are tests of identities,
exponents and finite combinatorial statements. They do not replace the proofs.

E1  (3.3), (3.4)                                  E8  (9.2)-(9.5), linear algebra of 9.4, new system, 9.5
E2  Lemma 7: conditions and mass coefficients     E9  exponents of (7.6), 8, 9.3; implications (8.1)
E3  Corollary C: centres, partition, affine map   E10 (10.7), change of variables x = N^T y
E4  exponents of the interpolation in Prop. 1     E11 Section 10: exponents, constants alpha_*, Z, mu_0
E5  (4.10): Hessian of the corrected product      E12 proof of Theorem B: gap conditions on I
E6  Lemma 8: Hessian of F; Lemma 13: splitting    E13 Lemma 11 on random and adversarial trees; five grids
E7  (7.2), (7.1), strip condition before (7.4)    E14 (5.13): formula for |exp(b+ix)-1|^2; Gaussian factors in 5.3, 5.4
"""
import random
from fractions import Fraction as F
import sympy as sp

random.seed(344)


def rq(a=3, den=13):
    return F(random.randint(-a * den, a * den), den)


def vec(n, sc=F(1)):
    return [sc * rq() for _ in range(n)]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def lin(a, x, b, y):
    return [a * u + b * v for u, v in zip(x, y)]


def mv(M, x):
    return [dot(row, x) for row in M]


def tr(M):
    return [list(c) for c in zip(*M)]


def mm(A, B):
    return [[dot(r, c) for c in tr(B)] for r in A]


def e(n, i):
    return [F(int(j == i)) for j in range(n)]


def eye(n):
    return [e(n, i) for i in range(n)]


def inverse(M):
    n = len(M)
    A = [list(r) + e(n, i) for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                A[r] = lin(F(1), A[r], -A[r][c], A[c])
    return [r[n:] for r in A]


def randB(n, r):
    B = [[F(0)] * n for _ in range(n)]
    for a in range(n):
        for b in range(a, n):
            if (a < r) == (b < r):
                small = rq() / 60
                B[a][b] = B[b][a] = small + (1 if a == b and a >= r else 0)
    return B


class Wave:
    """labels g(z) = Bz+g0 and numbers w(z) = z_i/beta + 2 g0.z + z^T B z + w0 of (3.2)"""

    def __init__(self, B, i, beta, g0, w0):
        self.B, self.i, self.beta, self.g0, self.w0 = B, i, beta, g0, w0

    def g(self, z):
        return lin(F(1), mv(self.B, z), F(1), self.g0)

    def w(self, z):
        return z[self.i] / self.beta + 2 * dot(self.g0, z) + dot(z, mv(self.B, z)) + self.w0


def e1():
    cnt = 0
    for n in range(2, 7):
        for r in range(1, n + 1):
            for i in range(r):
                W = Wave(randB(n, r), i, F(random.randint(1, 12), 12), vec(n), rq())
                z, z1 = vec(n), vec(n)
                dz, dg, dw = lin(1, z1, -1, z), lin(1, W.g(z1), -1, W.g(z)), W.w(z1) - W.w(z)
                assert dg == mv(W.B, dz)
                assert dot(lin(F(1), e(n, i), 2 * W.beta, W.g(z)), dz) + W.beta * dot(dz, mv(W.B, dz)) == W.beta * dw
                assert dz[i] == -W.beta * dot(lin(1, W.g(z), 1, W.g(z1)), dz) + W.beta * dw
                cnt += 1
    print("E1 ok: (3.3), (3.4) for", cnt, "waves")


def e2():
    cnt = 0
    for _ in range(3000):
        n = random.randint(2, 6)
        d = n - 1
        L, A0 = F(random.randint(4, 20), 4), F(random.randint(1, 40), 8)
        eps, lam = F(1, random.randint(1, 40)), F(1, random.randint(1, 40))
        need = max(4 * (L * L + A0) / eps, (4 * L) ** 2, (2 * L / lam) ** 2)
        Lam = F(int(sp.integer_nthroot(int(need) + 1, 2)[0]) + 1)
        assert Lam >= 4 * L and Lam >= 2 * L / lam and Lam ** 2 >= 4 * (L * L + A0) / eps
        rho = 1 / Lam / random.randint(1, 50)
        A1 = F(random.randint(1, 30))
        s = Lam * rho / (2 * A1)
        assert L * rho <= F(1, 4) and A0 * rho ** 2 <= eps * Lam ** 2 * rho ** 2 / 4 <= F(1, 4)
        assert A0 * rho ** 2 / A1 ** 2 <= eps * s ** 2                                    # (W1)
        assert L * rho / A1 <= lam * s                                                    # (W2)
        dist = Lam * rho * F(random.randint(10, 60), 10)
        assert (dist - 2 * L * rho) / A1 >= dist / (2 * A1) == s * dist / (Lam * rho)     # (W3)
        th, x1, e1_ = [F(random.randint(0, 9), 9) for _ in range(d)], vec(d), rq()
        xi = lin(F(1), th, L * rho, x1)
        eta = dot(th, th) + 2 * dot(th, lin(1, xi, -1, th)) + (L * L + A0) * rho ** 2 * e1_
        z = [-eta / A1 ** 2] + [x / A1 for x in xi]
        B = [[F(int(a == b and a > 0)) for b in range(n)] for a in range(n)]
        W = Wave(B, 0, F(1), [F(0)] * n, F(0))
        assert W.g(z) == [F(0)] + [x / A1 for x in xi] and W.w(z) == (dot(xi, xi) - eta) / A1 ** 2
        c1, c2 = 4 * L * L / (eps * Lam ** 2), 4 * (L * L + A0) / (eps * Lam ** 2)
        assert W.w(z) / (eps * s ** 2) == c1 * dot(x1, x1) - c2 * e1_ and c1 <= 1 and c2 <= 1
        cnt += 1
    print("E2 ok: Lemma 7, conditions and coefficients,", cnt, "choices")


def e3():
    cnt = 0
    for _ in range(4000):
        den = random.randint(1, 400)
        rho = F(random.randint(1, den), den)
        js = (1 / rho).__floor__()
        assert js >= 1 and js * rho / 2 <= F(1, 2) < (js + 1) * rho / 2                   # all centres, and only these
        top = (js + 1) * rho / 2                                                          # end of the union of the intervals
        for _ in range(20):
            x = top * F(random.randint(-500, 500), 500)
            act = [j for j in range(-js - 3, js + 4) if abs(x / rho - F(j, 2)) < F(1, 2)]
            assert all(abs(j) <= js + 1 for j in act)                                     # the omitted terms vanish on the union
            for j in act:                                                                 # psi_j lives in its own interval there
                own = max(-js, min(js, j))
                assert abs(x - own * rho / 2) <= rho / 2
        cnt += 1
    for n in range(2, 7):
        d = n - 1
        for _ in range(50):
            xi, eta, b = vec(d), rq(), [F(1)] * d
            xi2 = lin(F(1), xi, F(1, 2), b)
            assert (eta + dot(b, xi) + dot(b, b) / 4) - dot(xi2, xi2) == eta - dot(xi, xi)
        # spectrum of phi(eps x) g: |xi-theta| <= sqrt(d) rho/2 + eps, and 4 d <= ... : sqrt(d)/2 < sqrt(n)
        assert F(d, 4) < n
    print("E3 ok: Corollary C, centres and partition for", cnt, "values of rho; affine map")


def e4():
    p, p0, al, v = sp.symbols("p p0 alpha varsigma", positive=True)
    # |{|Tu|>2s}| <= s^-2 ... + s^-p0 ||.||^p0, with ||T u_s||^p0 <= C s^(alpha p0) sum 2^{k(1-alpha)p0} N_k
    assert sp.simplify((p - 1 - p0 + al * p0) - (p - 1 - (1 - al) * p0)) == 0
    k = sp.symbols("k", real=True)
    expo = k * (1 - al) * p0 + k * (p - (1 - al) * p0)
    assert sp.simplify(expo - k * p) == 0
    # log factor of the interpolation between p=2 (constant 1) and p=4 (log^{1/4}) in Section 1.3
    th = sp.solve(sp.Eq(1 / p, (1 - v) / 2 + v / 4), v)[0]
    assert sp.simplify(th / 4 - (p - 2) / (2 * p)) == 0
    print("E4 ok: exponents in the proof of Proposition 1; (p-2)/(2p) in Section 1.3")


def e5():
    a, eta, t = sp.symbols("a eta tau")
    for r, m in ((1, 1), (2, 1), (2, 2), (3, 1)):
        X, U = sp.symbols("X0:%d" % r), sp.symbols("u0:%d" % r, positive=True)
        H = sp.Matrix(r, m, lambda i, l: sp.Symbol("h%d_%d" % (i, l)))        # h = H/u at the point
        Y = sp.Matrix(r, m, lambda i, l: sp.Symbol("Y%d_%d" % (i, l)))        # Y = (d_j H)/u
        u = [U[i] * (1 + t * X[i]) for i in range(r)]
        Phi = sp.prod([w ** a for w in u])
        cor = sum(((H[i, l] + t * Y[i, l]) / (1 + t * X[i])) ** 2 for i in range(r) for l in range(m))
        P0 = sp.prod([w ** a for w in U])
        second = sp.simplify((sp.diff(Phi * (1 - eta * cor), t, 2).subs(t, 0)) / P0)
        sX, sX2 = sum(X), sum(x ** 2 for x in X)
        main = a ** 2 * sX ** 2 - a * sX2
        psi = sum(H[i, l] ** 2 for i in range(r) for l in range(m))
        dpsi = sum(2 * H[i, l] * (Y[i, l] - H[i, l] * X[i]) for i in range(r) for l in range(m))
        ddpsi = sum(2 * Y[i, l] ** 2 - 8 * H[i, l] * X[i] * Y[i, l] + 6 * H[i, l] ** 2 * X[i] ** 2 for i in range(r) for l in range(m))
        assert sp.expand(second - (main - eta * (main * psi + 2 * a * sX * dpsi + ddpsi))) == 0
    print("E5 ok: second derivative behind (4.10): -2 eta Y^2 plus terms C eta |X|(|X|+|Y|)")


def e6():
    X, Y, C, g, q, S = sp.symbols("X Y C gamma q S", positive=True)
    G = C * Y ** q - X ** g * Y ** (q - g)
    assert sp.simplify(sp.diff(G, X, 2) - g * (1 - g) * X ** (g - 2) * Y ** (q - g)) == 0
    assert sp.simplify(sp.diff(G, Y, 2) - (C * q * (q - 1) * Y ** (q - 2) - (q - g) * (q - g - 1) * X ** g * Y ** (q - g - 2))) == 0
    ratio = sp.simplify(sp.diff(G, X, Y) ** 2 / sp.diff(G, X, 2) / (X ** g * Y ** (q - g - 2)))
    assert sp.simplify(ratio - g * (q - g) ** 2 / (1 - g)) == 0
    s, w, u, d = sp.symbols("varsigma w u d", positive=True)
    d1, d2 = s * w / (s * w + u) * d, u / (s * w + u) * d
    assert sp.simplify(d1 + d2 - d) == 0
    assert sp.simplify(d1 ** 2 / (s * w) + d2 ** 2 / u - d ** 2 / (s * w + u)) == 0
    print("E6 ok: Hessian in Lemma 8; the splitting d' + d'' in Lemma 13")


def e7():
    cnt = 0
    for n in range(2, 7):
        for r in range(1, n):
            for i in range(r):
                for _ in range(5):
                    be, R = F(random.randint(1, 60), 60), F(1, random.randint(3, 80))
                    W = Wave(randB(n, r), i, be, vec(n), rq())
                    z0, zeta, gA = vec(n), vec(n), vec(n)
                    z = lin(F(1), z0, R, zeta)
                    nA = lin(F(1), e(n, i), 2 * be, gA)
                    lhs = dot(nA, lin(1, z, -1, z0)) / (be * R ** 2)
                    dgR = [(x - y) / R for x, y in zip(W.g(z0), gA)]
                    assert lhs == -2 * dot(dgR, zeta) - dot(zeta, mv(W.B, zeta)) + (W.w(z) - W.w(z0)) / R ** 2      # (7.2)
                    assert dot(nA, [R * x for x in zeta]) == 2 * be * R * (dot(zeta, gA) + zeta[i] / (2 * be))      # strip in the label space
                    cnt += 1
    print("E7 ok: (7.2) and the strip condition before (7.4),", cnt, "cases")


def e8():
    cnt = 0
    for n in range(2, 7):
        for r in range(1, n):
            for i in range(r):
                for _ in range(3):
                    B = randB(n, r)
                    be = [F(random.randint(1, 40), 40) for _ in range(r)]
                    R = F(1, random.randint(4, 60))
                    gref = [vec(n, F(1, 90)) for _ in range(r)]
                    d0 = vec(n)
                    for a in range(r, n):
                        d0[a] += 5
                    gl = lin(F(1), gref[i], R, mv(B, d0))                                              # (9.2)
                    N = [lin(F(1), e(n, k), 2 * be[k], gref[k]) if k < r else e(n, k) for k in range(n)]
                    D = eye(n)
                    D[i][i] = be[i] * R
                    U = mm(inverse(N), D)
                    Ui = inverse(U)
                    B0 = mm(mm(tr(U), B), U)
                    m = [e(n, k) for k in range(r)] + [lin(F(1), e(n, i), F(2), mv(tr(U), mv(B, d0)))]
                    # linear algebra of 9.4
                    x0 = [F(0)] * r + d0[r:]
                    Ux = mv(U, x0)
                    assert Ux[r:] == x0[r:]
                    BWd = [dot(B[a][:r], d0[:r]) for a in range(r)]
                    assert dot(m[r], x0) == 2 * dot(x0, mv(B, x0)) + 2 * dot(BWd, Ux[:r])
                    assert all(dot(m[k], x0) == 0 for k in range(r)) and dot(m[r], x0) > 0
                    P = tr([e(n, k) for k in range(r)] + [x0])                                         # columns e_1..e_r, x_0
                    J0 = mm(P, inverse(mm(m, P)))
                    assert mm(m, J0) == eye(r + 1)
                    v = m[r][r:]
                    piv = next(a for a in range(n - r) if v[a] != 0)
                    ker = []
                    for a in range(n - r):
                        if a != piv:
                            x = [F(0)] * n
                            x[r + a], x[r + piv] = F(1), -v[a] / v[piv]
                            ker.append(x)
                    if ker:                                                                            # E not normalised: Gram matrix Gr
                        E = tr(ker)
                        Gr = mm(mm(ker, B0), E)
                        J = [lin(F(1), a, F(-1), b) for a, b in zip(J0, mm(E, mm(inverse(Gr), mm(mm(ker, B0), J0))))]
                        assert all(y == 0 for row in mm(mm(ker, B0), J) for y in row)
                    else:
                        E, Gr, J = [[] for _ in range(n)], [], J0
                    assert mm(m, J) == eye(r + 1)
                    al, a1 = F(1, random.randint(3, 15)), F(1, random.randint(3, 15))
                    Ga = [[al * x for x in J[a]] + E[a] for a in range(n)]
                    assert mm(m, Ga) == [[al * F(int(k == c)) for c in range(n)] for k in range(r + 1)]
                    Bn = mm(mm(tr(Ga), B0), Ga)
                    JBJ = mm(mm(tr(J), B0), J)
                    for a in range(n):
                        for b in range(n):
                            want = al ** 2 * JBJ[a][b] if a <= r and b <= r else (F(0) if (a <= r) != (b <= r) else Gr[a - r - 1][b - r - 1])
                            assert Bn[a][b] == want
                    Gi = inverse(Ga)
                    for k in range(r + 1):
                        fam = i if k == r else k
                        base = gl if k == r else gref[k]
                        z, zbar = vec(n), vec(n)                                                       # z' = z + R*zbar
                        gb = vec(n, F(1, 7))                                                           # gbar at z
                        W = Wave(B, fam, be[fam], lin(F(1), lin(F(1), base, R, gb), F(-1), mv(B, z)), rq())
                        assert W.g(z) == lin(F(1), base, R, gb)
                        z1 = lin(F(1), z, R, zbar)
                        dw = W.w(z1) - W.w(z)
                        dy = mv(Ui, zbar)
                        for c in range(n):                                                             # the coordinates y of 9.1
                            assert dy[c] == (dot(N[c], zbar) / (be[i] * R) if c == i else dot(N[c], zbar) if c < r else zbar[c])
                        if fam == i:                                                                   # (9.3)
                            extra = 2 * dot(mv(B, d0), zbar) if k == r else F(0)
                            assert dy[i] == -2 * dot(gb, zbar) - dot(zbar, mv(B, zbar)) - extra + dw / R ** 2
                        bp = F(1) if fam == i else be[fam] * R
                        Ug = mv(tr(U), gb)
                        assert dot(lin(F(1), m[k], 2 * bp, Ug), dy) + bp * dot(dy, mv(B0, dy)) == bp * dw / R ** 2     # (9.5)
                        dUg = mv(tr(U), mv(B, zbar))
                        assert dUg == mv(B0, dy)
                        dzz = [x / al for x in mv(Gi, dy)]                                             # y = alpha Gamma z
                        gn, dgn = [x / al for x in mv(tr(Ga), Ug)], [x / al for x in mv(tr(Ga), dUg)]
                        dwn = dw / (al * R) ** 2
                        assert dgn == mv(Bn, dzz)
                        assert dot(lin(F(1), e(n, k), 2 * bp, gn), dzz) + bp * dot(dzz, mv(Bn, dzz)) == bp * dwn       # new identity (3.3)
                        assert mv(U, [al * x for x in mv(Ga, dzz)]) == zbar                            # dz = alpha R U Gamma dz_new, (W3), (W4)
                        # form (3.2): polynomial in the new variable with g0 = g_new at 0 and w0 = w_new at 0
                        assert dwn == dzz[k] / bp + 2 * dot(gn, dzz) + dot(dzz, mv(Bn, dzz))
                        s, er, er1 = R * F(random.randint(1, 9), 10), F(1, random.randint(50, 5000)), F(1, random.randint(1, 20))
                        s1 = a1 * s / R
                        assert er * s ** 2 / (al * R) ** 2 == er * s1 ** 2 / (al * a1) ** 2            # (W1)
                        assert dwn / (er1 * s1 ** 2) == er / (er1 * (al * a1) ** 2) * dw / (er * s ** 2)   # kappa'
                        cnt += 1
    print("E8 ok: Section 9 for", cnt, "waves (2<=n<=6, all r<n, all i, all families, both principal windows)")


def e9():
    for n in range(2, 40):
        ps = F(2 * n, n - 1)
        tops = [ps - F(k, 50 * n) for k in range(1, 40)] + ([ps, ps + F(1, 4 * n * n)] if n >= 3 else [])
        for p in tops:
            if not 2 < p < 4:
                continue
            q = p / 2
            qq = q / (q - 1)
            assert (p - 2) * qq == p and 2 * q == p                                       # Hoelder in (7.6)
            assert (1 - q) + (q - 1) / qq + (q - 1) / q == 0                               # powers of m(A)
            assert (q - 1) / q == 1 / qq                                                   # m_l E_h with the same power 1/q'
            assert -(q - 1) + (q - 1) / qq == -(q - 1) / q                                 # (8.4), power of m_h
            for r in range(1, n):
                b = p / (r + 1)
                assert (r - 1) * p < 2 * r and b < 2 and (r - 1) * b <= 2                  # 8.2, 9.3
                assert q - 2 + 2 - b - (r - 1) * b / 2 == 0                                # total power of S
    for _ in range(20000):                                                                 # retained pairs imply (8.1)
        Y0, a0 = F(random.randint(11, 90), 10), F(random.randint(1, 99), 100)
        mA = F(random.randint(1, 99))
        mh = mA * (a0 + (1 - a0) * F(random.randint(1, 99), 100))
        ml = (mA - mh) * F(random.randint(1, 100), 100) if mA > mh else F(0)
        Eh = F(random.randint(1, 99))
        if ml == 0:
            continue
        ph = ml / mA * Eh
        El = ph * (1 / Y0 + (Y0 - 1 / Y0) * F(random.randint(1, 99), 100))
        assert ph / Y0 < El < Y0 * ph and mh > a0 * mA
        assert El / ml <= Y0 * Eh / mh and Eh / mh <= Y0 / a0 * El / ml and ml / mh * Eh <= Y0 / a0 * El and ml <= mh / a0
        assert ml / mh * Eh ** 2 <= Y0 / a0 * Eh * El and mh / ml * El ** 2 <= Y0 * Eh * El           # c_hl (E/m) <= C sqrt(E_h E_l), squared
    print("E9 ok: exponents of (7.6), (8.4), 8.2, 9.3; (8.1) and the bound for c_hl(E_h/m_h+E_l/m_l)")


def e10():
    cnt = 0
    for n in range(3, 8):
        for _ in range(12):
            B = randB(n, n)
            be = [F(random.randint(1, 20), 20) for _ in range(n)]
            g0 = [vec(n, F(1, 80)) for _ in range(n)]
            N = [lin(F(1), e(n, k), 2 * be[k], g0[k]) for k in range(n)]
            NiT = tr(inverse(N))
            y = vec(n)
            x = mv(tr(N), y)
            for i in range(n):
                W = Wave(B, i, be[i], vec(n), rq())
                z, z1 = vec(n), vec(n)
                assert dot(z, x) == dot(mv(N, z), y)
                c, c1 = mv(NiT, lin(1, W.g(z), -1, g0[i])), mv(NiT, lin(1, W.g(z1), -1, g0[i]))
                dzt, dz = mv(N, lin(1, z, -1, z1)), lin(1, z, -1, z1)
                assert dzt[i] == dot(N[i], dz) and dot(c, dzt) == dot(lin(1, W.g(z), -1, g0[i]), dz)
                assert dzt[i] == -be[i] * dot(lin(1, c, 1, c1), dzt) + be[i] * (W.w(z) - W.w(z1))               # (10.7)
                cnt += 1
    print("E10 ok: (10.7) and x = N^T y,", cnt, "components")


def e11():
    for n in range(3, 401):
        ps, a_s = F(2 * n, n - 1), F(1, n - 1)
        al = F(1, 30 * n * (n - 1) ** 2)
        zexp = -F(1, 10 * n)                                                               # Z = R_0^zexp
        mu = -zexp / (n - 1)                                                               # mu_0 = R_0^mu
        assert mu * a_s == 3 * al == F(1, 10 * n * (n - 1) ** 2)
        for p in (ps, ps + F(1, 8 * n * n), ps + F(1, 4 * n * n)):
            a = p / (2 * n)
            assert a >= a_s and n * a == p / 2 and (n - 1) * a - 1 == (n - 1) * (p - ps) / (2 * n) and 0 < 2 * a < 2
            assert -mu + zexp * (2 - p) >= F(1, 10 * n * (n - 1)) >= 3 * al                # Part 2
            assert -n * mu + zexp * 2 * n * (1 - a) >= -F(2 * n - 3, 10 * (n - 1)) > -F(1, 5)       # Part 3
            assert 3 * al - al == 2 * al > 0 and F(4, 5) - al > 0                          # exponents after (10.4)
            assert p <= 4 and p / n <= 2
        assert ps / n == F(2, n - 1)                                                       # Hoelder for n-1 factors
    print("E11 ok: exponents of Section 10, 3<=n<=400, both ends and the middle of the interval")


def e12():
    for n in range(3, 3001):
        top = F(2 * n, n - 1) + F(1, 4 * n * n)
        assert 2 < F(2 * n, n - 1) and top < 4
        assert 2 + F(2, n - 2) > top
        r = n - 1
        assert (r - 1) * top < 2 * r
        assert r == 2 or F(2 * r, r - 1) < F(2 * (r - 1), r - 2)                           # 2r/(r-1) decreases
    print("E12 ok: gap conditions in the proof of Theorem B, 3<=n<=3000")


def e13():
    assert all(sorted(pow(2, k, 5) * j % 5 for j in range(5)) == [0, 1, 2, 3, 4] for k in range(400))
    LOG2 = F(6931472, 10 ** 7)                                                             # < log 2

    def layer(Q):
        s = F(1)
        while Q <= s / 2:
            s /= 2
        return s

    def grow(depth, kids, choose):
        """each node: (m, e, position in label space). returns nodes per depth with Q, mt = m/Q, and the group data"""
        nodes = [[(F(1), F(1), F(1), F(1), None)]]                                         # m, e, Q, mt
        stats = {}
        levels = [[dict(m=F(1), en=F(1), Q=F(1), mt=F(1), pos=F(0), width=F(1))]]
        for dep in range(depth):
            nxt = []
            for A in levels[-1]:
                ms, es = choose(A["m"], A["en"], kids, dep)
                group = kids >= 2 and ms[0] > 0 and ms[1] > 0 and random.random() < 0.85
                if group:
                    p_, m_ = (0, 1) if ms[0] >= ms[1] else (1, 0)
                    x = ms[m_] / (ms[0] + ms[1])
                    assert 0 < x <= F(1, 2)
                    st = stats.setdefault(layer(A["Q"]), [F(0), F(0), F(0)])
                    st[0] += ms[m_]
                    st[1] += es[m_]
                    st[2] += x * es[p_]
                kidsum = F(0)
                best = F(0)
                for t in range(kids):
                    if ms[t] == 0:
                        continue
                    if group and t < 2:
                        Q, mt = A["Q"] * ((1 - x) if t == p_ else x), A["mt"] * (ms[0] + ms[1]) / A["m"]
                    else:
                        Q, mt = A["Q"], A["mt"] * ms[t] / A["m"]
                    assert ms[t] == Q * mt                                                 # m(A) = Q_A * mtilde(A)
                    kidsum += mt
                    if not (group and t == 1):
                        best += mt
                    nxt.append(dict(m=ms[t], en=es[t], Q=Q, mt=mt, group=group, t=t, parent=A))
                assert kidsum <= 2 * A["mt"] and best <= A["mt"]
            levels.append(nxt)
        return levels, stats

    def ch(m, en, kids, dep):
        a = [F(random.randint(0, 9)) for _ in range(kids)]
        b = [F(random.randint(0, 9)) for _ in range(kids)]
        a[0] += 1
        b[-1] += 1
        return [m * x / sum(a) for x in a], [en * x / sum(b) for x in b]

    def ch_heavy(m, en, kids, dep):
        a = [F(dep + 1), F(1)] + [F(0)] * (kids - 2)
        b = [F(999), F(1)] + [F(0)] * (kids - 2)
        return [m * x / sum(a) for x in a], [en * x / sum(b) for x in b]

    worst = [F(0)] * 3
    for _ in range(120):
        for kids, c, dep in ((2, ch, 7), (3, ch, 6), (4, ch, 5), (2, ch_heavy, 9)):
            levels, stats = grow(dep, kids, c)
            for st in stats.values():
                assert st[0] <= 1 and st[1] <= 1 and st[2] <= LOG2 + F(1, 2)
                worst = [max(u, v) for u, v in zip(worst, st)]
            # strip: from every group take only one of the two children; then the sum of mtilde stays <= 1 at every depth
            keep = {id(levels[0][0])}
            for lev in levels[1:]:
                pick, tot = {}, F(0)
                for A in lev:
                    if id(A["parent"]) not in keep:
                        continue
                    if A["group"] and A["t"] < 2:
                        side = pick.setdefault(id(A["parent"]), random.randint(0, 1))
                        if A["t"] != side:
                            continue
                    keep.add(id(A))
                    tot += A["mt"]
                assert tot <= 1
    print("E13 ok: five grids; Lemma 11 on 480 random trees, largest normalised sums in (b):", [round(float(x), 3) for x in worst])


def e14():
    b, x, t, r2, n, k = sp.symbols("b x t r2 n k", positive=True)
    val = sp.expand((sp.exp(b) * sp.cos(x) - 1) ** 2 + (sp.exp(b) * sp.sin(x)) ** 2)
    rhs = (sp.exp(b) - 1) ** 2 + 4 * sp.exp(b) * sp.sin(x / 2) ** 2
    assert sp.simplify(sp.expand_trig(sp.expand(val - rhs)).rewrite(sp.exp)) == 0 or sp.simplify((val - rhs).rewrite(sp.exp)) == 0

    def heat(tt):
        return (4 * sp.pi * tt) ** (-n / 2) * sp.exp(-r2 / (4 * tt))
    assert sp.simplify(sp.powsimp(sp.expand_log(sp.log(heat(2 * t) / heat(t)), force=True) - (-n / 2 * sp.log(2) + r2 / (8 * t)))) == 0
    # (5.4): h_{2^k t}/h_t >= 2^{-nk/2}, i.e. 1/(4t) - 1/(4 2^k t) >= 0
    assert all(1 - F(1, 2 ** j) >= 0 for j in range(60))
    # 5.4: |z|^2/(4 2^k) <= |y-z|^2/2 + 1/2 if 2^k >= 1+|y|^2, k>=1: from |z|^2 <= 2|y-z|^2 + 2|y|^2
    for j in range(1, 40):
        assert F(2, 4 * 2 ** j) <= F(1, 4) and F(2, 4 * 2 ** j) * (2 ** j - 1) < F(1, 2)
    print("E14 ok: formula after (5.13); Gaussian factors in 5.3 and 5.4")


if __name__ == "__main__":
    for f in (e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14):
        f()
    print("ALL EXACT TESTS PASSED")
