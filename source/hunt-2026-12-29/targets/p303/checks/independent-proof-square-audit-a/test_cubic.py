"""Test of (2.2),(2.3),(2.4), of ∂_a u = (K+i)Z_a u/2, and of the conormals of Lemma 2.3 (iii), with 60 digits.
Band function along a ray: exp(i xi B) C u = e^{-iE(xi)}u ; coefficient of xi^3 by Richardson-free high precision interpolation."""
import mpmath as mp
import random

mp.mp.dps = 60
random.seed(7)


def rnd():
    return mp.mpf(random.gauss(0, 1))


def coin_from_K(a, b, K):
    r = mp.sqrt(a * a + b * b)
    ah, bh = a / r, b / r
    s2 = mp.sqrt(2)
    f = [mp.matrix([1, -1, 0, 0]) / s2, mp.matrix([0, 0, 1, -1]) / s2, mp.matrix([bh, bh, -ah, -ah]) / s2]
    u = mp.matrix([a, a, b, b])
    I3 = mp.eye(3)
    Cpp = (K - 1j * I3) * ((K + 1j * I3) ** -1)
    un = u / mp.sqrt(2 * (a * a + b * b))
    C = un * un.T
    for i in range(3):
        for j in range(3):
            C = C + Cpp[i, j] * (f[i] * f[j].T)
    return C, u, f, ah, bh


def E_at(C, k1, k2, u0):
    """energy near 0 of D(k)C : Newton on (u,lambda) starting from exact pair"""
    D = [mp.expj(k1), mp.expj(-k1), mp.expj(k2), mp.expj(-k2)]
    V = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            V[i, j] = D[i] * C[i, j]
    u = u0.copy()
    nrm = (u0.H * u0)[0]
    lam = (u0.H * V * u0)[0] / nrm
    for it in range(9):
        # bordered Newton
        A = mp.matrix(5, 5)
        rhs = mp.matrix(5, 1)
        r = V * u - lam * u
        for i in range(4):
            for j in range(4):
                A[i, j] = V[i, j] - (lam if i == j else 0)
            A[i, 4] = -u[i]
            A[4, i] = mp.conj(u0[i])
            rhs[i] = -r[i]
        rhs[4] = nrm - (u0.H * u)[0]
        d = mp.lu_solve(A, rhs)
        for i in range(4):
            u[i] += d[i]
        lam += d[4]
        if mp.norm(d) < mp.mpf(10) ** (-50):
            break
    return -mp.arg(lam), u


def coeffs(fun, h, n=8):
    """Taylor coefficients at 0 from values at symmetric nodes, polynomial interpolation of degree 2n"""
    xs = [h * j for j in range(-n, n + 1)]
    ys = [fun(x) for x in xs]
    N = 2 * n + 1
    A = mp.matrix(N, N)
    b = mp.matrix(N, 1)
    for i in range(N):
        for j in range(N):
            A[i, j] = (mp.mpf(i - n)) ** j
        b[i] = ys[i]
    c = mp.lu_solve(A, b)
    return [c[j] / h ** j for j in range(5)]


for trial in range(6):
    a, b = abs(rnd()) + mp.mpf('0.2'), abs(rnd()) + mp.mpf('0.2')
    # random Hermitian K with K11 K22 = (Re K12)^2
    sgn = random.choice([1, -1])
    p, q = rnd(), rnd()
    K11, K22, Re12 = sgn * p * p, sgn * q * q, sgn * p * q
    Im12 = rnd()
    K31, K32, K33 = mp.mpc(rnd(), rnd()), mp.mpc(rnd(), rnd()), rnd()
    K12 = mp.mpc(Re12, Im12)
    K = mp.matrix([[K11, K12, mp.conj(K31)], [mp.conj(K12), K22, mp.conj(K32)], [K31, K32, K33]])
    C, u, f, ah, bh = coin_from_K(a, b, K)
    # unitarity
    un = mp.norm(C.H * C - mp.eye(4))
    H = -mp.matrix([[ah ** 2 * K11, ah * bh * Re12], [ah * bh * Re12, bh ** 2 * K22]])
    e = mp.matrix([bh * q, -ah * p])
    e = e / mp.norm(e)
    He = mp.norm(H * e)
    q3 = -mp.mpf(1) / 2 * e[0] * e[1] * Im12 * mp.im(ah * e[0] * K31 + bh * e[1] * K32)
    h = mp.mpf('0.0005')
    cc = coeffs(lambda x: E_at(C, x * e[0], x * e[1], u)[0], h)
    # Hessian along coordinate axes and diagonal
    c1 = coeffs(lambda x: E_at(C, x, mp.mpf(0), u)[0], h)[2] * 2
    c2 = coeffs(lambda x: E_at(C, mp.mpf(0), x, u)[0], h)[2] * 2
    c3 = coeffs(lambda x: E_at(C, x, x, u)[0], h)[2] * 2
    print('trial', trial, 'unit %.1e' % un, '|He| %.1e' % He, 'E0..E2: %.1e %.1e %.1e' % (cc[0], cc[1], cc[2]), ' q3 numeric %s formula %s diff %.1e' % (mp.nstr(cc[3], 15), mp.nstr(q3, 15), cc[3] - q3))
    print('     Hessian: diff %.1e %.1e %.1e' % (c1 - H[0, 0], c2 - H[1, 1], (c3 - c1 - c2) / 2 - H[0, 1]))
