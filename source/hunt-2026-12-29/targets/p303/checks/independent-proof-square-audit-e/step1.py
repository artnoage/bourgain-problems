"""Step 1: exact verification of the eight coins (own code, audit e)."""
from sympy import QQ_I, QQ, ring, I as SI, Rational
from sympy.polys.rings import ring
from coins import *

R, X, v = ring("X,v", QQ_I)


def g2s(z):
    return QQ_I(QQ(z.re.numerator, z.re.denominator), QQ(z.im.numerator, z.im.denominator))


def evalp(pol, X0, v0):
    s = G(0)
    for (i, j), c in pol.terms():
        s = s + G(Fr(int(c.x.numerator), int(c.x.denominator)), Fr(int(c.y.numerator), int(c.y.denominator))) * X0 ** i * v0 ** j
    return s


def polydet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    s = R(0)
    for j in range(n):
        if M[0][j] == 0:
            continue
        s += (-1) ** j * M[0][j] * polydet([r[:j] + r[j + 1:] for r in M[1:]])
    return s


def levelpoly(C):
    """det(K_T (1-C) - i (1+C)) as a polynomial in X, v"""
    KT = [X, -X, v, -v]
    M = []
    for i in range(4):
        row = []
        for j in range(4):
            d = 1 if i == j else 0
            row.append(KT[i] * g2s(G(d) - C[i][j]) - R(g2s(I * (G(d) + C[i][j]))))
        M.append(row)
    return polydet(M), M


for name in COINS:
    typ, d, Kf, C = build(name)
    U = mul(H(C), C)
    assert is_zero(add(U, eye(4), -1)), "not unitary"
    # C u1 = u1
    assert apply(C, u1) == u1
    x1, (H1, y1) = crit_data(C, None, None)
    p, q = d["K11"], d["K22"]
    x, y = d["K12"].re, d["K12"].im
    detQ = p * q - x * x
    detK1 = p * q - x * x - y * y
    # Hessian at x1 against (2.3)
    assert H1 == [[-p / 2, -x / 2], [-x / 2, -q / 2]]
    if typ == "C0":
        u2, (H2, y2) = crit_data(C, None, d["v0"])
    else:
        u2, (H2, y2) = crit_data(C, d["X0"], d["v0"])
    dH1 = H1[0][0] * H1[1][1] - H1[0][1] ** 2
    dH2 = H2[0][0] * H2[1][1] - H2[0][1] ** 2
    print("=====", name, typ)
    print(" p,q,x,y =", p, q, x, y, " detK' =", detK1, " detQ =", detQ, " K33 =", d["K33"])
    print(" H1 =", H1, "det", dH1)
    print(" H2 =", H2, "det", dH2)
    t = lambda Hm, dd: "saddle" if dd < 0 else ("min" if Hm[0][0] > 0 else "max")
    print(" types:", t(H1, dH1), t(H2, dH2))
    assert dH1 != 0 and dH2 != 0
    # class conditions
    if typ == "A":
        assert detK1 != 0 and detQ != 0 and p * q != 0
        cls = ("SS+" if p * q > 0 else "SS-") if detQ < 0 else ("EE+" if detK1 > 0 else "EE-")
        assert cls == name
        # K = B^* K' B + Sigma(r0) holds by construction; verify det calK(r0) has a double zero through P below
    elif typ == "B":
        assert detK1 == 0 and y != 0
        mu2 = 2 * d["m"].n2()
        lk = d["lam"] * d["K33"]
        print("  lambda K33 =", lk, " |mu|^2 =", mu2)
        assert lk != mu2
        assert ("B>" if lk > mu2 else "B<") == name
    else:
        assert q == 0 and x != 0 and p != 0
        # c' = K33 det K' - k^* adj(K') k - p m1^2/x^2 - 2 m1 m2/x ,  k = sqrt2 (K13s,K23s)
        k1, k2 = d["K13s"], d["K23s"]
        adj = [[G(q), -d["K12"]], [-d["K12"].conj(), G(p)]]
        ak = [adj[0][0] * k1 + adj[0][1] * k2, adj[1][0] * k1 + adj[1][1] * k2]
        kak = 2 * (k1.conj() * ak[0] + k2.conj() * ak[1])
        assert kak.im == 0
        m1s, m2s = ak[0].re, ak[1].re  # m = sqrt2 * (m1s,m2s)
        cp = d["K33"] * detK1 - kak.re - p * 2 * m1s ** 2 / x ** 2 - 2 * 2 * m1s * m2s / x
        v0 = 2 * m1s / x        # m1/(a^ x) = sqrt2 * sqrt2 m1s / x
        print("  c' =", cp, " p c' =", p * cp, " v0 =", v0)
        assert cp == d["cp"] and v0 == d["v0"]
        assert ("C+" if p * cp > 0 else "C-") == name
    # level polynomial
    L, YM = levelpoly(C)
    lc = 16 / g2s(det(add(Kf, scal(I, Pp))[:3] and add(add(Kf, scal(I, Pp)), P1)))
    P = L * (1 / lc)
    # P should be real: coefficients
    cf = {m: c for m, c in P.terms()}
    assert all(c.y == 0 for c in cf.values()), "P not real"
    deg = max(sum(m) for m in cf)
    print("  P(X,v) = det calK :", P)
    assert deg <= 2
    PX, Pv = P.diff(X), P.diff(v)
    ev = lambda pol, X0, v0: evalp(pol, G(X0), G(v0))
    if typ != "C0":
        a = [ev(pol, d["X0"], d["v0"]) for pol in (P, PX, Pv)]
        assert all(c == 0 for c in a)
        # unique zero of the gradient
        hh = PX.diff(X) * Pv.diff(v) - PX.diff(v) * Pv.diff(X)
        assert hh != 0
        print("  gradient system is linear with determinant", hh, "-> unique singular point (X0,v0); p q != 0 -> none with kappa_1=0 or kappa_2=0")
        # at the singular point the eigenvalue is simple: verified in crit_data
    else:
        # centre of the conic and the value there
        PXX, PXv, Pvv = PX.diff(X), PX.diff(v), Pv.diff(v)
        dd = PXX * Pvv - PXv ** 2
        assert dd != 0
        # solve linear system
        z = R.zero_monom
        c = lambda pol: pol.coeff(1)
        a11, a12, a22, b1, b2 = [QQ_I.convert(c(t)) for t in (PXX, PXv, Pvv, PX, Pv)]
        D = a11 * a22 - a12 ** 2
        X_c = (-b1 * a22 + b2 * a12) / D
        v_c = (-b2 * a11 + b1 * a12) / D
        val = evalp(P, G(Fr(int(X_c.x.numerator), int(X_c.x.denominator)), Fr(int(X_c.y.numerator), int(X_c.y.denominator))),
                    G(Fr(int(v_c.x.numerator), int(v_c.x.denominator)), Fr(int(v_c.y.numerator), int(v_c.y.denominator))))
        print("  centre of conic", X_c, v_c, " value c' =", val)
        assert val != 0
        # on kappa_1=0: eigenvalue 1 for all kappa_2; balance only at v0
        for vv in (Fr(0), Fr(1), Fr(-3), Fr(7, 5)):
            Td = Tmat(None, vv)
            A = add(eye(4), mul(diag(Td), C), -1)
            ker = kernel(A)
            assert len(ker) == 1
            uu = ker[0]
            assert uu[0].n2() != uu[1].n2() and uu[2].n2() == uu[3].n2()
        print("  kappa_1=0: x != 0 -> only v0 balanced; kappa_2=0: excluded by p != 0")
    print("  u2 =", u2, "|u2|^2 =", dot(u2, u2))
print("ALL EXACT CHECKS PASSED")
