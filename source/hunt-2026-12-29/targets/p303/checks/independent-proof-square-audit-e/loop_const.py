"""Numerical test of the constants of Part 6 that enter F_4, F_5 (audit e):
 (6.15) g, (6.16) K in Case I; (6.17) b_2, (6.19) K in Case II, by direct evaluation of Delta(t,L) of (6.5) with
 M = M_0 + s M_s + t M_t + l_1 a_1(s,t) + l_2 a_2(s,t); a_j = true second order Taylor polynomials of the actual coin family (period integrals),
 M_s, M_t random (the claims say that they do not matter at leading order)."""
import sys, random
from periods import *
from own_F import compute, adjm, swap2
from table import full_table, WORD
from looptest import ts_nodes, maxabs
from coins import *
import case2_b as c2


def curveI(name):
    """Case I: K(t) = K + t Kdot, Kdot = -2|u2|^2 e e^*/|e|^4, e=(1-C)u2 : omega_1=0, omega_2 = t+O(t^2)"""
    typ, d, Kf, C = build(name)
    E = exact_data(name)
    u2 = E["u2"]
    e = apply(add(eye(4), C, -1), u2)
    ne = dot(e, e)
    dK = scal(-2 * dot(u2, u2) / (ne * ne), outer(e, e))
    Kb, dKb, Pb, P1b = amat(Kf), amat(dK), amat(Pp), amat(P1)

    def f(t):
        Kt = Kb + dKb * t
        return midm((Kt - Pb * J + P1b) * (Kt + Pb * J + P1b).inv())
    return f


def test(name, T):
    o = compute(name, T)
    E = o["E"]
    typ = E["typ"]
    v0 = E["d"]["v0"]
    k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()
    Ct = curveI(name) if typ != "C0" else coin_curve(name)
    Tay = []
    for kj in (arb(0), k2s):
        P = Periods(Ct, kj, r=0.12, N=90)
        Tay.append(P.taylor(rho=1e-7, n=6, deg=2))
    # note: in Case I the parameter of the curve satisfies omega_2 = t + O(t^2); a_2 is divided by (s-omega_2(t)); to have omega_2=t exactly
    # to second order, reparametrise: a_2(t,t)F has to vanish to second order -> second order defect only changes a_2 at relative O(t)
    V, Fb, M0 = o["V"], o["Fb"], o["M0"]
    gramF = adjm(Fb) * Fb
    Vt = V * (adjm(V) * V).inv()
    d1, d2 = o["d"]
    # u_2(t): du_2^* F from a_2^(1)(1,1)F = d_2 u_2 du_2^*F
    X = (Tay[1][(1, 0)] + Tay[1][(0, 1)]) * Fb
    row = adjm(Vt) * X * (1 / d2)
    F1 = Vt * row * acb(-1)
    dV = Fb * gramF.inv() * adjm(row)               # P_F du_2 (column 2) : F^* du_2 = (du_2^*F)^*
    # row is 2x2 with rows (0, du2^*F); adjm(row): columns -> second column = F^*du2
    random.seed(1)
    rnd = lambda: acb(arb(str(round(random.uniform(-1, 1), 6))), arb(str(round(random.uniform(-1, 1), 6))))
    Ms = acb_mat([[rnd() for _ in range(4)] for _ in range(4)])
    Mt = acb_mat([[rnd() for _ in range(4)] for _ in range(4)])
    nodes = ts_nodes(12)

    def Delta(t, L):
        S = acb_mat(4, 4)
        Vb = V + dV * acb(t)
        FF = Fb + F1 * acb(t)
        Tm = acb_mat([[Vb[i, 0], Vb[i, 1], 0, 0] for i in range(4)])
        MF = (M0 + Mt * acb(t)) * FF
        for i in range(4):
            for c in range(2):
                Tm[i, 2 + c] = MF[i, c]
        for lx, ly, w in nodes:
            s = t * lx.exp()
            a = []
            for D in Tay:
                A = acb_mat(4, 4)
                for (i, k), c in D.items():
                    A += c * acb(s ** i * t ** k)
                a.append(midm(A))
            Mr = M0 + Ms * acb(s) + Mt * acb(t)
            MrH, aH = adjm(Mr), [adjm(x) for x in a]
            A0, B0 = L + acb(lx), L + acb(ly)
            loc = acb_mat(4, 4)
            for sg, nA, nB, na, nb in WORD:
                l1, l2 = A0 + 2 * PI * J * nA, B0 + 2 * PI * J * nB + J * PI
                m1, m2 = A0 + 2 * PI * J * na, B0 + 2 * PI * J * nb - J * PI
                N = (Mr + a[0] * l1 + a[1] * l2).inv()
                NH = (MrH + aH[0] * m1 + aH[1] * m2).inv()
                loc += NH * N * acb(sg)
            S = midm(S + loc * acb(w))
        S = S * acb(t / (2 * PI))
        return adjm(Tm) * S * Tm
    blk = lambda D, r, c: acb_mat([[D[i, j] for j in c] for i in r])
    x, f = (0, 1), (2, 3)
    print("=====", name, typ)
    if typ != "C0":
        for Lr, t in ((-1e3, "1e-12"), (-1e4, "1e-14"), (-1e5, "1e-16")):
            L = acb(int(Lr))
            D = Delta(arb(t), L)
            g = blk(D, x, f) * (L * L / (acb(arb(t)) ** 2) / (-2 * PI * J))
            print("   L=%g: |L^2 Delta_xf/(-2 pi i t^2) - g| = %.2e   (|g| = %.3g)" % (Lr, maxabs(g - o["g"]), maxabs(o["g"])))
        # (6.16): Delta_ff = 2 pi i t^3 K'(tL)
        for t, lam in (("1e-5", "-0.05"), ("1e-6", "-0.05"), ("1e-7", "-0.05")):
            tt = arb(t)
            L = acb(arb(lam) / tt)
            D = Delta(tt, L)
            A = blk(D, f, f) * (1 / (2 * PI * J * acb(tt) ** 3))
            la = acb(arb(lam))
            B = acb_mat(2, 2)
            for k in range(4):
                B += o["K"][k] * (acb(k + 1) * la ** k)
            print("   t=%s, tL=%s: |Delta_ff/(2 pi i t^3) - (K_1+2K_2 l+3K_3 l^2+4K_4 l^3)| = %.2e  (|K_1| = %.3g, |2 K_2 l| = %.2g, 4th term %.2g)" % (
                t, lam, maxabs(A - B), maxabs(o["K"][0]), maxabs(o["K"][1]) * 2 * 0.05, maxabs(o["K"][3]) * 4 * 0.05 ** 3))
    else:
        for Lr, t in ((-1e3, "1e-14"), (-1e4, "1e-16"), (-1e5, "1e-18")):
            L = acb(int(Lr))
            D = Delta(arb(t), L)
            b = blk(D, x, f) * (L ** 3 / (acb(arb(t)) ** 2) / (-4 * PI * J))
            print("   L=%g: |L^3 Delta_xf/(-4 pi i t^2) - b_2| = %.2e   (|b_2| = %.3g)" % (Lr, maxabs(b - o["b2"]), maxabs(o["b2"])))
        for t, lam in (("1e-3", "-0.02"), ("1e-4", "-0.02"), ("1e-5", "-0.02")):
            tt = arb(t)
            L = acb(arb(lam) / tt ** 2)
            D = Delta(tt, L)
            A = blk(D, f, f) * (1 / (2 * PI * J * acb(tt) ** 5))
            la = acb(arb(lam))
            B = acb_mat(2, 2)
            for k in range(4):
                B += o["K"][k] * (acb(k + 1) * la ** k)
            print("   t=%s, t^2L=%s: |Delta_ff/(2 pi i t^5) - (K_1+..+4K_4 l^3)| = %.2e  (|K_1| = %.3g, |2 K_2 l| = %.2g, 4th term %.2g)" % (
                t, lam, maxabs(A - B), maxabs(o["K"][0]), maxabs(o["K"][1]) * 2 * 0.02, maxabs(o["K"][3]) * 4 * 0.02 ** 3))
    sys.stdout.flush()


if __name__ == "__main__":
    T = full_table()
    for nm in (sys.argv[1:] or list(COINS)):
        test(nm, T)
