# Symbolic check of all identities of Section 1 (sympy, exact).
import sympy as sp
y,k,lam,nu=sp.symbols('y k lambda nu')
f=sp.Function('f')(y); g=sp.Function('g')(y)
Q=3**sp.Rational(1,4)*sp.cosh(2*y)**sp.Rational(-1,2)
th=-sp.tanh(2*y); w=1/sp.cosh(2*y)**2
def z(e):
    # exact zero test: rewrite in exponentials with X=exp(2y) and simplify
    e=sp.expand(sp.simplify(e.rewrite(sp.exp)))
    return sp.simplify(e)
D=lambda u: sp.diff(u,y)
Lp=lambda u: -D(D(u))+u-15*w*u
Lm=lambda u: -D(D(u))+u-3*w*u
DD=lambda u: D(u)-th*u
Ds=lambda u: -D(u)-th*u
print('Q eq', z(D(D(Q))-Q+Q**5))
print('Q^4-3w', z(Q**4-3*w))
print('theta', z(D(Q)/Q-th), z(D(th)+2*w), z(D(th)-2*(th**2-1)), z(D(w)-4*th*w))
LQ=Q/2+y*D(Q)
print('1.8a', z(Lm(Q)), z(Lp(D(Q))), z(Lp(LQ)+2*Q), z(Lm(y*Q)+2*D(Q)), z(Lm(y**2*Q)+4*LQ))
print('1.9', z(Ds(DD(f))-Lm(f)), z(DD(Ds(f))-(-D(D(f))+f+w*f)))
print('1.10', z(DD(Lp(Ds(f)))-Ds(Lm(DD(f)))))
T0=lambda u: DD(DD(Ds(Ds(u))))
print('1.11', z(DD(DD(DD(Lp(Lm(f)))))-T0(DD(DD(DD(f))))))
print('1.12', z(T0(f)-(D(D(D(D(f))))-D((2+6*w)*D(f))+f-26*w*f+45*w**2*f)))
c=sp.cosh(2*y)
E=sp.symbols('E')
print('T0 = Q d2 Q^-2 d2 Q', z(T0(f)-Q*D(D(Q**-2*D(D(Q*f))))))
print('Q^-2=c/sqrt3', z(Q**-2-c/sp.sqrt(3)))
# (1.15): virial identity
phi=sp.Function('phi')(y); G=sp.Function('G')(y); Z=sp.Function('Z')(y)
expr=2*phi*D(G)*D(Z)-lam*phi*(Z**2/c+c*G**2)-D(phi)*D(G*Z)+D(D(phi))*G*Z
dexpr=D(expr)
sub={D(D(G)):lam*Z/c, D(D(Z)):lam*c*G}
dexpr=sp.expand(dexpr).subs(sub)
rhs=D(D(D(phi)))*G*Z-lam*(D(phi)/c+D(phi/c))*Z**2-lam*(D(phi)*c+D(phi*c))*G**2
print('1.15 a', sp.simplify(sp.expand(dexpr-rhs)))
t=sp.tanh(2*y); X=c*G
rhs2=(D(D(D(phi)))*X*Z-lam*(2*D(phi)-2*t*phi)*Z**2-lam*(2*D(phi)+2*t*phi)*X**2)/c
print('1.15 b', sp.simplify(sp.expand((rhs-rhs2).rewrite(sp.exp))))
# (1.6),(1.7)
p=sp.Function('p')(y); q=sp.Function('q')(y); cr,ci=sp.symbols('cr ci',real=True)
mu2=k**2+2
pp=-k**2*p-9*w*p-6*w*q; qq=mu2*q-6*w*p-9*w*q
C=cr+sp.I*ci; Cb=cr-sp.I*ci
A_=sp.I*((C*pp+Cb*qq)-(C*p+Cb*q)+9*w*(C*p+Cb*q)+6*w*(Cb*p+C*q))
print('1.6', sp.simplify(sp.expand(A_-(-sp.I*(1+k**2)*C*p+sp.I*(1+k**2)*Cb*q))))
a=p+q;b=p-q; app=pp+qq; bpp=pp-qq
print('1.7', sp.simplify(-bpp+b-3*w*b-(1+k**2)*a), sp.simplify(-app+a-15*w*a-(1+k**2)*b))
# integrals (1.8b)
import mpmath as mp
Qn=lambda x: mp.mpf(3)**0.25*mp.cosh(2*x)**(-0.5)
dQ=lambda x: -mp.tanh(2*x)*Qn(x)
Lam=lambda x: Qn(x)/2+x*dQ(x)
I=lambda F: mp.quad(F,[-30,-10,-3,0,3,10,30])
print('1.8b', I(lambda x:Lam(x)*Qn(x)), I(lambda x:x*Qn(x)*dQ(x))+I(lambda x:Qn(x)**2)/2, I(lambda x:x*x*Qn(x)*Lam(x))+I(lambda x:x*x*Qn(x)**2))
# F expansion (1.3)
q0,e1,e2=sp.symbols('q0 e1 e2')
ff=sp.expand((q0+e1)**3*(q0+e2)**2-q0**5-3*q0**4*e1-2*q0**4*e2)
gg=sum(sp.binomial(3,i)*sp.binomial(2,j)*q0**(5-i-j)*e1**i*e2**j for i in range(4) for j in range(3) if 2<=i+j<=5)
print('1.3', sp.expand(ff-gg))
