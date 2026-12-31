# Exact checks of the auditor's second derivations (Sections 7 and 8 of the report)
import sympy as sp
x, y, z, de = sp.symbols('x y z delta')
C = sp.Matrix(3, 3, lambda i, j: sp.Symbol('C%d%d' % (i, j)))
D = sp.diag(1/(x*y), x, y)
X = sp.eye(3)-z*D*C
adjC = C.adjugate(); detC = C.det()
# hat c_j = (C^{-1})_{jj} = adj(C)_jj/det C ; write delta*hat c_j = adj(C)_jj
dh = [adjC[j, j] for j in range(3)]
c = [C[j, j] for j in range(3)]
A = z**2*dh[0]*y-z*c[1]; B = 1-z**3*detC-z*c[2]*y+z**2*dh[2]/y; G = z**2*dh[1]-z*c[0]/y
def zero(e): return sp.expand(sp.together(sp.expand(e)).as_numer_denom()[0]) == 0
print("(B1) x*det(1-zDC) = A x^2+B x+G :", zero(x*X.det()-(A*x**2+B*x+G)))
P = (x*X.adjugate()).applyfunc(sp.expand)
print("x*adj has degree 0..2 in x      :", all(sp.degree(sp.expand(e*y), x) <= 2 and sp.expand(e*y).is_polynomial(x) for e in P))
Q = sp.expand((z**2*dh[2]+(1-z**3*detC)*y-z*c[2]*y**2)**2-4*y*(z**2*dh[0]*y-z*c[1])*(z**2*dh[1]*y-z*c[0]))
print("y^2 (B^2-4AG) = quartic          :", zero(y**2*(B**2-4*A*G)-Q))

# Appendix A: coefficient comparison
r0, r1, r2 = sp.symbols('r0 r1 r2', positive=True); be, a0, a1, a2 = sp.symbols('beta a0 a1 a2', real=True)
c0, c1, c2 = r0*sp.exp(sp.I*a0), r1*sp.exp(sp.I*a1), r2*sp.exp(sp.I*a2)
dl = sp.exp(sp.I*(be+a0+a1+a2)); b0, b1, b2 = r0*sp.exp(-sp.I*a0), r1*sp.exp(-sp.I*a1), r2*sp.exp(-sp.I*a2)
z3d = -sp.exp(-2*sp.I*be)     # z^3 delta
mup = 2*dl*b2/(c0*c1)
print("mu' = 2 r2/(r0 r1) e^{i beta}    :", sp.simplify(mup-2*r2/(r0*r1)*sp.exp(sp.I*be)) == 0)
print("y^2 coefficient                 :", sp.simplify(sp.powsimp(mup*z3d*dl*b0*b1+2*c2)) == 0)
e2 = r0**2*r1**2+r1**2*r2**2+r2**2*r0**2; g = r0*r1*r2
lin = 2*(1-z3d)-(4/mup+mup*(-z3d)*(r0**2+r1**2))
print("y coefficient <=> 2cos beta = e2/g:", sp.simplify(sp.expand((lin*sp.exp(sp.I*be)/2).rewrite(sp.exp))-(sp.exp(sp.I*be)+sp.exp(-sp.I*be)-e2/g)) == 0)
# unimodular zeros <=> triangle inequality for 1/r_j
t = (r0**2+r1**2-r0**2*r1**2/r2**2)
A0, A1, A2 = 1/r0, 1/r1, 1/r2
print("4 r0^2 r1^2 - t^2 = (r0 r1)^4 * Heron:", sp.simplify(4*r0**2*r1**2-t**2-(r0*r1)**4*(A0+A1+A2)*(-A0+A1+A2)*(A0-A1+A2)*(A0+A1-A2)) == 0)
# recursion n J_n = (n-1) h J_{n-2} + [Y^{n-1} s]
Y, h, n = sp.symbols('Y h n', positive=True); s = sp.sqrt(Y**2-h)
print("d(Y^{n-1}s) identity             :", sp.simplify(sp.diff(Y**(n-1)*s, Y)-(n*Y**n-(n-1)*h*Y**(n-2))/s) == 0)
