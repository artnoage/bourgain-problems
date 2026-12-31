"""High precision test of the table of 8.4 (audit e).
xx-block of the singular integral with frozen coefficients (exact 2x2 problem):
   J(t) = (1/2pi) int_{-dl}^{dl} (A'^*+Dbar(m))^{-1} G_W (A'+D(l))^{-1} ds, l=(log s, log(s-t)), boundary values from Im s>0
Claims tested:  J(t) - t P_1(log t) is analytic in t near 0;  P_1 = Phi_3 L^-3+Phi_4 L^-4+Phi_5 L^-5+O(L^-6);
P_1(L+2 pi i)-P_1(L) = delta_1(L).
The matrices A', G_W, d_j are those of the actual coins (own m0.py)."""
import sys
import sympy as sp
from flint import acb, arb, acb_mat, ctx
from m0 import exact_data, M0_ball, amat, A2
from coins import COINS
from table import full_table, WORD

ctx.prec = 400
PI = arb.pi()
J1 = acb(0, 1)


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def midm(M):
    return acb_mat([[mid(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])


def adj(M):
    return M.transpose().conjugate()


def local_data(name):
    """u1,u2 as in the text's normalisation is irrelevant here; V=[u1,u2], d_j, M_0 -> A', W, G_W"""
    E = exact_data(name)
    M0 = M0_ball(E)
    V = amat([[E["u1"][i], E["u2"][i]] for i in range(4)])
    d = [A2(E["pid"][0]) / acb(PI), A2(E["pid"][1]) / acb(PI)]
    Mi = M0.inv()
    Ap = (adj(V) * Mi * V).inv()
    W = Mi * V * Ap
    GW = adj(W) * W
    return E, M0, V, d, Ap, W, GW


def inv2(M):
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    D = a * d - b * c
    return acb_mat([[d / D, -b / D], [-c / D, a / D]])


class Model:
    def __init__(self, Ap, GW, d):
        self.Ap, self.GW, self.d = midm(Ap), midm(GW), [mid(x) for x in d]
        self.ApH = midm(adj(self.Ap))
        self.dc = [x.conjugate() for x in self.d]

    def F(self, l1, l2, m1, m2):
        A, B = self.ApH, self.Ap
        left = inv2(acb_mat([[A[0, 0] + self.dc[0] * m1, A[0, 1]], [A[1, 0], A[1, 1] + self.dc[1] * m2]]))
        right = inv2(acb_mat([[B[0, 0] + self.d[0] * l1, B[0, 1]], [B[1, 0], B[1, 1] + self.d[1] * l2]]))
        return left * self.GW * right

    def delta1(self, L, nodes):
        h = 2 * PI * J1
        S = acb_mat(2, 2)
        for lx, ly, w in nodes:
            a, b = L + lx, L + ly
            for sg, nA, nB, na, nb in WORD:
                S += self.F(a + nA * h, b + nB * h + J1 * PI, a + na * h, b + nb * h - J1 * PI) * (acb(w) * sg)
            S = midm(S)
        return S * (1 / acb(2 * PI))

    def J(self, t, dl, nodes):
        """real t>0"""
        S = acb_mat(2, 2)
        lt = t.log()
        # (0,t): s=t xi : l1=log s, l2 = log(t-s)+i pi ; m = conj
        for lx, ly, w in nodes:
            l1, l2 = lt + lx, lt + ly
            S += self.F(acb(l1), acb(l2, PI), acb(l1), acb(l2, -PI)) * acb(w * t)
            S = midm(S)
        # (t,dl): s = t+(dl-t) xi
        r = dl - t
        lr = r.log()
        for lx, ly, w in nodes:
            xi = lx.exp()
            l2 = lr + lx
            l1 = (t + r * xi).log()
            S += self.F(acb(l1), acb(l2), acb(l1), acb(l2)) * acb(w * r)
            S = midm(S)
        # (-dl,0): s = -dl xi
        ld = dl.log()
        for lx, ly, w in nodes:
            xi = lx.exp()
            l1 = ld + lx
            l2 = (t + dl * xi).log()
            S += self.F(acb(l1, PI), acb(l2, PI), acb(l1, -PI), acb(l2, -PI)) * acb(w * dl)
            S = midm(S)
        return S * (1 / acb(2 * PI))


def ts_nodes(n, tmax=5.2):
    """tanh-sinh nodes on (0,1): (log xi, log(1-xi), weight)"""
    out = []
    h = arb(1) / n
    N = int(tmax * n)
    for m in range(-N, N + 1):
        t = h * m
        u = PI / 2 * t.sinh()
        lx = -(1 + (-2 * u).exp()).log()
        ly = -(1 + (2 * u).exp()).log()
        w = h * PI / 2 * t.cosh() / (u.cosh() ** 2) / 2
        if w < arb(10) ** (-110):
            continue
        out.append((lx.mid(), ly.mid(), w.mid()))
    return out


def sy2acb(z):
    z = sp.sympify(z)
    re, im = sp.re(z), sp.im(z)

    def ev(p):
        p = sp.Poly(p, sp.pi)
        s = arb(0)
        for (k,), c in p.terms():
            s += arb(int(c.p)) / arb(int(c.q)) * PI ** k
        return s
    return acb(ev(re), ev(im))


def Phi_matrices(Ap, GW, d, T=None):
    """Phi_3, Phi_4, Phi_5 from the table: expansion of (A'^*+Dbar(m))^-1 G_W (A'+D(l))^-1"""
    T = T or full_table()
    Tn = {k: [sy2acb(z) for z in v] for k, v in T.items() if any(z != 0 for z in v)}
    ApH = adj(Ap)
    dc = [x.conjugate() for x in d]

    def neumann(A, dd):
        """(D(l)+A)^{-1} = sum_n (-1)^n D^-1 (A D^-1)^n : dict exponent -> 2x2 matrix, up to 3 factors"""
        out = {}
        for n in range(0, 3):
            import itertools
            for path in itertools.product((0, 1), repeat=n + 1):
                c = acb((-1) ** n)
                for k in range(n):
                    c = c * A[path[k], path[k + 1]]
                for i in path:
                    c = c / dd[i]
                ex = (path.count(0), path.count(1))
                M = out.setdefault(ex, acb_mat(2, 2))
                M[path[0], path[-1]] += c
        return out
    R = neumann(Ap, d)
    Lf = neumann(ApH, dc)
    P = [acb_mat(2, 2) for _ in range(3)]
    for p, ML in Lf.items():
        for q, MR in R.items():
            key = (p[0], p[1], q[0], q[1])
            if key in Tn:
                X = ML * GW * MR
                for k in range(3):
                    P[k] += X * Tn[key][k]
    return P


def maxabs(D):
    return max(abs(complex(D[i, j])) for i in range(D.nrows()) for j in range(D.ncols()))


if __name__ == "__main__":
    T = full_table()
    for name in (sys.argv[1:] or ["SS+", "EE+", "C+"]):
        E, M0, V, d, Ap, W, GW = local_data(name)
        # normalisation: use unit scaling of the text later; here any
        mod = Model(Ap, GW, d)
        P3, P4, P5 = Phi_matrices(Ap, GW, d, T)
        print("=====", name)
        for nm, M in (("Phi3", P3), ("Phi4", P4), ("Phi5", P5)):
            print("  ", nm, [str(M[i, j].str(8, radius=False)) for i in range(2) for j in range(2)], "hermitian defect %.1e" % maxabs(M - adj(M)))
        g = GW[0, 1] / (3 * J1 * d[0].conjugate() * d[1])
        print("   gamma_* check:", complex(g - P3[0, 1]))
        nodes = ts_nodes(24)

        def tail(L):
            return P3 * (1 / L ** 3) + P4 * (1 / L ** 4) + P5 * (1 / L ** 5)

        # 1) asymptotics of P_1 through the difference equation: tail(L+2 pi i)-tail(L) - delta_1(L) = O(L^-7)
        for Lr in (-200, -400, -800):
            LL = acb(Lr)
            df = tail(LL + 2 * PI * J1) - tail(LL) - mod.delta1(LL, nodes)
            print("   L=%d: |P(L+2 pi i)-P(L)-delta_1(L)|*|L|^7 = %.6g ; |delta_1| L^4 = %.4g" % (Lr, maxabs(df) * abs(Lr) ** 7, maxabs(mod.delta1(LL, nodes)) * Lr ** 4))

        # 2) analyticity of J(t)-t P_1(log t)
        def P1(L, Jn):
            S = acb_mat(2, 2)
            for j in range(Jn):
                S -= mod.delta1(L + 2 * PI * J1 * j, nodes)
            return midm(S + tail(L + 2 * PI * J1 * Jn))
        dl = arb(1) / 1000000
        t0 = dl / 64
        import math
        vals, raw = [], []
        nn = 7
        fine = ts_nodes(48)
        for k in range(nn):
            t = t0 / 2 ** k
            Jt = mod.J(t, dl, fine)
            if k == 0:
                print("   quadrature check |J(48)-J(24)| = %.1e" % maxabs(Jt - mod.J(t, dl, nodes)))
            p1 = P1(acb(t.log()), 60)
            if k == 0:
                print("   P_1 with 60 and 30 terms differ by %.2e (expected ~ |2 pi 30|^-6 = %.1e * const)" % (maxabs(p1 - P1(acb(t.log()), 30)), (2 * math.pi * 30) ** -6.0))
            raw.append(Jt)
            vals.append(Jt - p1 * acb(t))

        def richardson(v):
            """remove 1,t,t^2,... successively: v(t/2)*2^k - v(t) ... ; returns the sizes of what remains of analytic remainder"""
            v = list(v)
            res = []
            # eliminate powers t^0.. t^m by differences with ratio 1/2
            for m in range(len(v) - 1):
                v = [v[i + 1] * acb(2) ** m - v[i] for i in range(len(v) - 1)]
                res.append(maxabs(v[-1]) if v else None)
            return res
        r1, r2 = richardson(vals), richardson(raw)
        print("   after elimination of 1,t,..,t^m (m=0..): with t P_1 subtracted :", ["%.1e" % z for z in r1])
        print("                                            without subtraction      :", ["%.1e" % z for z in r2])
        sys.stdout.flush()
