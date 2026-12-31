"""Taylor coefficients of a_j(s,t) at (0,0) from period integrals (own, independent of the local formulas of the text).
a_j(s,t) = -(1/2 pi i) oint_{|k2-k_j|=r} Psi^{branch}(k2; s, C(t)) dk2/2pi ,
Psi^{branch} = residue in w of (1-e^{is}D C)^{-1}/w at the root which is inside |w|<1 for real k2>k_j, continued along the circle."""
import sys
from flint import acb, arb, acb_mat, ctx
from m0 import exact_data, amat, A2, M0_ball
from num_M import adjugate
from coins import *

ctx.prec = 400
PI = arb.pi()
J = acb(0, 1)


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def midm(M):
    return acb_mat([[mid(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])


def quad(C, k2, s):
    """coefficients c0,c1,c2 of det(diag(1,w,1,1)(1-e^{is}D C)) in w and the evaluation function"""
    z = (J * s).exp()
    e2 = (J * k2).exp()
    e2i = 1 / e2

    def Aw(w):
        r = []
        dg = [w, None, e2, e2i]
        for i in range(4):
            if i == 1:
                r.append([(w if j == 1 else 0) - z * C[1, j] for j in range(4)])
            else:
                r.append([(1 if i == j else 0) - z * dg[i] * C[i, j] for j in range(4)])
        return acb_mat(r)
    d0, d1, dm = Aw(acb(0)).det(), Aw(acb(1)).det(), Aw(acb(-1)).det()
    return d0, (d1 - dm) / 2, (d1 + dm) / 2 - d0, Aw


def roots2(c0, c1, c2):
    disc = (c1 * c1 - 4 * c0 * c2).sqrt()
    r1, r2 = -c1 + disc, -c1 - disc
    if abs(complex(r1)) < abs(complex(r2)):
        r1, r2 = r2, r1
    return mid(r1 / (2 * c2)), mid(2 * c0 / r1)


def res_at(C, k2, s, w, q):
    c0, c1, c2, Aw = q
    ad = adjugate(Aw(w))
    dd = 2 * c2 * w + c1
    f = 1 / (w * dd)
    return midm(acb_mat([[ad[i, j] * (w if j == 1 else 1) * f for j in range(4)] for i in range(4)]))


class Periods:
    def __init__(self, Ct, kj, r=0.15, N=96):
        """Ct: function t -> acb_mat 4x4 ; kj: arb, position of the critical point"""
        self.Ct, self.kj, self.r, self.N = Ct, kj, arb(str(r)), N
        C0 = Ct(acb(0))
        self.pts = [acb(kj) + self.r * (J * 2 * PI * m / N).exp() for m in range(N)]
        # reference branch at s=t=0: choose at m=0 with s = i*small, then continuation with many substeps
        sm = acb(0, arb("1e-6"))
        q = quad(C0, self.pts[0], sm)
        wb, ws = roots2(*q[:3])
        assert abs(complex(ws)) < 1 < abs(complex(wb))
        cur = ws
        self.ref = []
        sub = 8
        for m in range(N * sub):
            k2 = acb(kj) + self.r * (J * 2 * PI * m / (N * sub)).exp()
            q = quad(C0, k2, acb(0))
            a, b = roots2(*q[:3])
            da, db = abs(complex(a - cur)), abs(complex(b - cur))
            new, other = (a, b) if da < db else (b, a)
            assert min(da, db) < 0.35 * max(da, db), "branch tracking unsafe"
            cur = new
            if m % sub == 0:
                self.ref.append(cur)
        # closing
        q = quad(C0, self.pts[0], acb(0))
        a, b = roots2(*q[:3])
        assert abs(complex(self.ref[0] - cur)) < 0.3 * abs(complex(a - b)) * 3

    def a(self, s, t):
        C = self.Ct(t)
        S = acb_mat(4, 4)
        for k2, ref in zip(self.pts, self.ref):
            q = quad(C, k2, s)
            a, b = roots2(*q[:3])
            w = a if abs(complex(a - ref)) < abs(complex(b - ref)) else b
            # dk2 = i (k2-kj) dphi ; -(1/2 pi i) * (1/2 pi) * i (k2-kj) * (2 pi/N) = -(k2-kj)/(2 pi N)
            S += res_at(C, k2, s, w, q) * (-(k2 - acb(self.kj)) / (2 * PI * self.N))
        return midm(S)

    def taylor(self, rho=1e-3, n=6, deg=2):
        """coefficients [s^i t^k] a, i+k<=deg, by Cauchy sums on |s|=|t|=rho"""
        rho = arb(str(rho))
        w = [(J * 2 * PI * m / n).exp() for m in range(n)]
        out = {(i, k): acb_mat(4, 4) for i in range(deg + 1) for k in range(deg + 1 - i)}
        for a in range(n):
            for b in range(n):
                M = self.a(rho * w[a], rho * w[b])
                for (i, k) in out:
                    out[(i, k)] += M * (w[(-a * i) % n] * w[(-b * k) % n] / (rho ** (i + k)) / (n * n))
        return {k: midm(v) for k, v in out.items()}


def coin_curve(name):
    """C(t) in balls: Case II: K - t |u2|^2/8 b b^* ; Case I: constant in t (enough for alpha_j)"""
    typ, d, Kf, C = build(name)
    if typ != "C0":
        Cb = midm(amat(C))
        return lambda t: Cb
    E = exact_data(name)
    n2 = dot(E["u2"], E["u2"])
    b = [G(0), G(0), G(1), G(-1)]
    dK = scal(-n2 / 8, outer(b, b))
    Kb, dKb = amat(Kf), amat(dK)
    Pb, P1b = amat(Pp), amat(P1)

    def f(t):
        Kt = Kb + dKb * t
        A = Kt - Pb * J + P1b
        B = Kt + Pb * J + P1b
        return midm(A * B.inv())
    return f


if __name__ == "__main__":
    pass
