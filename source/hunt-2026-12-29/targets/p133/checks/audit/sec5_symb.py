"""Symbolic checks for Section 5.  Radial U on R^n, n=d-1, -Lap U + w U = U^p, d(p-1)=4.
Integrals: b=int U^2, a=int x1^2 U^2, e=int x1^2 U'(|x|)^2 = (1/n) int |x|^2 |grad U|^2."""
import sympy as sp
d,w,a,b,al=sp.symbols('d omega a b alpha',positive=True)
n=d-1; p=1+4/d
A,B,P=sp.symbols('A B P')
sol=sp.solve([sp.Eq(A+w*B,P),sp.Eq((n-2)/2*A+n/2*w*B,n/(p+1)*P)],[A,P],dict=True)[0]
print('A/(wB)=',sp.simplify(sol[A]/(w*B)),' P/(wB)=',sp.simplify(sol[P]/(w*B)))
S=sp.simplify(sol[A]/2+w*B/2-sol[P]/(p+1)); print('S/(wB)=',sp.simplify(S/(w*B)))
# (5.15)
e=sp.symbols('e',positive=True)
hPsi=d/12*b-(d-1)/12*a-e/6
Sigma=sp.expand(a/4-hPsi/2); print('Sigma=',sp.factor(Sigma))
# weighted Pohozaev identity (own):  (2d+5) e = w (d+1) a + d(d+1)/2 b
# derived from  int x1^2 U*(eq)=0 : e - b + w a = int x1^2 U^{p+1} =: I ;  int x1^2 (x.grad U)*(eq)=0 : (4-n)/2 e - w(n+2)/2 a + (n+2)/(p+1) I = 0
I=e-b+w*a
rel=sp.simplify((4-n)/2*e-w*(n+2)/2*a+(n+2)/(p+1)*I)
esol=sp.solve(sp.Eq(rel,0),e)[0]; print('e=',sp.factor(esol))
Sig2=sp.factor(sp.simplify(Sigma.subs(e,esol.subs(w,sp.Rational(3,2))))); print('Sigma with e eliminated (w=3/2)=',Sig2)
print('lower bound with a>=b/2: Sigma/b >=',sp.factor(sp.simplify(Sig2.subs(a,b/2)/b)))
# second derivation: scale invariant functional, w=3, variables (y,zeta)
# kappa*d = 2[ (d-2)/(d+1) E + 2 a3 - d/(d+2) (E-B+3 a3) ] /B - 4 int g psi / B
E0=esol.subs(w,sp.Rational(3,2)).subs(a,al*b)/b   # e/b is scale invariant
a3=al/2                                           # a/b scales like 1/w : w=3 against w=3/2
gpsi=sp.Rational(1,12)*(d-sp.Rational(7,2)*E0-(d-1)/2*a3)+sp.Rational(9,8)/(d+1)*E0-sp.Rational(3,8)*a3
kd=2*((d-2)/(d+1)*E0+2*a3-d/(d+2)*(E0-1+3*a3))-4*gpsi
print('second derivation minus (5.15):',sp.simplify(kd/2-(Sig2.subs(a,al*b)/b)))
