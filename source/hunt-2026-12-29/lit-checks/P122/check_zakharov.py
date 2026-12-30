"""Exact test (Gaussian rationals, trigonometric polynomials on T) of the identities used for the 1D Zakharov system

  i u_t = -u_xx + n u,   n_t = -c^2 V_x,   V_t = -n_x - (|u|^2)_x          (rho = |u|^2)

(Z1)  d/dt [ |u_t|^2 + 1/2 |n_x|^2 + c^2/2 |V_x|^2 - n^2 rho ] = 2 n_t |u_x|^2 - n^2 rho_t        (integrated over T)

(Zm)  m >= 2, D = d_x^m :
      E = |d^{m+1}u|^2 + 1/2 |D n|^2 + c^2/2 |D V|^2 + D n D rho
          + 2m Re( d^{m-1}n  D u  conj(u_x) ) + n |D u|^2 + 2 sum_{1<=j<=m-1} C(m,j) Re( D u  d^j n  conj(d^{m-j}u) )
      dE/dt = 2 sum_{j<=m-2} C(m,j) Re( D n  d^j u_t  conj(d^{m-j}u) )
          + 2m Re( d^{m-1}n_t D u conj(u_x) + d^{m-1}n D u conj(u_xt) - d^{m-1}n d^{m-1}u_t conj(u_xx) )
          + n_t |D u|^2 + 2 sum_{1<=j<=m-1} C(m,j) Re( D u ( d^j n_t conj(d^{m-j}u) + d^j n conj(d^{m-j}u_t) ) ).
"""
import random
from fractions import Fraction as Fr
from math import comb
from check_identities_2d import C, T, I, const, Jet, rand_u


def d(f, k):
    for _ in range(k):
        f = f.dx(0)
    return f


def real_rand(nm, K):
    f = rand_u(1, nm, K)
    return f + f.conj()


def mean(f):
    return f.d.get((0,), C(0))


def test(nm, K, c2, mmax):
    u, n, V = rand_u(1, nm, K), real_rand(2, K), real_rand(2, K)
    rho = u * u.conj()
    ut = (d(u, 2) - n * u).scale(I)
    nt = d(V, 1).scale(C(-c2))
    Vt = (d(n, 1) + d(rho, 1)).scale(C(-1))
    utt = (d(ut, 2) - nt * u - n * ut).scale(I)
    rhot = ut * u.conj() + u * ut.conj()
    ju, jut, jn, jV = Jet(u, ut), Jet(ut, utt), Jet(n, nt), Jet(V, Vt)
    jr = ju * ju.conj()
    half = C(Fr(1, 2))
    E = jut * jut.conj() + (d(jn, 1) * d(jn, 1)).scale(half) + (d(jV, 1) * d(jV, 1)).scale(C(Fr(c2) / 2)) - jn * jn * jr
    rhs = (nt * d(u, 1) * d(u, 1).conj()).scale(C(2)) - n * n * rhot
    res = [(mean(E.t) - mean(rhs)).zero()]
    for m in range(2, mmax + 1):
        E = d(ju, m + 1) * d(ju, m + 1).conj() + (d(jn, m) * d(jn, m)).scale(half) \
            + (d(jV, m) * d(jV, m)).scale(C(Fr(c2) / 2)) + d(jn, m) * d(jr, m)
        E = E + (d(jn, m - 1) * d(ju, m) * d(ju, 1).conj()).scale(C(2 * m)) + jn * d(ju, m) * d(ju, m).conj()
        for j in range(1, m):
            E = E + (d(ju, m) * d(jn, j) * d(ju, m - j).conj()).scale(C(2 * comb(m, j)))
        r = const(0, 1)
        for j in range(0, m - 1):
            r = r + (d(n, m) * d(ut, j) * d(u, m - j).conj()).scale(C(2 * comb(m, j)))
        r = r + (d(nt, m - 1) * d(u, m) * d(u, 1).conj() + d(n, m - 1) * d(u, m) * d(ut, 1).conj()
                 - d(n, m - 1) * d(ut, m - 1) * d(u, 2).conj()).scale(C(2 * m))
        r = r + nt * d(u, m) * d(u, m).conj()
        for j in range(1, m):
            r = r + (d(u, m) * (d(nt, j) * d(u, m - j).conj() + d(n, j) * d(ut, m - j).conj())).scale(C(2 * comb(m, j)))
        res.append(mean(E.t).a == mean(r).a)
    return res


if __name__ == "__main__":
    random.seed(76)
    for nm, K, c2, mmax, reps in [(3, 3, 1, 5, 6), (4, 4, Fr(9, 4), 4, 4), (5, 3, 2, 6, 3)]:
        out = [test(nm, K, c2, mmax) for _ in range(reps)]
        print("c^2=%s: (Z1) and (Zm), m=2..%d:" % (c2, mmax), all(all(r) for r in out))
