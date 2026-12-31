"""Own derivation of pi*M_0 for the pair coins (audit e): exact partial fractions of Psi_0/(1+v^2), evaluation in balls.
(1-TC)^{-1} = Y^{-1}(K_T-i), Y = K_T(1-C)-i(1+C), K_T=diag(X,-X,v,-v); no use of (4.1), (4.2).
kappa_1-integral: residues in Im X<0 (|w|<1) of G/(pi(1+X^2)):
   Psi_0(v) = G(-i,v) - 2i Num(X_in,v)/((1+X_in^2) d_X det Y(X_in,v)),  Num = adj(Y)(K_T-i)
"""
from flint import acb, arb, acb_mat, ctx
from coins import *
from gq import *

ctx.prec = 300


# ---------- univariate polynomials over Q(i): lists, lowest degree first
def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else G(0)) + (b[i] if i < len(b) else G(0)) for i in range(n)])


def ptrim(a):
    while a and not a[-1]:
        a = a[:-1]
    return a


def pmul(a, b):
    if not a or not b:
        return []
    r = [G(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = r[i + j] + x * y
    return ptrim(r)


def pscal(s, a):
    return ptrim([G.c(s) * x for x in a])


def pev(a, t):
    s = G(0)
    for c in reversed(a):
        s = s * t + c
    return s


def pder(a):
    return ptrim([i * a[i] for i in range(1, len(a))])


def pmdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    s = []
    for j in range(n):
        if not M[0][j]:
            continue
        m = [r[:j] + r[j + 1:] for r in M[1:]]
        s = padd(s, pscal((-1) ** j, pmul(M[0][j], pmdet(m))))
    return s


def padj(M):
    n = len(M)
    A = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            m = [r[:j] + r[j + 1:] for k, r in enumerate(M) if k != i]
            A[j][i] = pscal((-1) ** (i + j), pmdet(m))
    return A


def Ypol(C, Xp, vp):
    """Y with K_T entries polynomials in t"""
    KT = [Xp, pscal(-1, Xp), vp, pscal(-1, vp)]
    Y = []
    for i in range(4):
        row = []
        for j in range(4):
            d = G(1 if i == j else 0)
            row.append(padd(pscal(d - C[i][j], KT[i]), [(-I) * (d + C[i][j])]))
        Y.append(row)
    return Y, KT


def numden(C, Xp, vp):
    """Num = adj(Y)(K_T-i) and det Y as polynomials in t"""
    Y, KT = Ypol(C, Xp, vp)
    A = padj(Y)
    N = [[pmul(A[i][j], padd(KT[j], [-I])) for j in range(4)] for i in range(4)]
    return N, pmdet(Y)


def gsqrt(z):
    """exact square root in Q(i) (one of the two), error if there is none"""
    from math import isqrt
    def rs(f):
        if f < 0:
            return None
        a, b = isqrt(f.numerator), isqrt(f.denominator)
        return Fr(a, b) if a * a == f.numerator and b * b == f.denominator else None
    n = rs(z.n2())
    assert n is not None, "no root in Q(i)"
    a2 = (z.re + n) / 2
    a = rs(a2)
    if a is None:
        raise ValueError("no root in Q(i): %r" % z)
    if a == 0:
        b = rs(-z.re)
        return G(0, b)
    r = G(a, z.im / (2 * a))
    assert r * r == z
    return r


def roots(pol):
    pol = ptrim(pol)
    if len(pol) == 2:
        return [-pol[0] / pol[1]]
    if len(pol) == 1:
        return []
    c, b, a = pol
    s = gsqrt(b * b - 4 * a * c)
    return [(-b + s) / (2 * a), (-b - s) / (2 * a)]


class RF:
    """matrix rational function N(t)/D(t) with simple poles: list of (pole, residue matrix)"""

    def __init__(self, N, D, poles):
        self.N, self.D = N, D
        dD = pder(D)
        assert len(set(poles)) == len(poles), "poles not simple"
        assert len(poles) == len(ptrim(D)) - 1, "pole list incomplete: %d %d" % (len(poles), len(D) - 1)
        self.res = {}
        for p in poles:
            assert not pev(D, p)
            iv = pev(dD, p).inv()
            self.res[p] = [[iv * pev(N[i][j], p) for j in range(4)] for i in range(4)]

    def __call__(self, t):
        iv = pev(self.D, t).inv()
        return [[iv * pev(self.N[i][j], t) for j in range(4)] for i in range(4)]


def merge(*fs):
    out = {}
    for f in fs:
        for p, r in f.res.items():
            out[p] = add(out[p], r) if p in out else r
    return {p: r for p, r in out.items() if not is_zero(r)}


def check_pf(fs, res):
    for t in (G(Fr(7, 3)), G(Fr(-5, 11)), G(2, 3), G(Fr(1, 7), Fr(-9, 5)), G(-4, Fr(1, 3)), G(17), G(Fr(23, 5), 1)):
        L = zeros(4, 4)
        for f in fs:
            L = add(L, f(t))
        Rr = zeros(4, 4)
        for p, r in res.items():
            Rr = add(Rr, scal((t - p).inv(), r))
        assert is_zero(add(L, Rr, -1)), "partial fractions incomplete"


def dE1_sign(C, X, v):
    """sign of d_{kappa_1} E = -<u,Z_1 u>/|u|^2 at a real point of the level curve"""
    ker = kernel(add(eye(4), mul(diag(Tmat(X, v)), C), -1))
    assert len(ker) == 1
    u = ker[0]
    val = -(u[0].n2() - u[1].n2())
    assert val != 0
    return 1 if val > 0 else -1


def exact_data(name):
    typ, d, Kf, C = build(name)
    v0 = G(d["v0"])
    vp = [v0, G(1)]                      # v = v0 + t
    one_v2 = padd(pmul(vp, vp), [G(1)])
    pv = [I - v0, -I - v0]               # poles v = +-i
    # first term G(-i,v)/(1+v^2)
    N0, D0 = numden(C, [-I], vp)
    # common factors: (K_T - i) has the factor X-i.. no cancellation in general; det Y(-i,v) of degree <= 2 in t
    r0 = roots(D0)
    F0 = RF(N0, pmul(D0, one_v2), r0 + pv)
    x1u, (H1, _) = crit_data(C, None, None)
    if typ == "C0":
        x2u, (H2, _) = crit_data(C, None, d["v0"])
    else:
        x2u, (H2, _) = crit_data(C, d["X0"], d["v0"])
    out = {}
    if typ != "C0":
        X0 = G(d["X0"])
        p, q, x = d["K11"], d["K22"], d["K12"].re
        sq = gsqrt(G(x * x - p * q))
        taus = [(G(x) + sq) / q, (G(x) - sq) / q]
        F = []
        for tau in taus:
            Xp = [X0, -tau]
            N, D = numden(C, Xp, vp)
            assert not D, "line is not contained in the level curve"
            # d_X det Y on the line: differentiate with X = X0 - tau t + eps
            # det Y(X,v) = lead*(X - X0 + tau1 t)(X - X0 + tau2 t); on the line tau: lead*(tau_other - tau) t
            # lead from the X^2-coefficient of det Y
            a0, a1, a2 = [pmdet(Ypol(C, [G(k)], vp)[0]) for k in (0, 1, 2)]
            lead = padd(padd(a0, pscal(-2, a1)), a2)
            assert len(lead) == 1
            lead = lead[0] / 2
            other = taus[1] if tau == taus[0] else taus[0]
            dX = [G(0), lead * (other - tau)]
            # verify with a finite difference identity: det Y(X+1) - det Y(X-1) = 2 d_X det Y (quadratic polynomial)
            w1 = pmdet(Ypol(C, padd(Xp, [G(1)]), vp)[0])
            w2 = pmdet(Ypol(C, padd(Xp, [G(-1)]), vp)[0])
            assert padd(w1, pscal(-1, w2)) == pscal(2, dX)
            one_X2 = padd(pmul(Xp, Xp), [G(1)])
            poles = pv + [(X0 - I) / tau, (X0 + I) / tau] + [G(0)]
            F.append(RF([[pscal(-2 * I, N[i][j]) for j in range(4)] for i in range(4)],
                        pmul(pmul(one_X2, dX), one_v2), poles))
        # choice of tau_+ (t>0) and tau_- (t<0)
        if sq.im == 0:
            sg = lambda tau, t: dE1_sign(C, (X0 - tau * t).re, (v0 + t).re)
            plus = [k for k in (0, 1) if sg(taus[k], G(1)) > 0]
            minus = [k for k in (0, 1) if sg(taus[k], G(-1)) > 0]
            for tt in (Fr(1, 100), Fr(1, 3), 5, 1000):
                assert plus == [k for k in (0, 1) if sg(taus[k], G(tt)) > 0]
                assert minus == [k for k in (0, 1) if sg(taus[k], G(-tt)) > 0]
        else:
            plus = [k for k in (0, 1) if (-taus[k]).im < 0]
            minus = [k for k in (0, 1) if taus[k].im < 0]
        assert len(plus) == 1 and len(minus) == 1 and plus != minus
        fp, fm = F[plus[0]], F[minus[0]]
        out["tau"] = (taus[plus[0]], taus[minus[0]])
    else:
        # det Y = A(t) X + B(t): finite root X1 = -B/A ; the other root is X = infinity (kappa_1=0)
        b0 = pmdet(Ypol(C, [G(0)], vp)[0])
        b1 = pmdet(Ypol(C, [G(1)], vp)[0])
        b2 = pmdet(Ypol(C, [G(2)], vp)[0])
        assert not padd(padd(b0, pscal(-2, b1)), b2)
        A, B = padd(b1, pscal(-1, b0)), b0
        assert len(A) == 2 and not A[0]     # A = const * t
        a = A[1]
        # Num(X,v) is a polynomial of degree <= 3+1 in X; homogenise: X1 = -B/(a t)
        # Num(X1,v) by interpolation in X
        deg = 4
        Ns = [numden(C, [G(k)], vp)[0] for k in range(deg + 2)]
        # Newton interpolation -> coefficients in X
        coef = [[None] * 4 for _ in range(4)]
        import itertools
        from fractions import Fraction
        # Vandermonde inverse for nodes 0..deg
        V = [[G(k) ** j for j in range(deg + 1)] for k in range(deg + 1)]
        Vi = inv(V)
        for i in range(4):
            for j in range(4):
                cs = []
                for m in range(deg + 1):
                    s = []
                    for k in range(deg + 1):
                        s = padd(s, pscal(Vi[m][k], Ns[k][i][j]))
                    cs.append(s)
                chk = []
                for m in range(deg + 1):
                    chk = padd(chk, pscal(G(deg + 1) ** m, cs[m]))
                assert chk == Ns[deg + 1][i][j]
                coef[i][j] = cs
        while all(not coef[i][j][-1] for i in range(4) for j in range(4)):
            for i in range(4):
                for j in range(4):
                    coef[i][j] = coef[i][j][:-1]
        dg = len(coef[0][0]) - 1
        at = [G(0), a]
        mB = pscal(-1, B)
        pw = lambda pol, n: [G(1)] if n == 0 else pmul(pol, pw(pol, n - 1))
        # Num(X1) = sum c_m (-B)^m (a t)^(dg-m) / (a t)^dg ; 1+X1^2 = ((a t)^2 + B^2)/(a t)^2 ; d_X det Y = a t
        num = [[None] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(4):
                s = []
                for m, c in enumerate(coef[i][j]):
                    s = padd(s, pmul(c, pmul(pw(mB, m), pw(at, dg - m))))
                num[i][j] = pscal(-2 * I, s)
        # value = num (a t)^2 / ((a t)^dg (a t) ((a t)^2+B^2)(1+v^2)) = num / ((a t)^(dg-1) ((at)^2+B^2)(1+v^2))
        den = pmul(pmul(padd(pmul(at, at), pmul(B, B)), one_v2), pw(at, max(dg - 1, 0)))
        # cancel common powers of t
        while not den[0] and all((not e) or (not e[0]) for r in num for e in r) and den[1:]:
            if len([1 for c in den[:2] if not c]) == 0:
                break
            den = den[1:]
            num = [[e[1:] for e in r] for r in num]
        # poles: X1 = +-i  <=>  B +- i a t = 0
        polesX = roots(padd(B, pscal(I, at))) + roots(padd(B, pscal(-I, at)))
        zero = [G(0)] if not den[0] else []
        out["degX"] = dg
        # possible common factors (e.g. v=+-i) are treated by checking the degree count
        Ffin = RF(num, den, zero + pv + polesX)
        # the root X = infinity: limit u(v) u(v)^* /(delta_* t)
        # own derivation: residue at kappa_1=0: u u^*/(|u|^2 d_1E), d_1E = (|u_W|^2-|u_E|^2)/|u|^2
        ux = x2u
        # normalise (1-C)u2 = 2i b
        w = apply(add(eye(4), C, -1), ux)
        assert w[0] == 0 and w[1] == 0 and w[2] == -w[3]
        s = 2 * I / w[2]
        u2 = [s * z for z in ux]
        dl = 2 * (u2[1].re - u2[0].re)
        # check u(v)=u2+t u1 is the eigenvector on kappa_1=0
        for tt in (Fr(1), Fr(-2, 3), Fr(9, 4)):
            uv = [z + tt for z in u2]
            assert mul(add(eye(4), mul(diag(Tmat(None, d["v0"] + tt)), C), -1), col(uv)) == zeros(4, 1)
            assert uv[1].n2() - uv[0].n2() == dl * tt
        Ninf = [[pmul([u2[i], G(1)], [u2[j].conj(), G(1)]) for j in range(4)] for i in range(4)]
        Finf = RF(Ninf, pmul([G(0), G(dl)], one_v2), [G(0)] + pv)
        # independent check that the sum of both residues is what the kappa_1-integral gives: done numerically elsewhere
        if dl > 0:
            fp, fm = Finf, Ffin
        else:
            fp, fm = Ffin, Finf
        # check: finite root selected for the other sign of t
        for tt in (Fr(1, 50), Fr(1), Fr(40)):
            for sg in (1, -1):
                t = G(sg * tt)
                X1 = -pev(B, t) / (a * t)
                assert X1.im == 0
                s1 = dE1_sign(C, X1.re, d["v0"] + sg * tt)
                sel_inf = dl * sg > 0
                assert (s1 > 0) == (not sel_inf)
        out["delta"] = dl
        out["u2n"] = u2
        x2u = u2
    Rp, Rm = merge(F0, fp), merge(F0, fm)
    check_pf([F0, fp], Rp)
    check_pf([F0, fm], Rm)
    z = G(0)
    rp, rm = Rp.pop(z), Rm.pop(z)
    assert is_zero(add(rp, rm)), "rho_+ + rho_- != 0"
    s_p, s_m = zeros(4, 4), zeros(4, 4)
    for r in Rp.values():
        s_p = add(s_p, r)
    for r in Rm.values():
        s_m = add(s_m, r)
    rho2 = rp
    rho1 = add(rp, s_p)
    assert is_zero(add(rho1, add(rm, s_m))), "rho_1 rule fails"
    for t in Rp:
        assert not (t.im == 0 and t.re >= 0), "pole on the path +"
    for t in Rm:
        assert not (t.im == 0 and t.re <= 0), "pole on the path -"
    # rho_j = - pi d_j u_j u_j^*
    dj = []
    for u, Hm, rho in ((x1u, H1, rho1), (x2u, H2, rho2)):
        dt = Hm[0][0] * Hm[1][1] - Hm[0][1] ** 2
        eps = (I if Hm[0][0] > 0 else -I) if dt > 0 else G(-1)
        sd = gsqrt(G(abs(dt))).re
        n2 = dot(u, u).re
        pid = eps / (2 * abs(sd) * n2)            # pi*d_j
        assert is_zero(add(rho, scal(pid, outer(u, u)))), "rho_j != -pi d_j u u^*"
        dj.append(pid)
    beta1 = -H1[0][0] / (2 * (H1[0][0] * H1[1][1] - H1[0][1] ** 2))
    beta2 = -(1 + d["v0"] ** 2) ** 2 * H2[0][0] / (2 * (H2[0][0] * H2[1][1] - H2[0][1] ** 2))
    out.update(typ=typ, d=d, C=C, u1=x1u, u2=x2u, H1=H1, H2=H2, Rp=Rp, Rm=Rm, rho1=rho1, rho2=rho2, pid=dj,
               beta1=beta1, beta2=beta2)
    return out


def A2(z):
    return acb(arb(z.re.numerator) / arb(z.re.denominator), arb(z.im.numerator) / arb(z.im.denominator))


def amat(M):
    return acb_mat([[A2(x) for x in r] for r in M])


def logb(b):
    pi = arb.pi()
    b = Fr(b)
    l = (arb(abs(b).numerator) / arb(abs(b).denominator)).log()
    return acb(l, -pi) if b < 0 else acb(l)


def M0_ball(E):
    pi = arb.pi()
    S = acb_mat(4, 4)
    for t, r in E["Rp"].items():
        S -= amat(r) * A2(-t).log()
    for t, r in E["Rm"].items():
        S += amat(r) * A2(t).log()
    l2 = acb(2).log() * 2
    S += amat(E["rho2"]) * (l2 - logb(E["beta2"]))
    S += amat(E["rho1"]) * (l2 - logb(E["beta1"]))
    return S * (1 / acb(pi))


if __name__ == "__main__":
    for name in COINS:
        E = exact_data(name)
        M = M0_ball(E)
        print("=====", name, "poles+:", list(E["Rp"].keys()), "poles-:", list(E["Rm"].keys()))
        print("  beta1, beta2 =", E["beta1"], E["beta2"], " pi d_j =", E["pid"], "delta" in E and E["delta"])
        for i in range(4):
            print("   ", "  ".join("%s%+si" % (M[i, j].real.str(12, radius=False), M[i, j].imag.str(12, radius=False)) for j in range(4)))
        # (0.1): 2 Re M_0 restricted ... print the largest radius
        print("   max radius:", max(float(M[i, j].real.rad()) for i in range(4) for j in range(4)))
