# own symbolic checks of the identities of Section 5 (sympy, exact)
import sympy as sp, itertools
r0,r1,r2=sp.symbols('r0 r1 r2',positive=True); d=sp.symbols('delta',real=True)
E=sp.symbols('E')                      # E = e^{i delta}
cosd=(E+1/E)/2
f=r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2*sp.cos(d)
R2=r0**2+r1**2+r2**2
J2=(1-R2)**2-4*f
print('(5.4)', sp.expand(J2.subs(d,0)-(1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2)))
print('r2=1', sp.factor(J2.subs(d,0).subs(r2,1)))
# (5.9)
k,s0,s1,s2,c,h=sp.symbols('kappa s0 s1 s2 c h')
S=s0+s1+s2; e2=s0*s1+s1*s2+s2*s0
rj2=[k**2+s**2 for s in (s0,s1,s2)]
P=sp.expand((c-sp.I*S)*(k+sp.I*s0)*(k+sp.I*s1)*(k+sp.I*s2))
Pc=sp.expand((c+sp.I*S)*(k-sp.I*s0)*(k-sp.I*s1)*(k-sp.I*s2))
ReP=sp.expand((P+Pc)/2)
ff=sp.expand(rj2[0]*rj2[1]+rj2[0]*rj2[2]+rj2[1]*rj2[2]-2*ReP)
rel=c**2+S**2-1
# reduce modulo c^2+S^2=1: replace c^2 -> 1-S^2
def red(ex):
    p=sp.Poly(sp.expand(ex),c); out=0
    for (n,),co in p.terms():
        out+=co*(1-S**2)**(n//2)*c**(n%2)
    return sp.expand(out)
print('(5.9) f', red(ff-(k**2-e2)*(3*k**2-2*c*k-e2)))
JJ=(1-sum(rj2))**2-4*ff
print('(5.9) J', red(JJ-(c-k)**2*((c-k)*(c+3*k)+4*e2)))
print('modulus', red(sp.expand(P*Pc-rj2[0]*rj2[1]*rj2[2])))
# (5.10) determinant
print('det Hess', sp.expand((s0+s1)*(s0+s2)-s0**2-e2))
# (5.11)
x,y,w=sp.symbols('x y w')
C=sp.Matrix(3,3,lambda i,j: sp.Symbol(f'c{i}{j}'))
T=sp.diag(w/(x*y),x,y)
# use det(1-TC) = sum of principal minors; the minors are r_j, r_j E, E
p=x*y*(1-(w/(x*y)*r0+x*r1+y*r2)+E*(x*y*r0+w/y*r2+w/x*r1)-E*w)   # t1t2 <-> r0, t0t2=(w/(xy))*y=w/x <-> r1, t0t1=w/y <-> r2
P0=1-r1*x-r2*y+E*r0*x*y; Q1=r0-E*(r2*x+r1*y-x*y)
print('(5.11)', sp.expand(p-(x*y*P0-w*Q1)))
al=1-r1*x; be=E*r0*x-r2; ga=r0-E*r2*x; et=E*(x-r1)
print('quadratic', sp.expand(p-(x*be*y**2+(x*al-w*et)*y-w*ga)))
qw=sp.expand((x*al-w*et)**2+4*w*x*be*ga)
print('(5.12)', sp.expand(4*x*be*p-((2*x*be*y+x*al-w*et)**2-qw)))
Pq=sp.Poly(qw,x); print('deg,lead,q(0)',Pq.degree(),Pq.LC(),qw.subs(x,0))
Disc=sp.Poly(sp.discriminant(qw,x),w)
terms=Disc.terms(); degs=[t[0][0] for t in terms]
print('Disc_3: degrees in w', min(degs),max(degs))
c3=sp.factor(Disc.coeff_monomial(w**3)); print('coeff w^3 =',c3)
claim=256*r0*r1*r2*(E*r1-r0*r2)*(E*r2-r0*r1)*(r1*r2-E*r0)
print('ratio to (5.13):', sp.simplify(c3/claim))
c9=sp.factor(Disc.coeff_monomial(w**9)); print('coeff w^9 =',c9)
# derivative in w at Y=0
q_dw=sp.diff(qw,w)
y0=-(x*al-w*et)/(2*x*be)
print('d_w q_w - 4 x beta Q1 at Y=0:', sp.simplify(sp.together(q_dw-4*x*be*Q1.subs(y,y0))))
# (5.19)
th,D=sp.symbols('vartheta D')
kk=(c+th*D)/3
hh=(c**2-D**2)/3
print('(5.19) J', sp.expand((c-kk)**2*((c-kk)*(c+3*kk)-4*hh)-sp.Rational(1,3)*(c-kk)**2*(4-th**2)*D**2))
print('(5.19) f', sp.expand((kk**2+hh)*(3*kk**2-2*c*kk+hh)-sp.Rational(1,3)*(kk**2+hh)*(th**2-1)*D**2))
# (5.23)
a0,a1,vr=sp.symbols('a0 a1 varrho'); a2=1-a0-a1; EE=a0*a1+a0*a2+a1*a2
sg=[vr*(sp.Rational(1,2)-a) for a in (a0,a1,a2)]
K2=vr**2/4*(4*EE-1)
print('(5.23) moduli', [sp.expand(K2+sg[0]**2-vr**2*a1*a2), sp.expand(K2+sg[1]**2-vr**2*a0*a2), sp.expand(K2+sg[2]**2-vr**2*a0*a1)])
SS=sum(sg); print('S',sp.expand(SS-vr/2), 'e2-k2', sp.expand(sg[0]*sg[1]+sg[0]*sg[2]+sg[1]*sg[2]-K2))
print('Im prod', sp.expand(K2*SS-sg[0]*sg[1]*sg[2]-vr**3*a0*a1*a2))
