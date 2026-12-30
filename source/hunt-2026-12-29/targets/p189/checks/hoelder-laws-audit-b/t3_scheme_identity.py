"""Test 3: the exact identities [M,(2.10)] (current through one bond) and [G,(6.11)] (norm in an inner set)
for potentials with huge values.  High precision floating point (mpmath), no proof.

The left-hand sides are computed directly from the equation on the lattice:
u'(x) = -i( sum_{y~x} u(y) + V_x u(x) + lam |u(x)|^2 u(x) ), p = 1, D = 1.
The right-hand sides are computed from the definitions of J_j, U_j, F_j, G_j.
r and K are chosen by hand (the identities hold for all choices); no smallness is assumed.
"""
import random
from collections import defaultdict
from mpmath import mp, mpf, mpc, matrix, eigsy, tan, pi, sqrt, log, cos

mp.dps = 80
random.seed(7)


def padd(P, Q, c=1):
    R = defaultdict(lambda: mpc(0), P)
    for k, v in Q.items():
        R[k] += c * v
    return R


def mono_mul(k1, k2):
    return tuple(x + y for x, y in zip(k1, k2))


def pmul(P, Q):
    R = defaultdict(lambda: mpc(0))
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            R[mono_mul(k1, k2)] += v1 * v2
    return R


def pdiff(P, idx):
    R = defaultdict(lambda: mpc(0))
    for k, v in P.items():
        e = k[idx]
        if e:
            kk = list(k)
            kk[idx] -= 1
            R[tuple(kk)] += v * e
    return R


def swap(P, n):
    R = defaultdict(lambda: mpc(0))
    for k, v in P.items():
        R[k[n:] + k[:n]] += v
    return R


def peval(P, z):
    s = mpc(0)
    for k, v in P.items():
        t = v
        for i, e in enumerate(k):
            if e:
                t *= z[i] ** e
        s += t
    return s


def potential(kind, x):
    U = mpf(random.random())
    if kind == 'cauchy*1e6':
        return mpf(10) ** 6 * tan(pi * (U - mpf(1) / 2))
    if kind == 'gauss':
        return mpf(random.gauss(0, 3))
    if kind == 'heavy':            # P(|V|>v) ~ v^(-1/4)
        return (1 if random.random() < .5 else -1) * U ** (-4)
    if kind == 'cantor*5':
        s = mpf(0)
        for i in range(1, 120):
            s += 2 * random.randint(0, 1) * mpf(3) ** (-i)
        return 5 * s
    raise ValueError


def modes(lo, hi, V):
    n = hi - lo + 1
    A = matrix(n, n)
    for i in range(n):
        A[i, i] = V[lo + i]
        if i + 1 < n:
            A[i, i + 1] = A[i + 1, i] = 1
    E, Q = eigsy(A)
    phi = [[Q[y, i] for y in range(n)] for i in range(n)]      # phi[i][y-lo]
    cen = []
    for i in range(n):
        ab = [abs(t) for t in phi[i]]
        cen.append(lo + ab.index(max(ab)))
    return [E[i] for i in range(n)], phi, cen


def setup(lo, hi, V, u, lam):
    n = hi - lo + 1
    E, phi, cen = modes(lo, hi, V)
    a = [sum(phi[i][y - lo] * u[y] for y in range(lo, hi + 1)) for i in range(n)]
    du = {x: -1j * (u[x - 1] + u[x + 1] + V[x] * u[x] + lam * abs(u[x]) ** 2 * u[x]) for x in range(lo, hi + 1)}
    da = [sum(phi[i][y - lo] * du[y] for y in range(lo, hi + 1)) for i in range(n)]
    e = [phi[i][0] * u[lo - 1] + phi[i][n - 1] * u[hi + 1] for i in range(n)]
    z = a + [t.conjugate() for t in a]
    dz = da + [t.conjugate() for t in da]
    # h_i as polynomials: sum_y phi_i(y) |u|^2 u, coefficients T(i;i1,i2,i3)
    hco = {}
    for i in range(n):
        for i1 in range(n):
            for i2 in range(i1, n):
                for i3 in range(n):
                    hco[i, i1, i2, i3] = (1 if i1 == i2 else 2) * sum(
                        phi[i][y] * phi[i1][y] * phi[i2][y] * phi[i3][y] for y in range(n))
    return n, E, phi, cen, a, du, z, dz, e, hco


def unit(n, *idx):
    k = [0] * (2 * n)
    for i in idx:
        k[i] += 1
    return tuple(k)


def hpoly(i, n, hco, keep):
    R = defaultdict(lambda: mpc(0))
    for i1 in range(n):
        for i2 in range(i1, n):
            for i3 in range(n):
                if keep(i1) and keep(i2) and keep(i3):
                    R[unit(n, i1, i2, n + i3)] += hco[i, i1, i2, i3]
    return R


def scheme(J0, n, E, hloc, hfull, eb, z, lam, K):
    """returns value of sum U_j, its gradient, J_{K+1}, sum(F_j+G_j), number of resonant coefficients found"""
    J = J0
    Utot = defaultdict(lambda: mpc(0))
    rest = mpc(0)
    maxres = mpf(0)
    for j in range(K + 1):
        U = defaultdict(lambda: mpc(0))
        for k, v in J.items():
            d = [k[i] - k[n + i] for i in range(n)]
            if not any(d):
                maxres = max(maxres, abs(v))
                continue
            f = sum(di * Ei for di, Ei in zip(d, E))
            U[k] = -1j * v / f
        Utot = padd(Utot, U)
        Jn = defaultdict(lambda: mpc(0))
        for i in range(n):
            dU = pdiff(U, i)
            dUb = pdiff(U, n + i)
            if not dU and not dUb:
                continue
            hl = hloc(i, j)
            hlb = swap(hl, n)
            Jn = padd(Jn, pmul(dU, hl), -1j * lam)
            Jn = padd(Jn, pmul(dUb, hlb), +1j * lam)
            x, xb = peval(dU, z), peval(dUb, z)
            dh = peval(hfull[i], z) - peval(hl, z)
            rest += -1j * lam * (x * dh - xb * dh.conjugate())
            rest += -1j * (x * eb[i] - xb * eb[i].conjugate())
        J = Jn
    return Utot, J, rest, maxres


def test_bond(kind, R, r, K, lam):
    V = {x: potential(kind, x) for x in range(-R - 1, R + 2)}
    u = {x: mpc(random.gauss(0, 1), random.gauss(0, 1)) for x in range(-R - 1, R + 2)}
    n, E, phi, cen, a, du, z, dz, e, hco = setup(-R, R, V, u, lam)
    b, x = 0, 1
    N = lambda j: (lambda i: abs(cen[i] - b) <= (2 * j + 1) * r)
    J0 = defaultdict(lambda: mpc(0))
    for i in range(n):
        for l in range(n):
            if N(0)(i) and N(0)(l):
                J0[unit(n, l, n + i)] += -1j * (phi[i][b + R] * phi[l][x + R] - phi[l][b + R] * phi[i][x + R])
    hfull = [hpoly(i, n, hco, lambda _: True) for i in range(n)]
    hloc = lambda i, j: hpoly(i, n, hco, N(j + 1))
    U, JK, rest, res = scheme(J0, n, E, hloc, hfull, e, z, lam, K)
    dU = sum(peval(pdiff(U, i), z) * dz[i] for i in range(2 * n))
    jxb = 2 * (u[b].conjugate() * u[x]).imag
    lhs = jxb + dU
    rhs = (jxb - peval(J0, z)) + peval(JK, z) + rest
    size = max(abs(jxb), abs(dU), abs(rest), mpf(10) ** -40)
    return abs(lhs - rhs) / size, res, len(U), max(abs(v) for v in V.values())


def test_inner(kind, ell, I, bd, r, K, lam):
    """[G,(6.11)]: box [-ell, ell], inner set I = [-I, I], boundary points bd = {-I-1, I+1}"""
    V = {x: potential(kind, x) for x in range(-ell - 1, ell + 2)}
    u = {x: mpc(random.gauss(0, 1), random.gauss(0, 1)) for x in range(-ell - 1, ell + 2)}
    n, E, phi, cen, a, du, z, dz, e, hco = setup(-ell, ell, V, u, lam)
    inI = [abs(c) <= I for c in cen]
    # J: polynomial of bidegree (2,2): -i lam sum_x |u|^2 ( ub_I u_O - u_I ub_O )
    Jall = defaultdict(lambda: mpc(0))
    for i1 in range(n):
        for i2 in range(n):
            T = defaultdict(lambda: mpf(0))
            for i3 in range(n):
                for i4 in range(n):
                    if inI[i3] != inI[i4]:
                        c = sum(phi[i1][y] * phi[i2][y] * phi[i3][y] * phi[i4][y] for y in range(n))
                        # term |u|^2 = a_i1 ab_i2 ; ub_I u_O : ab_i3 a_i4 with i3 in I ; u_I ub_O : a_i4 ab_i3 with i4 in I
                        sgn = 1 if inI[i3] else -1
                        Jall[unit(n, i1, i4, n + i2, n + i3)] += -1j * lam * sgn * c
    loc = lambda k, j: any(all(abs(cen[i % n] - b) < 2 * j * r for i, ee in enumerate(k) if ee) for b in bd)
    J1 = defaultdict(lambda: mpc(0), {k: v for k, v in Jall.items() if loc(k, 1)})
    hfull = [hpoly(i, n, hco, lambda _: True) for i in range(n)]
    hloc = lambda i, j: hpoly(i, n, hco, lambda l: abs(cen[l] - cen[i]) < 2 * r)
    U, JK, rest, res = scheme(J1, n, E, hloc, hfull, e, z, lam, K - 1)
    dU = sum(peval(pdiff(U, i), z) * dz[i] for i in range(2 * n))
    dN = sum(2 * (a[i].conjugate() * dz[i]).real for i in range(n) if inI[i])
    E0 = 2 * sum((a[i].conjugate() * e[i]).imag for i in range(n) if inI[i])
    lhs = dN + dU
    rhs = peval(JK, z) + (peval(Jall, z) - peval(J1, z)) + rest + E0
    size = max(abs(dN), abs(dU), abs(rest), mpf(10) ** -40)
    # locality of J_{K+1}
    ok = all(loc(k, K + 1) for k, v in JK.items() if v != 0)
    return abs(lhs - rhs) / size, res, len(U), ok, max(abs(v) for v in V.values())


if __name__ == '__main__':
    f = lambda t: '%.1f' % float(log(t, 10)) if t > 0 else '-inf'
    for kind in ['gauss', 'cantor*5', 'cauchy*1e6', 'heavy']:
        for (R, r, K) in [(2, 1, 1), (3, 1, 1), (2, 1, 2)]:
            err, res, nm, vm = test_bond(kind, R, r, K, mpf('0.7'))
            print('[M,(2.10)] %-11s R=%d r=%d K=%d  max|V|=10^%s  log10 rel.err = %s  log10 resonant coeff = %s  monomials(U)=%d'
                  % (kind, R, r, K, f(vm), f(err), f(res), nm), flush=True)
        for (ell, I, r, K) in [(3, 0, 1, 1), (3, 1, 1, 2)]:
            err, res, nm, ok, vm = test_inner(kind, ell, I, [-I - 1, I + 1], r, K, mpf('0.7'))
            print('[G,(6.11)] %-11s ell=%d I=%d r=%d K=%d  max|V|=10^%s  log10 rel.err = %s  log10 resonant coeff = %s  J_{K+1} local: %s  monomials(U)=%d'
                  % (kind, ell, I, r, K, f(vm), f(err), f(res), ok, nm), flush=True)
