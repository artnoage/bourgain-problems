"""Version 2, 8.2 (gamma): exact expansion at tau = infinity of f(tau) = -(2/3) T/(pi(1+v^2)(1+X^2)) on the level curve E=0 of the fold coin.
Claim: f - f(oo) = O(tau^-2).  Also 8.2 (beta): the points where the two zeros of P(.,v) meet, and P(-i,v) has no real zero."""
import sympy as sp

tau, v, X, w = sp.symbols("tau v X w")
I = sp.I
s2 = sp.sqrt(2)
f1 = sp.Matrix([1, -1, 0, 0]) / s2
f2 = sp.Matrix([0, 0, 1, -1]) / s2
f3 = sp.Matrix([1, 1, -1, -1]) / 2
ff = sp.Matrix.hstack(f1, f2, f3)
K = sp.Matrix([[-1, 1 + I, I / s2], [1 - I, -1, I / (2 * s2)], [-I / s2, -I / (2 * s2), 0]])
KT = sp.diag(X, -X, v, -v)
cal = (K - ff.T * KT * ff).applyfunc(sp.expand)
P = sp.expand(cal.det())
print("P - (tau^2+3v+2)/2 with tau=X-v+1/2 :", sp.expand(P - ((X - v + sp.Rational(1, 2)) ** 2 + 3 * v + 2) / 2))
adj = cal.adjugate().applyfunc(sp.expand)
T = ((KT + I * sp.eye(4)) * ff * adj * ff.T * (KT - I * sp.eye(4))).applyfunc(sp.expand)
vt = -(tau ** 2 + 2) / 3
Xt = sp.expand(vt - sp.Rational(1, 2) + tau)
den = sp.expand((1 + vt ** 2) * (1 + Xt ** 2))
c1 = sp.zeros(4, 4)
c0 = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        num = sp.expand(T[i, j].subs({X: Xt, v: vt}))
        # w = 1/tau
        n = sp.Poly(num, tau)
        d = sp.Poly(den, tau)
        assert n.degree() <= d.degree(), (n.degree(), d.degree())
        N, D = d.degree(), d.degree()
        a0, a1 = n.coeff_monomial(tau ** N), n.coeff_monomial(tau ** (N - 1))
        b0, b1 = d.coeff_monomial(tau ** N), d.coeff_monomial(tau ** (N - 1))
        c0[i, j] = sp.simplify(a0 / b0)
        c1[i, j] = sp.simplify((a1 * b0 - a0 * b1) / b0 ** 2)
print("limit of T/((1+v^2)(1+X^2)) at tau=oo:", c0)
print("coefficient of 1/tau:", c1, " zero:", c1 == sp.zeros(4, 4))
# (beta)
print("d_X P and d_v P at the point v=-2/3, X=v-1/2 :", sp.diff(P, X).subs({v: sp.Rational(-2, 3), X: sp.Rational(-7, 6)}), sp.diff(P, v).subs({v: sp.Rational(-2, 3), X: sp.Rational(-7, 6)}),
      " P:", P.subs({v: sp.Rational(-2, 3), X: sp.Rational(-7, 6)}))
q = sp.expand(P.subs(X, -I))
vr = sp.symbols("vr", real=True)
qr = sp.expand(q.subs(v, vr))
print("P(-i,v) =", qr, "; Re, Im:", sp.re(qr), ",", sp.im(qr), "; Re at the zero of Im:", [sp.re(qr).subs(vr, r) for r in sp.solve(sp.im(qr), vr)])
