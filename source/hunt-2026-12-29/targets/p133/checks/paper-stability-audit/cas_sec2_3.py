"""CAS check of all algebraic identities in Sections 2 and 3, 8 and 9.2 (exact, sympy)."""
import sympy as sp

y, k, lam, E = sp.symbols('y k lambda E', real=True)
c = sp.cosh(2*y)
Q = 3**sp.Rational(1, 4) * c**sp.Rational(-1, 2)
w = 1/c**2
th = -sp.tanh(2*y)
D = lambda f, n=1: sp.diff(f, y, n)


def zero(e, name):
    e = sp.simplify(sp.expand(e.rewrite(sp.exp)))
    ok = e == 0
    if not ok:
        # numeric fall-back
        vals = [abs(sp.N(e.subs(y, sp.Rational(v, 7)), 30)) for v in (-9, -2, 1, 5, 11)]
        ok = max(vals) < 1e-20
        print(name, 'numeric', max(vals), 'OK' if ok else 'FAIL')
    else:
        print(name, 'OK')
    return ok


print('--- (2.x) basic')
zero(D(Q)/Q - th, 'theta=Q\'/Q')
zero(D(Q, 2) - Q + Q**5, 'soliton eq')
zero(D(th) + 2*w, 'theta\'=-2w')
zero(D(w) - 4*th*w, 'w\'=4 theta w')
zero(Q**4 - 3*w, 'Q^4=3w')

Lp = lambda f: -D(f, 2) + f - 15*w*f
Lm = lambda f: -D(f, 2) + f - 3*w*f
LQ = Q/2 + y*D(Q)
print('--- chain')
zero(Lm(Q), 'L-Q')
zero(Lp(D(Q)), 'L+Q\'')
zero(Lp(LQ) + 2*Q, 'L+ LambdaQ=-2Q')
zero(Lm(y*Q) + 2*D(Q), 'L-(yQ)=-2Q\'')
zero(Lm(y**2*Q) + 4*LQ, 'L-(y^2Q)=-4LambdaQ')

g = sp.Function('g')(y)
Dop = lambda f: D(f) - th*f
Ds = lambda f: -D(f) - th*f
print('--- factorisation / conjugation')
zero(sp.expand(Ds(Dop(g)) - Lm(g)), 'D*D=L-')
zero(sp.expand(Dop(Ds(g)) - (-D(g, 2) + (1+w)*g)), 'DD*=-d2+1+w')
zero(sp.expand(Dop(Lp(Ds(g))) - Ds(Lm(Dop(g)))), '(conj1)')
T = lambda f: Dop(Dop(Ds(Ds(f))))
zero(sp.expand(Dop(Dop(Dop(Lp(Lm(g))))) - T(Dop(Dop(Dop(g))))), '(conj2)')
Tex = lambda f: D(f, 4) - D((2+6*w)*D(f)) + (1-26*w+45*w**2)*f
zero(sp.expand(T(g) - Tex(g)), '(T)')
# T g = E g <=> (c G'')'' = E c G, G=Qg
G = Q*g
zero(sp.expand((D(c*D(G, 2), 2) - E*c*G)*(Q/sp.sqrt(3)) - (T(g) - E*g)), 'T g=Eg <=> (cG\'\')\'\'=E c G')

print('--- virial identity (3.13)')
phi = sp.Function('phi')(y)
G = sp.Function('G')(y)
Z = sp.Function('Z')(y)
# substitute G''=lam Z/c, Z''=lam c G
expr = D(2*phi*D(G)*D(Z) - lam*phi*(Z**2/c + c*G**2) - D(phi)*D(G*Z) + D(phi, 2)*G*Z)
expr = expr.subs({D(G, 2): lam*Z/c, D(Z, 2): lam*c*G})
X = c*G
t = sp.tanh(2*y)
rhs = (D(phi, 3)*X*Z - lam*(2*D(phi) - 2*t*phi)*Z**2 - lam*(2*D(phi) + 2*t*phi)*X**2)/c
d = sp.simplify(sp.expand((expr - rhs).doit()))
d = sp.simplify(d.rewrite(sp.exp))
print('virial', 'OK' if d == 0 else d)

print('--- commutator [T,chi]')
chi = sp.Function('chi')(y)
lhs = Tex(chi*g) - chi*Tex(g)
rhs = (4*D(chi)*D(g, 3) + 6*D(chi, 2)*D(g, 2) + 4*D(chi, 3)*D(g) + D(chi, 4)*g
       - (2+6*w)*(2*D(chi)*D(g) + D(chi, 2)*g) - 6*D(w)*D(chi)*g)
zero(sp.expand(lhs - rhs), '[T,chi]')

print('--- symmetries, sec 9.2 (times e^{i-iy^2/4})')
t_, x, mu, v = sp.symbols('t x mu v', real=True)
Lt = sp.Symbol('L', positive=True)
Qf = lambda s: 3**sp.Rational(1, 4)*sp.cosh(2*s)**sp.Rational(-1, 2)
S = lambda L, X: L**sp.Rational(-1, 2)*Qf(X/L)*sp.exp(-sp.I*X**2/(4*L) + sp.I/L)
ph = sp.exp(sp.I - sp.I*y**2/4)
dtS = -sp.diff(S(Lt, y), Lt).subs(Lt, 1)
zero(sp.expand(sp.simplify(dtS/ph)) - (LQ + sp.I*Q - sp.I*y**2*Q/4), 'dt S(-1)')
dxS = sp.diff(S(1, y), y)
zero(sp.expand(sp.simplify(dxS/ph)) - (D(Q) - sp.I*y*Q/2), 'dx S(-1)')
# scaling
sc = sp.diff(mu**sp.Rational(1, 2)*S(mu**2, mu*y), mu).subs(mu, 1)
zero(sp.expand(sp.simplify(sc/ph)) - (-LQ - 2*sp.I*Q), 'scaling derivative = -LambdaQ-2iQ')
# galilei e^{i(v x/2 - v^2 t/4)} S(t,x-vt), t=-1
ga = sp.diff(sp.exp(sp.I*(v*y/2 + v**2/4))*S(1, y+v), v).subs(v, 0)
zero(sp.expand(sp.simplify(ga/ph)) - D(Q), 'galilei derivative = Q\'')
