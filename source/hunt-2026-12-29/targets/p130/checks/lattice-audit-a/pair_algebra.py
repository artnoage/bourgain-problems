# exact algebra for Section 5: conserved quantity, equations, probability constants
import sympy as sp
a,ab,b,bb=sp.symbols('a abar b bbar')
for r in [1,2,3,4]:
    N=a*ab+b*bb
    H=sp.Rational(1,2)*(a*ab)**2+sp.Rational(1,2)*(b*bb)**2+sp.Rational(1,2**r)*N**r*(a*bb+ab*b)
    # 4H/N^2 = 1+S^2+4 delta X
    S=(a*ab-b*bb)/N; X=(a*bb+ab*b)/N; delta=sp.Rational(1,2**r)*N**(r-1)
    print('r',r,'identity:',sp.simplify(4*H/N**2-(1+S**2+4*delta*X)))
    # Poisson bracket {F,G} = -i sum (F_q G_qbar - F_qbar G_q); N conserved, S^2+4 delta X conserved
    def br(F,G):
        return sp.simplify(sp.expand(sp.diff(F,a)*sp.diff(G,ab)-sp.diff(F,ab)*sp.diff(G,a)+sp.diff(F,b)*sp.diff(G,bb)-sp.diff(F,bb)*sp.diff(G,b)))
    print('   {N,H}=',br(N,H),'  {S^2+4dX,H}=',sp.simplify(br(S**2+4*delta*X,H)))
    # coefficients of P
    P=sp.Poly(sp.expand(sp.Rational(1,2**r)*N**r*(a*bb+ab*b)),a,ab,b,bb)
    print('   max coefficient of P_x:',max(abs(c) for c in P.coeffs()),' degree',P.total_degree(), 'min deg', min(sum(m) for m in P.monoms()))
# constants of the event
import math
print('0.54*40=',0.54*40,'>=20')
print('1/40*sqrt(1/2)=',math.sqrt(.5)/40,'<0.02')
print('sqrt(1-1/800)=',math.sqrt(1-1/800))
