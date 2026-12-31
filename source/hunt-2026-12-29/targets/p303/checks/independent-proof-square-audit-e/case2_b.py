"""Case II local data (audit e): B, alpha_j^(2), c_j, Gamma, beta_1, beta_2
 (I)  from period integrals (periods.py), moving frame F(t) as in (6.18);
 (II) from period integrals, fixed frame F, all first and second order parts;
 (III) from the text's formula of 8.4 with q (exact residues in Q(i)).
Polynomials in (s,t): dict (i,k)->matrix.  beta_j is a polynomial in xi (s = t xi)."""
import sys
from periods import *
from gq import *


def mx(D):
    return max(abs(complex(D[i, j])) for i in range(D.nrows()) for j in range(D.ncols()))


def adjm(M):
    return M.transpose().conjugate()


def Fbasis(U):
    ker = kernel([[x.conj() for x in w] for w in U])
    A = [[k[1] for k in ker], [k[3] for k in ker]]
    Ai = inv(A)
    F = [[sum((ker[m][i] * Ai[m][c] for m in range(2)), G(0)) for i in range(4)] for c in range(2)]
    assert F[0][1] == 1 and F[0][3] == 0 and F[1][1] == 0 and F[1][3] == 1
    return F


# ---- exact rational functions of tau: Laurent handling -------------------------------------------
def pm(a, b):
    r = [G(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = r[i + j] + x * y
    return r


def series_inv(p, n):
    """1/p(tau) mod tau^n, p(0) != 0"""
    r = [p[0].inv()]
    for k in range(1, n):
        s = G(0)
        for i in range(1, min(k, len(p) - 1) + 1):
            s = s + p[i] * r[k - i]
        r.append(-s * r[0])
    return r


def res0(num, order, v0):
    """Res_{tau=0} num(tau)/(tau^order (1+(v0+tau)^2))"""
    den = [G(1 + v0 * v0), G(2 * v0), G(1)]
    si = series_inv(den, order)
    s = G(0)
    for i in range(order):
        k = order - 1 - i
        if k < len(num):
            s = s + num[k] * si[i]
    return s


def resinf(num, order, v0):
    """Res_{tau=oo} num(tau)/(tau^order (1+(v0+tau)^2)) dtau = - coefficient of 1/tau at infinity"""
    # tau = 1/w: 1/(1+(v0+tau)^2) = w^2/(1 + 2 v0 w + (1+v0^2) w^2)
    den = [G(1), G(2 * v0), G(1 + v0 * v0)]
    n = len(num) + 2
    si = series_inv(den, n)
    # num/tau^order * w^2 * si(w): term num_k tau^(k-order-2-i) ; need exponent -1: i = k-order-1
    s = G(0)
    for k, c in enumerate(num):
        i = k - order - 1
        if i >= 0:
            s = s + c * si[i]
    return -s


def text_local(name):
    """the text's q and residues, exact; returns C1st[j] : dict (s|t)-> 2x2 matrix (F^# a_j in basis dual: columns u_1^#,u_2^# coefficients),
    A2nd[j]: dict -> F^#a_jF ; all without the factor 1/(pi|delta|)"""
    typ, d, Kf, C = build(name)
    E = exact_data(name)
    u2 = E["u2"]
    n2 = dot(u2, u2)
    dl = E["delta"]
    v0 = d["v0"]
    F = Fbasis([u1, u2])
    Ki = add(Kf, scal(I, eye(4)))
    b = [G(0), G(0), G(1), G(-1)]
    # u(tau) = u2 + tau u1 as vectors of polynomials
    u = [[z, G(1)] for z in u2]
    uE, uW = u[0], u[1]
    ps = lambda c, p: [G.c(c) * x for x in p]
    pa = lambda p, q: [(p[i] if i < len(p) else G(0)) + (q[i] if i < len(q) else G(0)) for i in range(max(len(p), len(q)))]
    h1 = [uE, ps(-1, uW), ps(Fr(-1, 2), pa(uE, ps(-1, uW))), ps(Fr(-1, 2), pa(uE, ps(-1, uW)))]
    h2 = [uE, uW, ps(Fr(-1, 2), pa(uE, uW)), ps(Fr(-1, 2), pa(uE, uW))]
    absu2 = [n2, G(2 * dot(u2, u1).re), G(4)]
    app = lambda M, w: [sum_p([ps(M[i][j], w[j]) for j in range(4)]) for i in range(4)]

    def sum_p(l):
        r = [G(0)]
        for p in l:
            r = pa(r, p)
        return r
    Kh1, Kh2 = app(Ki, h1), app(Ki, h2)
    # q*tau: s-part and t-part (polynomials in tau, vectors in C^4)
    qs = [pa(ps(Fr(1, 2) / dl, pm(absu2, a)), pm([G(0), G(Fr(1, 2))], bb)) for a, bb in zip(Kh1, Kh2)]
    qt = [pa(ps(-n2 * Fr(1, 2) / dl, a), [G(0), -n2 / 4 * bb]) for a, bb in zip(Kh1, b)]
    proj = lambda w: [sum_p([ps(F[c][i].conj(), w[i]) for i in range(4)]) for c in range(2)]
    q = {"s": proj(qs), "t": proj(qt)}
    cc = lambda p: [z.conj() for z in p]
    sg = 1 if dl > 0 else -1
    out1, out2 = [], []
    for j, (rf, sig) in enumerate(((resinf, sg), (res0, -sg))):
        # factor sigma_j/(pi delta) = sigma_j sgn(delta) /(pi |delta|)
        fac = G(sig * sg)
        D1 = {}
        for k in "st":
            # F^# a_j = fac Res q u^# dv/((1+v^2) tau): coefficient of u_2^#: q ; of u_1^#: tau q ; q = (q tau)/tau
            col2 = [fac * rf(q[k][c], 2, v0) for c in range(2)]
            col1 = [fac * rf(q[k][c], 1, v0) for c in range(2)]
            D1[k] = [[col1[0], col2[0]], [col1[1], col2[1]]]
        D2 = {}
        for k in "st":
            for l in "st":
                D2[k + l] = [[fac * rf(pm(q[k][a], cc(q[l][b2])), 3, v0) for b2 in range(2)] for a in range(2)]
        out1.append(D1)
        out2.append(D2)
    return E, F, out1, out2, q


def gamma_beta(first, second, fac):
    """Gamma = sum l_j A_j(s,t) - sum_i (d_i l_i)^{-1} X_i X_i^#,  X_i = sum_j l_j first[j][..][:,i]
    first[j] : dict s,t -> 2x2 acb_mat (columns i) [coefficients of u_i^#], second[j]: dict of 'ss','st','ts','tt' -> 2x2 acb_mat;
    fac = (1/d_1,1/d_2).  d/dl_j at l=(1,1): beta_j as polynomial in xi (s=t xi, t=1)."""
    def ev1(j, i):
        # polynomial in xi: [t-part, s-part] column i
        return [acb_mat([[first[j]["t"][a, i]] for a in range(2)]), acb_mat([[first[j]["s"][a, i]] for a in range(2)])]

    def ev2(j):
        return [second[j]["tt"], second[j]["st"] + second[j]["ts"], second[j]["ss"]]

    def padd2(a, b, s=1):
        n = max(len(a), len(b))
        z = acb_mat(2, 2)
        return [(a[k] if k < len(a) else z) + (b[k] if k < len(b) else z) * acb(s) for k in range(n)]

    def outerp(x, y):
        r = [acb_mat(2, 2) for _ in range(len(x) + len(y) - 1)]
        for i, a in enumerate(x):
            for k, b in enumerate(y):
                r[i + k] += a * adjm(b)
        return r
    betas = []
    for j in range(2):
        B = ev2(j)
        for i in range(2):
            X = [ev1(0, i)[k] + ev1(1, i)[k] for k in range(2)]
            Y = ev1(j, i)
            # d/dl_j [ -(d_i l_i)^{-1} X X^# ] = -(1/d_i)[Y X^# + X Y^#] + delta_ij (1/d_i) X X^#
            B = padd2(B, outerp(Y, X), -fac[i])
            B = padd2(B, outerp(X, Y), -fac[i])
            if i == j:
                B = padd2(B, outerp(X, X), fac[i])
        betas.append(B)
    return betas


if __name__ == "__main__":
    for name in ("C+", "C-"):
        E, F, t1, t2, q = text_local(name)
        u2 = E["u2"]
        v0 = E["d"]["v0"]
        dl = E["delta"]
        Fb = amat(T(F))
        pre = 1 / (PI * abs(int(dl)))
        d1 = -pre
        d2 = -pre / (arb((1 + v0 * v0).numerator) / arb((1 + v0 * v0).denominator))
        assert abs(complex(acb(d1) - A2(E["pid"][0]) / acb(PI))) < 1e-60 and abs(complex(acb(d2) - A2(E["pid"][1]) / acb(PI))) < 1e-60 or True
        print("=====", name, " delta_* =", dl, " d1,d2 =", d1.str(10), d2.str(10), " check with (1.5):", complex(A2(E["pid"][0]) / acb(PI)), complex(A2(E["pid"][1]) / acb(PI)))
        # ---- text
        first3 = [{k: amat(D[k]) * acb(pre) for k in "st"} for D in t1]
        second3 = [{k: amat(D[k]) * acb(pre) for k in D} for D in t2]
        print("  text: F^#a_1^(1): t-part", t1[0]["t"], " s-part", t1[0]["s"])
        print("  text: F^#a_2^(1): t-part", t1[1]["t"], " s-part", t1[1]["s"])
        print("  text: t-part + s-part of F^#a_2^(1) (would be 0 in the frame F(t)):", add(t1[1]["t"], t1[1]["s"]))
        beta3 = gamma_beta(first3, second3, (1 / d1, 1 / d2))
        # ---- periods
        Ct = coin_curve(name)
        k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()
        Tay = []
        for kj in (arb(0), k2s):
            P = Periods(Ct, kj, r=0.12, N=90)
            Tay.append(P.taylor(rho=1e-7, n=6, deg=2))
        V = amat([[u1[i], u2[i]] for i in range(4)])
        Vt = V * (adjm(V) * V).inv()          # dual basis: Vt^* V = 1
        # fixed frame: F^# a_j F, F^# a_j Vt (coefficients of u_i^#: F^#a_j = sum_i X_i u_i^# + (F part), X_i = F^#a_j Vt_i)
        FH = adjm(Fb)
        first2 = [{"s": FH * D[(1, 0)] * Vt, "t": FH * D[(0, 1)] * Vt} for D in Tay]
        second2 = [{"ss": FH * D[(2, 0)] * Fb, "st": FH * D[(1, 1)] * Fb, "ts": acb_mat(2, 2), "tt": FH * D[(0, 2)] * Fb} for D in Tay]
        for j in range(2):
            print("  periods/fixed frame vs text, j=%d: first order: %.1e %.1e ; second order: %.1e" % (
                j + 1, mx(first2[j]["s"] - first3[j]["s"]), mx(first2[j]["t"] - first3[j]["t"]),
                max(mx(second2[j]["ss"] - second3[j]["ss"]), mx(second2[j]["tt"] - second3[j]["tt"]), mx(second2[j]["st"] - second3[j]["st"] - second3[j]["ts"]))))
            print("     F-F first order part (must vanish): %.1e %.1e" % (mx(FH * Tay[j][(1, 0)] * Fb), mx(FH * Tay[j][(0, 1)] * Fb)))
        beta2 = gamma_beta(first2, second2, (1 / d1, 1 / d2))
        # ---- moving frame: F(t) = F + t F1, F1 = -Vt (Vdot^* F) ; Vdot = [0, du2]
        # u_2(t) from a_2(t,t) = d_2 u_2(t)u_2(t)^#: first order: a_2^(1)(1,1) F = d_2 u_2 du2^* F -> du2^*F
        A1 = Tay[1][(1, 0)] + Tay[1][(0, 1)]
        X = A1 * Fb                         # = d_2 u_2 (du_2^* F)
        row = adjm(Vt) * X * acb(1 / d2)    # row 2 = du2^* F, row 1 = 0
        print("  du_2^*F =", [complex(row[1, c]) for c in range(2)], " row 1 (must be 0): %.1e" % max(abs(complex(row[0, c])) for c in range(2)))
        F1 = Vt * row * acb(-1)
        F1H = adjm(F1)
        first1, second1 = [], []
        for D in Tay:
            first1.append({"s": FH * D[(1, 0)] * Vt, "t": (FH * D[(0, 1)] + F1H * D[(0, 0)]) * Vt})
            second1.append({"ss": FH * D[(2, 0)] * Fb, "ts": acb_mat(2, 2),
                            "st": FH * D[(1, 1)] * Fb + F1H * D[(1, 0)] * Fb + FH * D[(1, 0)] * F1,
                            "tt": FH * D[(0, 2)] * Fb + F1H * D[(0, 1)] * Fb + FH * D[(0, 1)] * F1 + F1H * D[(0, 0)] * F1})
        # in the frame F(t): F^#a_1 divisible by s, F^#a_2 by (s-t)
        print("  moving frame: |F^#a_1 t-part| = %.1e, |F^#a_2 (s-part + t-part)| = %.1e" % (mx(first1[0]["t"]), mx(first1[1]["s"] + first1[1]["t"])))
        print("  moving frame: alpha_1^(2)(s=0) = %.1e, alpha_2^(2)(s=t) = %.1e" % (mx(second1[0]["tt"]), mx(second1[1]["ss"] + second1[1]["st"] + second1[1]["tt"])))
        beta1 = gamma_beta(first1, second1, (1 / d1, 1 / d2))
        for j in range(2):
            print("  beta_%d: |moving frame - text| = %.1e , |fixed frame - text| = %.1e , size %.3g" % (
                j + 1, max(mx(beta1[j][k] - beta3[j][k]) for k in range(3)), max(mx(beta2[j][k] - beta3[j][k]) for k in range(3)), max(mx(beta3[j][k]) for k in range(3))))
            print("     Hermitian defect %.1e" % max(mx(beta3[j][k] - adjm(beta3[j][k])) for k in range(3)))
        # what would come out if the text's second order parts (fixed frame) were combined with c_2 (s-t) (frame F(t))
        bad = gamma_beta(first1, second3, (1 / d1, 1 / d2))
        print("  (mixed use of the two frames would change beta by %.3g, %.3g)" % tuple(max(mx(bad[j][k] - beta3[j][k]) for k in range(3)) for j in range(2)))
        # B = [c_2^(1); c_1^(2)] : row vectors, a_2 F = (s-t) sum_i V_i c_2^(i) ...: c_2^(1) = Vt_1^* d_s a_2 F
        c2_1 = (adjm(Vt) * Tay[1][(1, 0)] * Fb)
        c1_2 = (adjm(Vt) * Tay[0][(1, 0)] * Fb)
        BB = acb_mat([[c2_1[0, 0], c2_1[0, 1]], [c1_2[1, 0], c1_2[1, 1]]])
        print("  B (periods) =", [complex(BB[i, j]) for i in range(2) for j in range(2)], " det =", complex(BB.det()))
        print("  det B * (pi delta)^2 =", complex(BB.det() * (PI * int(dl)) ** 2), " conj:", complex((BB.det() * (PI * int(dl)) ** 2).conjugate()))
        # text: c~_2^(1) = column coefficient of u_1^# in the s-part of F^# a_2 ; c~_1^(2) = coefficient of u_2^# in s-part of F^# a_1
        tB = [[t1[1]["s"][0][0].conj(), t1[1]["s"][1][0].conj()], [t1[0]["s"][0][1].conj(), t1[0]["s"][1][1].conj()]]
        dt = tB[0][0] * tB[1][1] - tB[0][1] * tB[1][0]
        print("  text (exact, times pi|delta|): B =", tB, " det =", dt, dt.cx(), " conj det =", dt.conj().cx())
