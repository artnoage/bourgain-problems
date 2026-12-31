"""Case II: first order variation of u_2(t) along the curve C(t) of 8.4, modulo U (exact, audit e)."""
from coins import *
from m0 import exact_data
from gq import *

bvec = [G(0), G(0), G(1), G(-1)]
for name in ("C+", "C-"):
    typ, d, Kf, C = build(name)
    E = exact_data(name)
    u2 = E["u2"]
    n2 = dot(u2, u2).re
    dl = E["delta"]
    # basis of F = U^perp, exact (not normalised)
    U = [u1, u2]
    F = kernel([[x.conj() for x in w] for w in U])
    assert len(F) == 2 and all(not dot(w, f) for w in U for f in F)
    # derivative of the coin: K' = -(|u2|^2/8) b b^*, dC = 2i (K+i)^-1 dK (K+i)^-1 on u1^perp
    dK = scal(G(-n2 / 8), outer(bvec, bvec))
    KI = add(add(Kf, scal(I, Pp)), P1)
    KIi = inv(KI)
    dC = scal(2 * I, mul(mul(mul(Pp, KIi), dK), mul(KIi, Pp)))
    # critical point x2(t): unknown (kappa1', kappa2', s'=omega'), u' ; TCu=u, T = e^{is}D(kappa)
    # first order: (1-T C) du = i(s' + k1' Z1 + k2' Z2)u + T dC u ; balance: Re<du, Z_a u>=0
    Td = diag(Tmat(None, d["v0"]))
    A = add(eye(4), mul(Td, C), -1)
    TdC = apply(mul(Td, dC), u2)
    s1 = -dot(u2, TdC) / (I * G(n2))
    print(name, " omega_2'(0) =", s1)
    base = [I * s1 * u2[i] + TdC[i] for i in range(4)]
    w0 = solve(A, base)
    ys = [solve(A, [I * z for z in apply(Z, u2)]) for Z in (Z1, Z2)]
    # du = w0 + k1 y1 + k2 y2 (+ c u2) ; conditions Re<du,Z_a u2> = 0
    Hm = [[dot(ys[b], apply(Z, u2)).re for b in range(2)] for Z in (Z1, Z2)]
    rhs = [-dot(w0, apply(Z, u2)).re for Z in (Z1, Z2)]
    D = Hm[0][0] * Hm[1][1] - Hm[0][1] * Hm[1][0]
    k1 = (rhs[0] * Hm[1][1] - rhs[1] * Hm[0][1]) / D
    k2 = (Hm[0][0] * rhs[1] - Hm[1][0] * rhs[0]) / D
    du = [w0[i] + k1 * ys[0][i] + k2 * ys[1][i] for i in range(4)]
    print("   kappa_1', kappa_2' =", k1, k2)
    print("   F^* du_2/dt =", [dot(f, du) for f in F], "(basis F:", F, ")")
    # the text's q at tau=0, s=t=1, kappa1 = 2 Re<u2,u1>/delta
    k1t = 2 * dot(u2, u1).re / dl
    uE, uW = u2[0], u2[1]
    h1 = [uE, -uW, (uW - uE) / 2, (uW - uE) / 2]
    h2 = [uE, uW, -(uE + uW) / 2, -(uE + uW) / 2]
    Ki = add(Kf, scal(I, eye(4)))
    q = [G(Fr(1, 2)) * k1t * a + G(Fr(1, 2)) * b - G(n2 / 4) * c for a, b, c in zip(apply(Ki, h1), apply(Ki, h2), bvec)]
    print("   text: kappa_1' =", k1t, " F^* q(tau=0,s=t) =", [dot(f, q) for f in F])
