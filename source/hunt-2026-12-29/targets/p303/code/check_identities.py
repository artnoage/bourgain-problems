"""Symbolic checks of the algebraic identities used in RESULT.md, Sections 4 and 5 (sympy, exact)."""
import sympy as sp
ok=[]
def chk(name,e):
    v=sp.simplify(sp.expand(e)); ok.append(v==0); print(name, "OK" if v==0 else ("FAIL",v))
k,s0,s1,s2,c=sp.symbols('kappa sigma0 sigma1 sigma2 c',real=True)
S=s0+s1+s2; e2=s0*s1+s1*s2+s2*s0
rel=c**2+S**2-1
def modrel(e):          # reduce modulo c^2 = 1-S^2
    return sp.rem(sp.expand(e),sp.expand(rel),c)
R=[k**2+t**2 for t in (s0,s1,s2)]
prod=sp.expand((c-sp.I*S)*(k+sp.I*s0)*(k+sp.I*s1)*(k+sp.I*s2))
re=sp.re(prod); re=sp.expand(re)
f=R[0]*R[1]+R[0]*R[2]+R[1]*R[2]-2*re
chk("(4.2) f", modrel(f-(k**2-e2)*(3*k**2-2*c*k-e2)))
J2=(1-sum(R))**2-4*f
chk("(4.2) J^2", modrel(J2-(c-k)**2*((c-k)*(c+3*k)+4*e2)))
r0,r1,r2=sp.symbols('r0 r1 r2',positive=True)
f0=r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2
chk("J^2 at delta=0",(1-r0**2-r1**2-r2**2)**2-4*f0-(1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2))
x,y,w,E=sp.symbols('x y w E')     # E = e^{i delta}
P0=1-r1*x-r2*y+E*r0*x*y; Q1=r0-E*(r2*x+r1*y-x*y); p=x*y*P0-w*Q1
al=1-r1*x; be=E*r0*x-r2; ga=r0-E*r2*x; et=E*(x-r1)
q=(x*al-w*et)**2+4*w*x*be*ga; Y=2*x*be*y+x*al-w*et
chk("4x beta p = Y^2-q",4*x*be*p-(Y**2-q))
D=sp.Poly(sp.discriminant(sp.Poly(sp.expand(q),x),x),w)
degs=[m[0] for m,_ in D.terms()]
print("degrees of Disc in w:",min(degs),max(degs)); ok.append(min(degs)==3 and max(degs)==9)
c3=sp.factor(D.coeff_monomial(w**3)); print("w^3 coefficient:",c3)
th,Dd,h=sp.symbols('theta D h')
cc=sp.symbols('cc'); kk=(cc+th*Dd)/3; hh=(cc**2-Dd**2)/3
chk("type II J^2",(cc-kk)*(cc+3*kk)-4*hh-(4-th**2)*Dd**2/3)
chk("type II f",3*kk**2-2*cc*kk+hh-(th**2-1)*Dd**2/3)
a0,a1,H=sp.symbols('a0 a1 H'); a2=1-a0-a1; a=[a0,a1,a2]; EE=a0*a1+a0*a2+a1*a2
sg=[H*(sp.Rational(1,2)-t) for t in a]; K2=H**2/4*(4*EE-1)
for j,(i,l) in enumerate(((1,2),(0,2),(0,1))): chk("T: r_%d^2"%j,K2+sg[j]**2-H**2*a[i]*a[l])
chk("T: e2=kappa^2",sg[0]*sg[1]+sg[0]*sg[2]+sg[1]*sg[2]-K2)
chk("T: kappa^2 S-e3",K2*sum(sg)-sg[0]*sg[1]*sg[2]-H**3*a0*a1*a2)
yy=sp.symbols('yy'); chk("5.1",(12-yy)*(4-yy)**2-(3-yy)*(8-yy)**2-yy**2)
s,tau=sp.symbols('s tau'); pp=1-s*(4-tau*s)/(4*tau+s)
chk("5.2 Y^2",sp.together(s**2-4*pp-(s**3+12*s-16*tau)/(s+4*tau)))
chk("5.2 t0",sp.together((tau*(1-pp)-s)/(1-pp+tau*s)+s/4))
t=sp.symbols('t'); u=(1-t-sp.sqrt(1+t**2))/sp.sqrt(2)
chk("7.4 u",u**2-sp.sqrt(2)*(1-t)*u-t)
print("ALL OK" if all(ok) else "SOME FAILED")
