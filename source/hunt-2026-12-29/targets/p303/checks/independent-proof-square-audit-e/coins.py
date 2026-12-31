"""The eight pair coins of 8.5, built from the text only (own code, audit e).
Basis E,W,N,S.  a=b=1.  K13s = K_13/sqrt2, K23s = K_23/sqrt2 are Gaussian rationals."""
from fractions import Fraction as Fr
from gq import *

ONE = G(1)
g1 = [1, -1, 0, 0]
g2 = [0, 0, 1, -1]
g3 = [1, 1, -1, -1]
u1 = [G(1)] * 4
Z1 = diag([1, -1, 0, 0])
Z2 = diag([0, 0, 1, -1])


def outer(a, b):
    return [[G.c(x) * G.c(y).conj() for y in b] for x in a]


def Kfull(K11, K12, K22, K13s, K23s, K33):
    """4x4 matrix f K f^*, zero on u_1"""
    M = zeros(4, 4)
    K11, K12, K22, K13s, K23s, K33 = map(G.c, (K11, K12, K22, K13s, K23s, K33))
    h = Fr(1, 2)
    M = add(M, scal(K11 * h, outer(g1, g1)))
    M = add(M, scal(K22 * h, outer(g2, g2)))
    M = add(M, scal(K12 * h, outer(g1, g2)))
    M = add(M, scal(K12.conj() * h, outer(g2, g1)))
    # f1 f3^* = g1 g3^T/(2 sqrt2); K13/(2 sqrt2) = K13s/2
    M = add(M, scal(K13s * h, outer(g1, g3)))
    M = add(M, scal(K13s.conj() * h, outer(g3, g1)))
    M = add(M, scal(K23s * h, outer(g2, g3)))
    M = add(M, scal(K23s.conj() * h, outer(g3, g2)))
    M = add(M, scal(K33 * Fr(1, 4), outer(g3, g3)))
    return M


P1 = scal(G(Fr(1, 4)), outer([1] * 4, [1] * 4))
Pp = add(eye(4), P1, -1)


def coin_from_K(Kf):
    A = add(add(Kf, scal(I, Pp), -1), P1)
    B = add(add(Kf, scal(I, Pp)), P1)
    return mul(A, inv(B))


def paramsA(p, q, x, y, e1=Fr(1, 2), e2=Fr(-1, 3), X0=Fr(1, 2), v0=Fr(1, 3)):
    K12 = G(x, y)
    # K' eta with eta = sqrt2 e ; K13 = i (K' eta)_1 + X0/sqrt2 -> /sqrt2 : i (K' e)_1 + X0/2
    Ke1 = G(p) * e1 + K12 * e2
    Ke2 = K12.conj() * e1 + G(q) * e2
    K13s = I * Ke1 + G(Fr(X0) / 2)
    K23s = I * Ke2 - G(Fr(v0) / 2)
    K33 = 2 * (p * e1 * e1 + 2 * Fr(x) * e1 * e2 + q * e2 * e2)
    return dict(K11=Fr(p), K12=K12, K22=Fr(q), K13s=K13s, K23s=K23s, K33=Fr(K33), X0=Fr(X0), v0=Fr(v0),
                e=(Fr(e1), Fr(e2)))


def paramsB(z, m, K33, X0=Fr(1, 3), v0=Fr(1, 2), lam=1):
    z1, z2 = map(G.c, z)
    m = G.c(m)
    K13s = m * z1 + G(Fr(X0) / 2)
    K23s = m * z2 - G(Fr(v0) / 2)
    return dict(K11=lam * z1.n2(), K12=lam * z1 * z2.conj(), K22=lam * z2.n2(), K13s=K13s, K23s=K23s, K33=Fr(K33),
                X0=Fr(X0), v0=Fr(v0), z=(z1, z2), m=m, lam=Fr(lam))


def paramsC(cp):
    cp = Fr(cp)
    K13s = G(Fr(3, 20), Fr(7, 10)) / 4   # K13 = (..)/(2 sqrt2) ; /sqrt2 -> /4
    K23s = G(Fr(-1, 6), 1) / 4
    return dict(K11=Fr(1), K12=G(1, Fr(1, 2)), K22=Fr(0), K13s=K13s, K23s=K23s, K33=(1 - 16 * cp) / 20, X0=None,
                v0=Fr(1, 3), cp=cp)


h = Fr
COINS = {
    "SS+": ("A", paramsA(1, 1, h(5, 4), h(1, 2))),
    "SS-": ("A", paramsA(1, -1, h(3, 4), h(1, 2))),
    "EE+": ("A", paramsA(1, 1, h(3, 5), h(2, 5))),
    "EE-": ("A", paramsA(1, 1, h(3, 5), h(6, 5))),
    "B>": ("B", paramsB((1, G(h(1, 2), 1)), G(h(1, 5), h(1, 7)), 1)),
    "B<": ("B", paramsB((1, G(h(1, 2), 1)), G(h(1, 5), h(1, 2)), h(-1, 2))),
    "C+": ("C0", paramsC(h(5, 8))),
    "C-": ("C0", paramsC(h(-5, 8))),
}


def build(name):
    typ, d = COINS[name]
    Kf = Kfull(d["K11"], d["K12"], d["K22"], d["K13s"], d["K23s"], d["K33"])
    return typ, d, Kf, coin_from_K(Kf)


def Tmat(X, v):
    """T = (K_T+i)/(K_T-i), K_T = diag(X,-X,v,-v); X=None or v=None means infinity (kappa=0)"""
    def c(t):
        return G(1) if t is None else (G(t) + I) / (G(t) - I)
    a, b = c(X), c(v)
    return [a, a.conj(), b, b.conj()]


def apply(A, v):
    return vec(mul(A, col(v)))


def crit_data(C, X, v):
    """critical vector, its derivative vectors, the Hessian (exact); asserts simplicity and balance"""
    Td = Tmat(X, v)
    A = add(eye(4), mul(diag(Td), C), -1)
    ker = kernel(A)
    assert len(ker) == 1, "eigenvalue 1 not simple"
    u = ker[0]
    assert all(bool(x) for x in u), "no full support"
    assert u[0].n2() == u[1].n2() and u[2].n2() == u[3].n2(), "not balanced"
    return u, hess(C, Td, u)


def hess(C, Td, u):
    A = add(eye(4), mul(diag(Td), C), -1)
    n2 = dot(u, u)
    ys = []
    for Z in (Z1, Z2):
        w = apply(Z, u)
        y = solve(A, [I * t for t in w])
        assert y is not None
        ov = dot(u, y) / n2
        y = [y[i] - ov * u[i] for i in range(4)]
        ys.append(y)
    Hm = [[None, None], [None, None]]
    for a, Za in enumerate((Z1, Z2)):
        for b in range(2):
            val = dot(ys[b], apply(Za, u))
            Hm[a][b] = Fr(-2) * val.re / n2.re
    assert Hm[0][1] == Hm[1][0]
    return Hm, ys
