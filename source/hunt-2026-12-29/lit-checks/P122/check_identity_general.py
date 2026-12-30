"""Exact test (Gaussian rationals, trigonometric polynomials on T^d) of the one identity on which Proposition B rests:

  i u_t + Delta u = g(x,u,ubar),  g = dF/dubar,  F(x,u,ubar) real,
  A = d^2F/dubar^2,  B = d^2F/(du dubar)  (real),  v = grad^{k-1} u,  w = grad^k u,  R_k = grad^k g - B w - A conj(w),

  d/dt [ ||w||^2 + Re int A conj(v).conj(v) ]
     = 2 Im int R_k . conj(w) - 2 Im int grad A . (conj v . grad conj v) + Re int A_t conj(v).conj(v)
       - 2 Im int A conj(v) . conj(grad^{k-1} g) .

F is a random real polynomial in (u, ubar) of degree <= 4 (or 5) whose coefficients are random trigonometric polynomials in x.
The projected equation i u_t + Delta u = P g (P = projection on a symmetric set of frequencies, P u = u) is tested too.
"""
import random
from fractions import Fraction as Fr
from check_identities_2d import C, T, I, const, grads, Jet, jconst, rand_u


def power(x, n, dim):
    r = const(1, dim)
    for _ in range(n):
        r = r * x
    return r


def jpower(x, n, dim):
    r = jconst(1, dim)
    for _ in range(n):
        r = r * x
    return r


def random_F(dim, deg, K):
    """dict (a,b) -> trigonometric polynomial c_ab with c_ba = conj(c_ab)"""
    F = {}
    for a in range(deg + 1):
        for b in range(a, deg + 1 - a):
            c = rand_u(dim, 2, K)
            if a == b:
                c = c + c.conj()
                F[(a, a)] = c
            else:
                F[(a, b)] = c
                F[(b, a)] = c.conj()
    return F


def ev(F, da, db, u, dim):
    """derivative d_u^da d_ubar^db of F at u"""
    r = const(0, dim)
    ub = u.conj()
    for (a, b), c in F.items():
        if a >= da and b >= db:
            f = 1
            for i in range(da):
                f *= a - i
            for i in range(db):
                f *= b - i
            r = r + (c * power(u, a - da, dim) * power(ub, b - db, dim)).scale(C(f))
    return r


def project(f, S):
    return f if S is None else T({k: v for k, v in f.d.items() if k in S})


def test(dim, deg, nmodes, K, kmax, proj=False):
    u = rand_u(dim, nmodes, K)
    S = None
    if proj:
        S = set(u.d) | {tuple(-x for x in k) for k in u.d} | {(0,) * dim}
    F = random_F(dim, deg, 1)
    g = ev(F, 0, 1, u, dim)
    A, B = ev(F, 0, 2, u, dim), ev(F, 1, 1, u, dim)
    assert not (B - B.conj()).d
    ut = (u.lap() - project(g, S)).scale(I)
    At = ev(F, 1, 2, u, dim) * ut + ev(F, 0, 3, u, dim) * ut.conj()
    res = []
    ju = Jet(u, ut)
    for k in range(2, kmax + 1):
        jw, jv = grads(ju, k, dim), grads(ju, k - 1, dim)
        E = jconst(0, dim)
        for idx in jw:
            E = E + jw[idx] * jw[idx].conj()
        Q = jconst(0, dim)
        for idx in jv:
            Q = Q + jv[idx].conj() * jv[idx].conj()
        Q = Jet(A, At) * Q
        dE = E.t.mean(dim).a + Q.t.mean(dim).a
        w, v = grads(u, k, dim), grads(u, k - 1, dim)
        gg, gg1 = grads(g, k, dim), grads(project(g, S), k - 1, dim)
        t1 = const(0, dim)
        for idx in w:
            t1 = t1 + (gg[idx] - B * w[idx] - A * w[idx].conj()) * w[idx].conj()
        t2 = const(0, dim)
        for j in range(dim):
            s = const(0, dim)
            for idx in v:
                vb = v[idx].conj()
                s = s + vb * vb.dx(j)
            t2 = t2 + A.dx(j) * s
        vv, t4 = const(0, dim), const(0, dim)
        for idx in v:
            vb = v[idx].conj()
            vv = vv + vb * vb
            t4 = t4 + vb * gg1[idx].conj()
        r = 2 * t1.mean(dim).b - 2 * t2.mean(dim).b + (At * vv).mean(dim).a - 2 * (A * t4).mean(dim).b
        res.append(dE == r)
    return res


if __name__ == "__main__":
    random.seed(1994)
    for dim, deg, nm, K, kmax, reps, proj in [
        (1, 4, 4, 3, 5, 5, False),
        (1, 5, 3, 3, 4, 3, False),
        (2, 4, 4, 2, 3, 4, False),
        (3, 4, 3, 1, 3, 2, False),
        (1, 4, 4, 3, 4, 4, True),
        (2, 4, 4, 2, 3, 2, True),
    ]:
        out = [test(dim, deg, nm, K, kmax, proj) for _ in range(reps)]
        print("d=%d deg F=%d projected=%s k=2..%d:" % (dim, deg, proj, kmax), all(all(r) for r in out))
