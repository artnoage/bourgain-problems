"""Direct numerical integration of M(s) = int (1-e^{is}D(k)C)^{-1} dk for s = i sigma (audit e).
Inner integral by residues in w=e^{i k_1} at finite s (validated against the plain trapezoidal rule), outer one by tanh-sinh."""
import sys
from flint import acb, arb, acb_mat, ctx
import m0
from m0 import exact_data, M0_ball, amat, A2
from coins import COINS

ctx.prec = 260
PI = arb.pi()


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def midm(M):
    return acb_mat([[mid(M[i, j]) for j in range(4)] for i in range(4)])


def adjugate(M):
    e = [[M[i, j] for j in range(4)] for i in range(4)]

    def d3(r, c):
        a, b, d = r
        x, y, z = c
        return (e[a][x] * (e[b][y] * e[d][z] - e[b][z] * e[d][y]) - e[a][y] * (e[b][x] * e[d][z] - e[b][z] * e[d][x])
                + e[a][z] * (e[b][x] * e[d][y] - e[b][y] * e[d][x]))
    out = [[None] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            r = [k for k in range(4) if k != i]
            c = [k for k in range(4) if k != j]
            out[j][i] = (-1) ** (i + j) * d3(r, c)
    return acb_mat(out)


class Walk:
    def __init__(self, Cexact):
        self.C = midm(amat(Cexact))

    def A(self, w, wi, e2, s):
        """1 - e^{is} diag(w,wi,e2,1/e2) C"""
        z = (acb(0, 1) * s).exp()
        dg = [w, wi, e2, 1 / e2]
        return acb_mat([[(1 if i == j else 0) - z * dg[i] * self.C[i, j] for j in range(4)] for i in range(4)])

    def psi(self, k2, s):
        """(1/2pi) int (1-e^{is}D C)^{-1} dk_1, by residues"""
        z = (acb(0, 1) * s).exp()
        e2 = (acb(0, 1) * k2).exp()
        C = self.C

        def Aw(w):  # diag(1,w,1,1) * A : polynomial in w
            r = []
            dg = [w, None, e2, 1 / e2]
            for i in range(4):
                if i == 1:
                    r.append([(w if j == 1 else 0) - z * C[1, j] for j in range(4)])
                else:
                    r.append([(1 if i == j else 0) - z * dg[i] * C[i, j] for j in range(4)])
            return acb_mat(r)
        # det Aw(w) = quadratic in w
        d0, d1, dm = Aw(acb(0)).det(), Aw(acb(1)).det(), Aw(acb(-1)).det()
        c0 = d0
        c2 = (d1 + dm) / 2 - d0
        c1 = (d1 - dm) / 2
        disc = (c1 * c1 - 4 * c0 * c2).sqrt()
        # stable roots
        r1 = (-c1 + disc)
        r2 = (-c1 - disc)
        if abs(complex(r1)) < abs(complex(r2)):
            r1, r2 = r2, r1
        # big: r1/(2c2), small: 2 c0/r1
        wbig = r1 / (2 * c2) if abs(complex(c2)) > 1e-60 else None
        wsm = 2 * c0 / r1
        assert abs(wsm).mid() < 1, "no root inside"
        if wbig is not None:
            assert abs(wbig).mid() > 1
        w = mid(wsm)
        # A = diag(1,1/w,1,1) Aw, A^{-1} = Aw^{-1} diag(1,w,1,1)
        # residue of A^{-1}/w at w_in : adj(Aw)(w_in) diag(1,w_in,1,1) /( w_in * d/dw det Aw )
        Am = Aw(w)
        dd = 2 * c2 * w + c1
        adj = adjugate(Am)
        R1 = acb_mat([[adj[i, j] * (w if j == 1 else 1) / (w * dd) for j in range(4)] for i in range(4)])
        inv0 = Aw(acb(0)).inv()
        R0 = acb_mat([[inv0[i, j] * (0 if j == 1 else 1) for j in range(4)] for i in range(4)])
        return midm(R0 + R1)

    def trap(self, k2, s, n):
        S = acb_mat(4, 4)
        e2 = (acb(0, 1) * k2).exp()
        for m in range(n):
            w = (acb(0, 2 * m) * PI / n).exp()
            S += self.A(w, 1 / w, e2, s).inv()
        return S * (acb(1) / n)

    def M(self, s, k2s, n=8, rng=None):
        """outer integral over k_2 on the circle, split at k_2 = 0 and k2s; tanh-sinh with steps 1/n"""
        two = 2 * PI
        S = acb_mat(4, 4)
        segs = [(arb(0), k2s), (k2s, two)]
        h = arb(1) / n
        tmax = 5.0
        N = int(tmax * n)
        for a, b in segs:
            L = b - a
            for m in range(-N, N + 1):
                t = h * m
                u = PI / 2 * t.sinh()
                # x = L * 1/(1+exp(-2u)) measured from a ; from b: L/(1+exp(2u))
                fa = 1 / (1 + (-2 * u).exp())
                wgt = h * PI / 2 * t.cosh() / (u.cosh() ** 2) / 2 * L
                if wgt < arb(10) ** (-60):
                    continue
                # keep relative accuracy near both end points
                if m <= 0:
                    x = a + L * fa
                else:
                    x = b - L / (1 + (2 * u).exp())
                S += self.psi(acb(x.mid()), s) * acb(wgt)
                S = midm(S)
        return S * (1 / acb(two))


def maxabs(D):
    return max(abs(complex(D[i, j])) for i in range(4) for j in range(4))


def run(name, sigs=(1e-6, 1e-9, 1e-12, 1e-15), n=80):
    E = exact_data(name)
    W = Walk(E["C"])
    M0 = M0_ball(E)
    a12 = (amat(E["rho1"]) + amat(E["rho2"])) * (-1 / acb(PI))
    v0 = E["d"]["v0"]
    k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()      # cot(k2/2)=v0
    # validation of the inner integral
    s = acb(0, arb("0.2"))
    print("=====", name, " inner integral residue vs trapezoid:", maxabs(W.psi(acb(arb("1.3")), s) - W.trap(acb(arb("1.3")), s, 400)))
    for sg in sigs:
        s = acb(0, arb(str(sg)))
        D = []
        for nn in (n, 2 * n):
            M = W.M(s, k2s, nn)
            D.append(M - a12 * s.log())
        print("   sigma=%g  |M - (a1+a2)log s - M_0| = %.3e   (quadrature difference %.1e)" % (sg, maxabs(D[1] - M0), maxabs(D[1] - D[0])))
        sys.stdout.flush()


if __name__ == "__main__":
    names = sys.argv[1:] or list(COINS)
    for nm in names:
        run(nm)
