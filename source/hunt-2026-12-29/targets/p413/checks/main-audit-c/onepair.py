"""Symbolic (exact) check of the derivation of the key step for one resonance pair (d = 2), and of the resultant form for d = 3.
 d=2: s=(e1+e2)/2, D=((e1-e2)/2)^2, D*=D(x+z*dh), sigma=s(x)-s(x+z*dh)-z*Eh:
      Q = prod_{i,j}(e_i(x)-e_j(x+z dh)-z Eh) = (D-D*)^2 - 2 sigma^2 (D+D*) + sigma^4,
      Q/z^2 at z=0 = (dh D')^2 - 4 D (dh s'+Eh)^2 = -4 D (dh g1+Eh)(dh g2+Eh).
 The coefficients s, D are generic polynomials of x (no positivity or simplicity assumed), so branch points D=0 are included.
"""
import sympy as sp

x, z, dh, Eh, e = sp.symbols('x z dh Eh e')
s = sum(sp.Symbol(f's{k}')*x**k for k in range(4))
D = sum(sp.Symbol(f'D{k}')*x**k for k in range(4))
P = lambda X, E: sp.expand((E-s.subs(x, X))**2-D.subs(x, X))          # monic in E, coefficients polynomial in X
Ds, sig = D.subs(x, x+z*dh), s-s.subs(x, x+z*dh)-z*Eh
Q_formula = sp.expand((D-Ds)**2-2*sig**2*(D+Ds)+sig**4)
Q_res = sp.expand(sp.resultant(P(x, e), P(x+z*dh, e-z*Eh), e))
print("d=2: Q = resultant:", sp.expand(Q_formula-Q_res) == 0)
c = sp.Poly(Q_formula, z).all_coeffs()[::-1]
print("d=2: coefficients of z^0, z^1:", sp.expand(c[0]), sp.expand(c[1]))
R0 = sp.expand((dh*sp.diff(D, x))**2-4*D*(dh*sp.diff(s, x)+Eh)**2)
print("d=2: R(t,0) = (dh D')^2-4D(dh s'+Eh)^2:", sp.expand(c[2]-R0) == 0)
a, b, ga, gb = sp.symbols('a b ga gb')                                 # e1=a, e2=b, slopes ga, gb
R0ab = sp.expand((dh*(a-b)*(ga-gb)/2)**2-4*((a-b)/2)**2*(dh*(ga+gb)/2+Eh)**2)
print("d=2: equals (17.2):", sp.expand(R0ab-(a-b)*(b-a)*(-dh*ga-Eh)*(-dh*gb-Eh)) == 0)

# d = 3, generic coefficients of degree 1 in x: Q is divisible by z^3 and Q/z^3 = Res_e(P(x,.),P1(x,z,.))
co = [sum(sp.Symbol(f'a{i}{k}')*x**k for k in range(2)) for i in range(3)]
P3 = lambda X, E: sp.expand(E**3+sum(co[i].subs(x, X)*E**i for i in range(3)))
diff = sp.expand(P3(x+z*dh, e-z*Eh)-P3(x, e))
P1 = sp.expand(sp.cancel(diff/z))
print("d=3: P1 polynomial in z, degree in e:", sp.Poly(P1, e).degree(), "; denominator free of z:", sp.denom(sp.together(P1)) == 1)
vals = {sp.Symbol(f'a{i}{k}'): sp.Rational(3*i+k*k+2, 5+i-k) for i in range(3) for k in range(2)}
vals.update({dh: sp.Rational(3, 7), Eh: sp.Rational(-5, 11)})
Q3 = sp.expand(sp.resultant(P3(x, e).subs(vals), P3(x+z*dh, e-z*Eh).subs(vals), e))
R3 = sp.expand(sp.resultant(sp.Poly(P3(x, e).subs(vals), e), sp.Poly(P1.subs(vals), e)))
print("d=3 (rational coefficients, x and z free): Q = z^3 * Res(P,P1) up to sign:", sp.expand(Q3-z**3*R3) == 0 or sp.expand(Q3+z**3*R3) == 0)

# sign and general form, d = 1..4, rational coefficients at a rational point x, z free: Q = + z^d Res_e(P(x,.), P1(x,z,.))
for d in (1, 2, 3, 4):
    ci = [sp.Rational(3*i+2, 5+i)+sp.Rational(1, 3+i)*x+sp.Rational(i+1, 7)*x**2 for i in range(d)]
    Pd = lambda X, E: sp.expand(E**d+sum(ci[i].subs(x, X)*E**i for i in range(d)))
    dv, Ev = sp.Rational(3, 7), sp.Rational(-5, 11)
    Pq = sp.expand(sp.cancel(sp.expand(Pd(x+z*dv, e-z*Ev)-Pd(x, e))/z))
    at = lambda F: sp.Poly(F.subs(x, sp.Rational(2, 9)), e)
    Qd = sp.expand(sp.resultant(at(Pd(x, e)), at(Pd(x+z*dv, e-z*Ev))))
    Rd = sp.expand(sp.resultant(at(Pd(x, e)), at(Pq)))
    print(f"d={d}: Q = +z^d Res(P,P1):", sp.expand(Qd-z**d*Rd) == 0)
