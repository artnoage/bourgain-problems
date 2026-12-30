# Algebraic check of the second derivation of Sigma-hat (closed form + two virial identities), and numerical check of the identities.
import sympy as sp, numpy as np
d,a,b,e=sp.symbols('d a b e',positive=True)
q=2/d; p=1+4/d; n=d-2
aP=sp.symbols('a_P')
# E-b = sum eps_i^2 [ 3/4 a - b/8 - q(q+1)/(2(p+1)) a_P - 1/2 J ],  J = \int x1 (U-q U^p) Phi_1, Phi_1 = x1 (U/2 - (dU+x.grad U)/8)
J=(4-d)/8*(a-q*aP)-sp.Rational(1,8)*(-(n+2)/2*a+q*(n+2)/(p+1)*aP)
S2=sp.Rational(3,4)*a-b/8-q*(q+1)/(2*(p+1))*aP-J/2
closed=((d+16)*a-4*b)/32-(d+4)*aP/(16*(d+2))
print("closed form:",sp.simplify(S2-closed))
S1=((d+8)*a-d*b+2*e)/32
sol=sp.solve([sp.Eq(aP,e-b+2*a),sp.Eq((6-d)*e/2,d*a-d**2*aP/(2*(d+2)))],[aP,b],dict=True)[0]
print("difference to (A.18) after the two identities:",sp.simplify((closed-S1).subs(aP,e-b+2*a).subs(b,sp.solve(sp.Eq((6-d)*e/2,d*a-d**2*(e-b+2*a)/(2*(d+2))),b)[0])))
from ground import ground, sphere
for D in range(4,13):
    N=D-2; P=1+4/D
    r,u,ur,wq=ground(N,P,2.0,N=200); I=lambda g: sphere(N)*np.sum(wq*g*r**(N-1))
    B=I(u**2); A=I(r**2*u**2)/N; E=I(r**2*ur**2)/N; AP=I(r**2*np.abs(u)**(P+1))/N
    print("d=%d: a_P-(e-b+2a) rel %.1e ; (6-d)e/2-(d a-d^2 a_P/(2(d+2))) rel %.1e ; Sigma(closed)/Sigma(A.18)-1 = %.1e"%(D,(AP-(E-B+2*A))/AP,((6-D)*E/2-(D*A-D*D*AP/(2*(D+2))))/(D*A),((D+16)*A-4*B)/32/(((D+8)*A-D*B+2*E)/32)-(D+4)*AP/(16*(D+2))/(((D+8)*A-D*B+2*E)/32)-1))
