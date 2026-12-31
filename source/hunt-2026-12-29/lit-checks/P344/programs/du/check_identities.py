#!/usr/bin/env python3
"""Exact (symbolic) re-check of the algebra used in
 - J. Du, arXiv:2612.14426v1 (Sections 2-5),
 - J. Du, GitHub draft "l^2 L^p Parabola Decoupling for 4<p<5" (Section 2),
 - Appendix of P344.md (Hoelder bookkeeping).
Every test is an identity in polynomials / rational functions / exponentials, checked by sympy
(no floating point). Output: check_identities.out
"""
import itertools
import sympy as sp

ok = True


def test(name, expr):
    global ok
    val = sp.simplify(sp.expand(expr))
    good = val == 0
    ok &= good
    print(("OK    " if good else "FAIL  ") + name + ("" if good else "   -> %s" % val))


# --- arXiv:2612.14426, Section 4 ------------------------------------------------------------
x1, x2, x3, e1, e2, e3 = sp.symbols("xi1 xi2 xi3 eta1 eta2 eta3", real=True)
x4 = x1 + x2 - x3
e4 = e1 + e2 - e3
u, v = x1 - x3, x1 - x4
nu = lambda e, x: e - x**2
test("(4.x) nu1+nu2-nu3-nu4 = -2uv", nu(e1, x1) + nu(e2, x2) - nu(e3, x3) - nu(e4, x4) + 2*u*v)
test("Lemma 4.2: u^2+v^2 = (xi1-xi2)^2/2 + (xi3-xi4)^2/2",
     u**2 + v**2 - (x1 - x2)**2/2 - (x3 - x4)**2/2)
a, b = sp.symbols("a b", real=True)
test("Lemma 4.2: e^-a + e^-b = 1 + e^-(a+b) - (1-e^-a)(1-e^-b)",
     sp.exp(-a) + sp.exp(-b) - 1 - sp.exp(-a - b) + (1 - sp.exp(-a))*(1 - sp.exp(-b)))
# frequency recovery (Lemma 4.3): zeta = zeta2 - zeta4
X, H = x2 - x4, e2 - e4
test("Lemma 4.3: xi = xi2-xi4 = -u", X + u)
test("Lemma 4.3: v = xi3 - xi2", v - (x3 - x2))
test("Lemma 4.3: xi2 = (eta/xi+xi)/2 - (nu2-nu4)/(2 xi)",
     sp.together(x2 - (H/X + X)/2 + (nu(e2, x2) - nu(e4, x4))/(2*X)))
tau = sp.symbols("tau", real=True)
xs = (H/X + X)/2
d = (nu(e2, x2) - nu(e4, x4))/(2*X)
test("Lemma 4.3: xi3-xi*+tau d = xi3 - tau(xi2+xi4)/2 - xi/2 - (1-tau)eta/(2xi)",
     sp.together((x3 - xs + tau*d) - (x3 - tau*(x2 + x4)/2 - X/2 - (1 - tau)*H/(2*X))))
# telescoping formula for 2V with symbolic values of ||G_s(h)||^2 = (Q+F-E)/2
for J in (1, 2, 3, 4):
    Q = {(i, j): sp.Symbol("Q_%d_%d" % (i, j)) for i in range(J+1) for j in range(J+1)}
    E = {(i, j): sp.Symbol("E_%d_%d" % (i, j)) for i in range(J+1) for j in range(J+1)}
    F = {j: sp.Symbol("F_%d" % j) for j in range(J+1)}
    G2 = lambda i, j: Q[i, j] + F[j] - E[i, j]          # 2||G_{r_i}(h_j)||^2
    lhs = sum(G2(j, j-1) - G2(j-1, j-1) for j in range(1, J+1))
    rhs = Q[J, J] - Q[0, 0] - E[J, J] + E[0, 0] + sum(
        Q[b_, b_-1] - Q[b_, b_] - E[b_, b_-1] + E[b_, b_] for b_ in range(1, J+1))
    test("telescoping formula for 2V, J=%d" % J, lhs - rhs)
# the four terms with N^2 on v_b: symmetry of the multiplier a(u)a(v), a even
swap12 = {x1: x2, x2: x1, e1: e2, e2: e1}
test("swap 1<->2: u -> -v", u.subs(swap12, simultaneous=True) + v)
test("swap 1<->2: v -> -u", v.subs(swap12, simultaneous=True) + u)
swap = {x1: x3, x2: x4, x3: x1}
test("swap (1,2)<->(3,4): u -> -u", u.subs(swap, simultaneous=True) + u)
test("swap (1,2)<->(3,4): v -> v", v.subs(swap, simultaneous=True) - v)

# --- Section 2: pruning ---------------------------------------------------------------------
z, lam, s4 = sp.symbols("z lambda s", nonnegative=True)     # s = sigma^4 in [0,1], |z|>=lambda if s>0
# |z|^2-|S|^2 - lambda|R| = z^2(1-(1-s)^2) - lambda s z = s z (z(2-s) - lambda) >= 0 for z>=lambda, s<=1
test("|z|^2-|S(z)|^2-lambda|R(z)| = s z (z(2-s)-lambda)",
     z**2 - ((1-s4)*z)**2 - lam*s4*z - s4*z*(z*(2-s4) - lam))
A_, c = sp.symbols("A_ c", real=True)
Dx, Dt = sp.symbols("Dx Dt", commutative=True)
Na = lambda a_: Dt - 2*a_*Dx + a_**2
test("N_a = N_c + 2(c-a)(D_x-c) + (c-a)^2", Na(a) - Na(c) - 2*(c-a)*(Dx-c) - (c-a)**2)
test("N = N_a - (D_x-a)^2", Dt - Dx**2 - Na(a) + (Dx-a)**2)

# --- Section 3 ------------------------------------------------------------------------------
ze, ta, aa, s = sp.symbols("zeta tau a s", real=True)
xi = aa + s*ze
eta = aa**2 + 2*aa*s*ze + s**2*ta
test("Lemma 3.2: eta-xi^2 = s^2(tau-zeta^2)", eta - xi**2 - s**2*(ta - ze**2))
x, t = sp.symbols("x t", real=True)
Jm = sp.Matrix([s*(x + 2*aa*t), s**2*t]).jacobian([x, t])
test("Lemma 3.2: Jacobian of (s(x+2at), s^2 t) = s^3", Jm.det() - s**3)
A1, B1 = sp.symbols("alpha beta", positive=True)           # a = alpha^3, b = beta^3, alpha>=beta
# (3/2)(a^{2/3}-b^{2/3}) - (a-b)a^{-1/3} = (alpha-beta)^2(alpha+2beta)/(2 alpha) >= 0
test("(3/2)(a^{2/3}-b^{2/3})-(a-b)/a^{1/3} = (alpha-beta)^2(alpha+2 beta)/(2 alpha)",
     sp.Rational(3, 2)*(A1**2 - B1**2) - (A1**3 - B1**3)/A1 - (A1-B1)**2*(A1+2*B1)/(2*A1))

# --- Section 5 ------------------------------------------------------------------------------
p, q = sp.symbols("p q", positive=True)
test("Riesz-Thorin exponent: ((6-q)^{-6/q})^{q/6} = (6-q)^{-1}: exponent", -6/q*q/6 + 1)
test("Riesz-Thorin exponent: (1/2)(1-q/6) = (6-q)/12", (1 - q/6)/2 - (6-q)/12)
Lg = sp.symbols("Lg", positive=True)                       # Lg = log(1/delta), q = 6-1/Lg
test("delta^{-(6-q)/12} = e^{1/12} for q = 6-1/log(1/delta)", Lg*(1/Lg)/12 - sp.Rational(1, 12))

# --- draft for 4<p<5 ------------------------------------------------------------------------
d1, e_, = sp.symbols("d e", positive=True)
y = sp.symbols("y", real=True)
# four points y, y+d, y+d+... with x1+x4 = x2+x3: x1=y, x2=y+d, x3=y+d+e, x4=y+2d+e
P1, P2, P3, P4 = y, y + d1, y + d1 + e_, y + 2*d1 + e_
test("Lemma 2.1: x1+x4 = x2+x3", P1 + P4 - P2 - P3)
test("Lemma 2.1: x1^2+x4^2-x2^2-x3^2 = 2d(d+e)", P1**2 + P4**2 - P2**2 - P3**2 - 2*d1*(d1+e_))
# inclusion-exclusion identity (2.2), tested as an exact polynomial identity for m = 4, 5 terms
for m in (4, 5):
    g = sp.symbols("g0:%d" % m)
    h = sp.symbols("h0:%d" % m)                             # h_j stands for conj(g_j)
    Fg, Fh = sum(g), sum(h)
    Bg, Bh = sum(w**2 for w in g), sum(w**2 for w in h)
    S2 = sum(g[i]*h[i] for i in range(m))
    Cg, Ch = sum(g[i]**2*h[i] for i in range(m)), sum(g[i]*h[i]**2 for i in range(m))
    Q4 = sum((g[i]*h[i])**2 for i in range(m))
    lhs = sum(g[i]*g[j]*h[k]*h[l] for i, j, k, l in itertools.permutations(range(m), 4))
    # -2 Re(conj(B) F^2) = -(Bh Fg^2 + Bg Fh^2); 8 Re(conj(C) F) = 4(Ch Fg + Cg Fh)
    rhs = (Fg*Fh)**2 - (Bh*Fg**2 + Bg*Fh**2) - 4*S2*Fg*Fh + Bg*Bh + 2*S2**2 + 4*(Ch*Fg + Cg*Fh) - 6*Q4
    test("Lemma 2.2: identity (2.2), %d terms" % m, sp.expand(lhs - rhs))
T = sp.symbols("T", nonnegative=True)
r = sp.expand((T + 4)**4 - 6*(T + 4)**2 - 8*(T + 4) - 6)
good = all(cf > 0 for cf in sp.Poly(r, T).all_coeffs())
ok &= good
print(("OK    " if good else "FAIL  ") + "Lemma 2.2: t^4-6t^2-8t-6 > 0 for t>=4; shifted polynomial: %s" % r)

# --- Appendix of P344.md: Hoelder bookkeeping, p = 2(1-th)+pc*th --------------------------------
th, pc, lh, lM, lY, lT, lW = sp.symbols("th pc lh lM lY lT lW", real=True)
pp = 2*(1-th) + pc*th
lhsA = (1-th)*(2*lh + lM + lY) + th*(pc*lh + (pc/2-1)*lM + lT + lW)
lx = lM + lY - lT - lW                                     # log of x = M|Y|/(|T|W)
test("Appendix: exponent bookkeeping, form 1", lhsA - (pp*lh + pp/2*lM + lY - th*lx))
test("Appendix: exponent bookkeeping, form 2", lhsA - (pp*lh + (pp/2-1)*lM + lT + lW + (1-th)*lx))

print("ALL OK" if ok else "SOME TEST FAILED")
