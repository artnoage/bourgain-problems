"""Own test of Theorem 1; evidence, not proof.

Unknowns are the 2N+1 edges e = (l0, a_1, b_1, ..., a_N, b_N).
Constraints C(e) = 0: int of kappa' over the bands gives kappa(a_n) = pi n, and e_1 = 0 (mean value 0).
Along a path with C = 0 and I = I0 + t h one has, with DH = sum omega_n DI_n + sum l_c DC_c,
     H'' = D^2( H - omega.I - l.C )[e', e'].
So the second derivative of H in the actions is computed WITHOUT solving again for the edges,
without kappa'' and without the formula of the text.  It is compared with
     -16 sum r_k (d_h Y_k)^2,
where d_h Y_k is the numerical derivative of the height Y_k = int_{a_k}^{mu_k} |kappa'| along e'.
Also compared: omega_n (multiplier) with 8 q(a_n), q the quasi-energy of the text; sum r_k = 3P/2.
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, sqrt, pi, cos, sin, fsum, polyroots

mp.dps = 50
NODES = 90
TH = [(2 * j - 1) * pi / (2 * NODES) for j in range(1, NODES + 1)]
CO = [cos(t) for t in TH]


def absR(e, l, skip=()):
    p = mpf(1)
    for j, x in enumerate(e):
        if j not in skip:
            p *= abs(l - x)
    return p


def arc(e, i, j, f):
    """int_{e_i}^{e_j} f / sqrt|R| dl  (e_i, e_j neighbouring edges)"""
    c, d = (e[i] + e[j]) / 2, (e[j] - e[i]) / 2
    return pi / NODES * fsum(f(c + d * x) / sqrt(absR(e, c + d * x, (i, j))) for x in CO)


def chi_coeff(e):
    N = (len(e) - 1) // 2
    A, b = matrix(N, N), matrix(N, 1)
    for n in range(N):
        i, j = 1 + 2 * n, 2 + 2 * n
        for p in range(N):
            A[n, p] = arc(e, i, j, lambda l: l ** p)
        b[n] = -arc(e, i, j, lambda l: l ** N)
    c = lu_solve(A, b)
    return [c[p] for p in range(N)] + [mpf(1)]


def ev(c, l):
    s = mpf(0)
    for x in reversed(c):
        s = s * l + x
    return s


def series(e, c, order=3):
    """kappa' = 1/2 l^(-1/2) (1 + c_1/l + c_2/l^2 + ...)"""
    N = len(c) - 1
    inv = [mpf(1)]                      # prod (1 - x/l)^(-1/2), one factor after the other
    inv += [mpf(0)] * order
    for x in e:
        f = [mpf(1)]
        for k in range(1, order + 1):
            f.append(f[-1] * x * (mpf(2 * k - 1) / (2 * k)))
        inv = [fsum(inv[i] * f[k - i] for i in range(k + 1)) for k in range(order + 1)]
    num = [c[N - k] if N >= k else mpf(0) for k in range(order + 1)]
    return [fsum(num[i] * inv[k - i] for i in range(k + 1)) for k in range(order + 1)]


def data(e, idx):
    """returns constraints C (N+1), actions I (N), H, P, chi"""
    N = len(idx)
    c = chi_coeff(e)
    s = series(e, c)
    C, prev = [], 0
    for n in range(N):
        C.append(abs(arc(e, 2 * n, 2 * n + 1, lambda l: ev(c, l))) / 2 - pi * (idx[n] - prev))
        prev = idx[n]
    C.append(s[1])
    I = []
    for n in range(N):
        sg = (-1) ** (N - 1 - n)
        I.append(arc(e, 1 + 2 * n, 2 + 2 * n, lambda l: l * sg * ev(c, l)) / pi)
    return C, I, 16 * s[3] / 5, 4 * s[2] / 3, c


def solve_edges(idx, gam):
    """edges for prescribed gap lengths"""
    N = len(idx)
    x = [mpf(0)] + [(pi * n) ** 2 for n in idx]

    def edges(x):
        e = [x[0]]
        for n in range(N):
            e += [x[n + 1] - gam[n] / 2, x[n + 1] + gam[n] / 2]
        return e
    x[0] = -fsum(g * g for g in gam) / 100
    for it in range(60):
        F = data(edges(x), idx)[0]
        if max(abs(v) for v in F) < mpf(10) ** (-44):
            return edges(x)
        J = matrix(N + 1, N + 1)
        st = mpf(10) ** (-24)
        for j in range(N + 1):
            y = list(x)
            y[j] += st
            G = data(edges(y), idx)[0]
            for i in range(N + 1):
                J[i, j] = (G[i] - F[i]) / st
        dx = lu_solve(J, matrix([-v for v in F]))
        t = mpf(1)
        while True:
            y = [x[j] + t * dx[j] for j in range(N + 1)]
            ee = edges(y)
            if all(ee[j] < ee[j + 1] for j in range(2 * N)):
                break
            t /= 2
        x = y
    raise RuntimeError("no convergence")


def mus(e, c):
    N = len(c) - 1
    r = polyroots(list(reversed(c)), maxsteps=500, extraprec=300)
    r = sorted(mp.re(z) for z in r)
    for n in range(N):
        assert e[1 + 2 * n] < r[n] < e[2 + 2 * n]
    return r


def height(e, c, n, mu):
    """Y_n = int_{a_n}^{mu_n} |chi|/(2 sqrt|R|); l = a + (mu-a) sin^2 th removes the root at a"""
    a, L = e[1 + 2 * n], mu - e[1 + 2 * n]
    # Gauss-Legendre in th on [0, pi/2]; the integrand is analytic there
    f = lambda th: abs(ev(c, a + L * sin(th) ** 2)) / sqrt(absR(e, a + L * sin(th) ** 2, (1 + 2 * n,))) * sqrt(L) * cos(th)
    return mp.quad(f, [0, pi / 4, pi / 2])


def test(idx, gam, h):
    N = len(idx)
    gam = [mpf(g) for g in gam]
    h = [mpf(x) for x in h]
    e = solve_edges(idx, gam)
    D = 2 * N + 1
    C, I, H, P, c = data(e, idx)
    st = mpf(10) ** (-16)
    JC, JI, JH = matrix(N + 1, D), matrix(N, D), matrix(1, D)
    for j in range(D):
        v = []
        for s in (-2, -1, 1, 2):
            y = list(e)
            y[j] += s * st
            v.append(data(y, idx))
        dd = lambda g: (g(v[0]) - 8 * g(v[1]) + 8 * g(v[2]) - g(v[3])) / (12 * st)
        for i in range(N + 1):
            JC[i, j] = dd(lambda q: q[0][i])
        for i in range(N):
            JI[i, j] = dd(lambda q: q[1][i])
        JH[0, j] = dd(lambda q: q[2])
    A, b, bT = matrix(D, D), matrix(D, 1), matrix(D, 1)
    for j in range(D):
        for i in range(N + 1):
            A[i, j] = JC[i, j]
        for i in range(N):
            A[N + 1 + i, j] = JI[i, j]
        bT[j] = JH[0, j]
    for i in range(N):
        b[N + 1 + i] = h[i]
    de = lu_solve(A, b)
    lag = lu_solve(A.T, bT)
    om = [lag[N + 1 + i] for i in range(N)]

    def G(t):
        q = data([e[j] + t * de[j] for j in range(D)], idx)
        return q[2] - fsum(om[i] * q[1][i] for i in range(N)) - fsum(lag[i] * q[0][i] for i in range(N + 1))
    s2 = mpf(10) ** (-9)
    g = [G(k * s2) for k in (-3, -2, -1, 0, 1, 2, 3)]
    lhs = (g[0] / 90 - 3 * g[1] / 20 + 3 * g[2] / 2 - 49 * g[3] / 18 + 3 * g[4] / 2 - 3 * g[5] / 20 + g[6] / 90) / s2 ** 2

    # right side of Theorem 1
    mu = mus(e, c)
    w = lambda n: (lambda l: abs(mp.fprod(l - mu[j] for j in range(N) if j != n)) / 2)
    m, sig, M = [], [], matrix(N, N)
    for n in range(N):
        i, j = 1 + 2 * n, 2 + 2 * n
        m.append(arc(e, i, j, w(n)))
        sig.append(arc(e, i, j, lambda l: w(n)(l) * (l - mu[n]) ** 2) / m[n])
        for k in range(N):
            if k != n:
                M[n, k] = arc(e, i, j, lambda l: w(n)(l) * (l - mu[n]) ** 2 / ((l - mu[k]) * (mu[n] - mu[k]))) / m[n]
    one = mp.eye(N)
    r = lu_solve(one - M, matrix([3 * x for x in sig]))
    st = mpf(10) ** (-10)
    Yd = []
    vals = []
    for s in (-2, -1, 1, 2):
        y = [e[j] + s * st * de[j] for j in range(D)]
        cc = chi_coeff(y)
        mm = mus(y, cc)
        vals.append([height(y, cc, n, mm[n]) for n in range(N)])
    for n in range(N):
        Yd.append((vals[0][n] - 8 * vals[1][n] + 8 * vals[2][n] - vals[3][n]) / (12 * st))
    rhs = -16 * fsum(r[k] * Yd[k] ** 2 for k in range(N))
    # frequencies: 8 q(a_n), q' = V kappa'
    V = lambda l: 3 * l - fsum(r[k] / (l - mu[k]) for k in range(N))
    q, qq = mpf(0), []
    for n in range(N):
        sg = (-1) ** (N - n)
        q += arc(e, 2 * n, 2 * n + 1, lambda l: V(l) * sg * ev(c, l)) / 2
        qq.append(8 * q)
    # spectral radius of M (power iteration on the non-negative matrix)
    v = matrix([mpf(1)] * N)
    sr = mpf(0)
    for _ in range(200):
        u = M * v
        sr = max(abs(u[i]) for i in range(N)) if N > 1 else mpf(0)
        if sr == 0:
            break
        v = u / sr
    n_ = lambda x, d=18: mp.nstr(x, d)
    print("A =", idx, " gaps", [n_(x, 6) for x in gam], " h", [n_(x, 4) for x in h])
    print("   I =", [n_(x, 10) for x in I], "  P - sum 2 pi n I_n =", n_(P - fsum(2 * pi * k * x for k, x in zip(idx, I)), 3))
    print("   H''  (Lagrange)     =", n_(lhs))
    print("   -16 sum r (dY)^2    =", n_(rhs), "  rel. difference", n_(abs(lhs / rhs - 1), 3))
    print("   omega (multipliers) =", [n_(x) for x in om])
    print("   8 q(a_n)            =", [n_(x) for x in qq])
    print("   sum r - 3P/2 =", n_(fsum(r) - 3 * P / 2, 3), "  r/(3 sigma^2) =", [n_(r[k] / (3 * sig[k]), 6) for k in range(N)], "  spectral radius M ~", n_(sr, 5))
    sys.stdout.flush()


if __name__ == "__main__":
    test([1], ["2.0"], [1])
    test([3], ["25"], [1])
    test([1, 2], ["6", "9"], [1, "-0.7"])
    test([1, 2], ["6", "9"], ["0.4", "1.3"])
    test([2, 5], ["14", "0.5"], ["1", "1"])
    test([1, 2, 3], ["7", "15", "20"], ["1", "-1", "0.5"])
    test([1, 3, 4], ["12", "30", "8"], ["-0.3", "0.8", "1.1"])
