"""Frozen model integrals J_xx, J_xf, J_ff of e2e_full.py (they were compared there with R(C(t)) itself) against the loop formula (6.5),
for both sides of the wall (audit e).  The model integrands are homogeneous in (s,t), so exactly
   J_xx - t P_1(log t), J_xf - t^2 P_2(log t), J_ff - t^3 P_3(log t)  are analytic at t=0,   P_k(L+2 pi i)-P_k(L) = delta_k(L),
delta_k = (1/2pi) int_0^1 (word)(integrand) dxi.  P_k is computed from delta_k only (30 terms and Euler-Maclaurin for the tail; the expansion
delta_k ~ sum e_n L^-n is fitted at |L| = 3000...).  The constants e_n are compared with g (6.15), b_2 (6.17), K_1 (6.16) of own_F.py, and with (7.9)."""
import sys, time
from e2e_full import *
from table import WORD
ctx.prec = 400
H = acb(0, 2 * PI)


class Loop:
    def __init__(self, f, sign):
        self.f, self.sign = f, sign
        a, c = list(f.a0), [f.c1, f.c2]
        if sign < 0:
            a, c = a[::-1], c[::-1]
        self.a, self.c = a, c
        self.aH, self.cH = [midm(adjm(x)) for x in a], [midm(adjm(x)) for x in c]
        self.M0H, self.MpH, self.VH = midm(adjm(f.M0)), midm(adjm(f.Mp)), midm(adjm(f.V0))
        self.th = 0 if sign > 0 else -1

    def delta(self, L, nodes):
        f = self.f
        S = [acb_mat(2, 2) for _ in range(3)]
        for lx, ly, w in nodes:
            xi = lx.exp()
            x0, x1, x2 = acb(xi + self.th), acb(xi), acb(-(ly.exp()))
            A0, B0 = L + acb(lx), L + acb(ly)
            loc = [acb_mat(2, 2) for _ in range(3)]
            for sg, nA, nB, na, nb in WORD:
                l1, l2 = A0 + H * nA, B0 + H * nB + acb(0, PI)
                m1, m2 = A0 + H * na, B0 + H * nb - acb(0, PI)
                N = (f.M0 + self.a[0] * l1 + self.a[1] * l2).inv()
                NH = (self.M0H + self.aH[0] * m1 + self.aH[1] * m2).inv()
                gx = N * f.V0
                gf = N * (f.Mp * x0 + self.c[0] * (l1 * x1) + self.c[1] * (l2 * x2)) * acb(-1)
                gxH = self.VH * NH
                gfH = (self.MpH * x0 + self.cH[0] * (m1 * x1) + self.cH[1] * (m2 * x2)) * NH * acb(-1)
                loc[0] += gxH * gx * acb(sg)
                loc[1] += gxH * gf * acb(sg)
                loc[2] += gfH * gf * acb(sg)
            for k in range(3):
                S[k] = midm(S[k] + loc[k] * acb(w))
        return [midm(x * (1 / acb(2 * PI))) for x in S]

    def expansion(self, nodes, N=9, R=3000):
        pts = [acb(0, R) * (1 + arb(k) / 5) for k in range(N + 1)]
        vals = [self.delta(p, nodes) for p in pts]
        VM = acb_mat([[p ** (-n) for n in range(N + 1)] for p in pts])
        VI = VM.inv()
        out = []
        for k in range(3):
            e = []
            for n in range(N + 1):
                M = acb_mat(2, 2)
                for i in range(N + 1):
                    M += vals[i][k] * VI[n, i]
                e.append(midm(M))
            out.append(e)
        return out

    def tail(self, e, X, nmax=8):
        """formal solution of P(X+h)-P(X)=sum e_n X^-n (constant dropped)"""
        P = e[0] * (X / H) + e[1] * (X.log() / H)
        for n in range(2, nmax):
            P += e[n] * (X ** (1 - n) / (acb(1 - n) * H))
        def der(m):
            D = acb_mat(2, 2)
            for n in range(nmax):
                c = acb(1)
                for i in range(m):
                    c *= -(n + i)
                D += e[n] * (c * X ** (-n - m))
            return D
        P += der(0) * acb(-0.5) + der(1) * (H / 12) - der(3) * (H ** 3 / 720) + der(5) * (H ** 5 / 30240) - der(7) * (H ** 7 / 1209600)
        return midm(P)


def run(name, t0="1e-8", J=30, nn=16, nq=110):
    print("=====", name)
    f = Fam(name)
    o = f.o
    D = acb_mat([[f.V0[0, 0] / o["V"][0, 0], 0], [0, f.V0[0, 1] / o["V"][0, 1]]])
    nodes, fine = ts_nodes(nn), ts_nodes(nq)
    dl = arb("0.02")
    for sign in (1, -1):
        lp = Loop(f, sign)
        e = lp.expansion(nodes)
        print("  side t%s0" % (">" if sign > 0 else "<"))
        if f.typ != "C0":
            g = adjm(D) * o["g"]
            K1 = o["K"][0] * acb(sign)
            print("    delta_2^xf L^2/(-2 pi i) -> g : %.1e (|g|=%.3g);   delta_3^ff/(2 pi i) -> %sK_1 : %.1e (|K_1|=%.3g)" % (
                mx(e[1][2] * (-1 / H) - g), mx(g), "" if sign > 0 else "-", mx(e[2][0] * (1 / H) - K1), mx(K1)))
            print("    lower coefficients that should vanish: xx e_0..e_3 %.1e, xf e_0,e_1 %.1e" % (max(mx(e[0][n]) for n in range(4)), max(mx(e[1][n]) for n in range(2))))
        else:
            b2 = adjm(D) * o["b2"]
            print("    delta_2^xf L^3/(-4 pi i) -> b_2 : %.1e (|b_2|=%.3g)" % (mx(e[1][3] * (-1 / (2 * H)) - b2), mx(b2)))
            print("    lower coefficients that should vanish: xx e_0..e_3 %.1e, xf e_0..e_2 %.1e, ff e_0..e_2 %.1e" % (
                max(mx(e[0][n]) for n in range(4)), max(mx(e[1][n]) for n in range(3)), max(mx(e[2][n]) for n in range(3))))
        ts_, Js, Ps = [], [], []
        for j in range(6):
            t = (arb(t0) * 2 ** j).mid()
            L = acb(t.log())
            ts_.append(t)
            Js.append(f.model(t if sign > 0 else -t, dl, fine))
            P = [acb_mat(2, 2) for _ in range(3)]
            for i in range(J):
                d = lp.delta(L + H * i, nodes)
                for k in range(3):
                    P[k] -= d[k]
            for k in range(3):
                P[k] = midm(P[k] + lp.tail(e[k], L + H * J))
            Ps.append(P)
        Jc = f.model(ts_[0] if sign > 0 else -ts_[0], dl, ts_nodes(nq + 40))
        print("    quadrature check of J at the smallest t:", " ".join("%.0e" % mx(Jc[k] - Js[0][k]) for k in range(3)))
        for nm, k, n in (("xx", 0, 4), ("xf", 1, 5), ("ff", 2, 6)):
            c = nullcomb(ts_[:n], n - 1)
            obs, pre = acb_mat(2, 2), acb_mat(2, 2)
            for i in range(n):
                obs += Js[i][k] * acb(c[i])
                pre += Ps[i][k] * acb(c[i] * ts_[i] ** (k + 1))
            print("    %s, %d points, t0=%s: |J|=%.4e  |J-loop formula|=%.1e (rel. %.1e)" % (nm, n, t0, mx(obs), mx(obs - pre), mx(obs - pre) / mx(obs)))
        sys.stdout.flush()


if __name__ == "__main__":
    for nm in sys.argv[1].split(","):
        t1 = time.time()
        run(nm)
        print("   total %.0f s" % (time.time() - t1))
        sys.stdout.flush()
