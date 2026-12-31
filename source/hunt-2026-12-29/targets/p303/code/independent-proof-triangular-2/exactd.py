# exactness identities on the curve y^2=(om-h)(om+3h-4h^3)
import sympy as sp
h,om=sp.symbols('h om')
Y=sp.expand((om-h)*(om+3*h-4*h**3)); Yh=sp.diff(Y,h); Yo=sp.diff(Y,om)
# (E1): h^2(om-h)/y^3 = d/dh [ Q/y ]
Q=(h**2-om*h/2-om**2/2)/(3*(1-om**2))
print('(E1):',sp.simplify(sp.diff(Q,h)*Y-Q*Yh/2-h**2*(om-h)))
# generic: numerator over y^5 :  T/y^5 = d/dh[ q/y^3 ] <=> T = q' Y - (3/2) q Yh
def solve(T,deg):
    c=sp.symbols('c0:%d'%(deg+1)); q=sum(c[i]*h**i for i in range(deg+1))
    eq=sp.Poly(sp.expand(sp.diff(q,h)*Y-sp.Rational(3,2)*q*Yh-T),h).all_coeffs()
    sol=sp.solve(eq,c,dict=True)
    return [sp.factor(sp.simplify(q.subs(x))) for x in sol]
# (i) = (E2): d_om[(om^2-h^2) y^-3] + (2/3)(om-h) y^-3
T1=sp.expand(2*om*Y-sp.Rational(3,2)*(om**2-h**2)*Yo+sp.Rational(2,3)*(om-h)*Y)
# (ii) = (E3): 6 d_om[ om(1-om^2)(om-h) y^-3 ] + 8 om (om^2-h^2) y^-3
A=om*(1-om**2)*(om-h)
T2=sp.expand(6*(sp.diff(A,om)*Y-sp.Rational(3,2)*A*Yo)+8*om*(om**2-h**2)*Y)
for nm,T in (('i',T1),('ii',T2)):
    print(nm,'T/(om-h):',sp.factor(T))
    for deg in range(2,7):
        s=solve(T,deg)
        if s: print(nm,'deg',deg,s); break
