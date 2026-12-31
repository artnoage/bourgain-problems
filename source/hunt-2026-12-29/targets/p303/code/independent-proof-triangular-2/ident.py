import sympy as sp
# remark after Lemma 5.3: C_ij = r_{j-i} + i s_{-i-j} is unitary
s0,s1,s2,r0,r1,r2=sp.symbols('s0 s1 s2 r0 r1 r2',real=True)
s=[s0,s1,s2]; r=[r0,r1,r2]
C=sp.Matrix(3,3,lambda i,j: r[(j-i)%3]+sp.I*s[(-i-j)%3])
CC=(C*C.H).applyfunc(sp.expand)
e1=lambda v:v[0]+v[1]+v[2]; e2=lambda v:v[0]*v[1]+v[1]*v[2]+v[0]*v[2]; e3=lambda v:v[0]*v[1]*v[2]
print('CC* offdiag minus (e2(r)+e2(s)):',[sp.simplify(CC[i,j]-e2(r)-e2(s)) for i in range(3) for j in range(3) if i!=j])
print('CC* diag - (sum r^2+sum s^2):',[sp.simplify(CC[i,i]-sum(x**2 for x in r)-sum(x**2 for x in s)) for i in range(3)])
# Lemma 5.3: f with e2(s)=0=e2(r): parametrise in elementary symmetric polynomials
e,g,h,k=sp.symbols('e g h k')   # e=e1(s), g=e1(r), h=e3(s), k=e3(r)
p2=lambda e,h:-2*e*h-e**4/3
p3=lambda e,h:h**2+sp.Rational(2,3)*e**3*h+sp.Rational(2,27)*e**6
f=sp.Rational(1,27)+sp.Rational(2,3)*(p2(e,h)+p2(g,k))+4*(p3(e,h)+p3(g,k))-(p2(e,h)-p2(g,k))**2
d=sp.expand(f-4*(g*h+e*k)**2)
print('f-4(gh+ek)^2 mod e^2+g^2=1 :',sp.rem(sp.Poly(d,g),sp.Poly(g**2-1+e**2,g)).as_expr().simplify())
# check p2,p3 formulas
S=[s0**2-e1(s)**2/3,s1**2-e1(s)**2/3,s2**2-e1(s)**2/3]
G=sp.groebner([e2(s)],s0,s1,s2,order='grevlex',domain=sp.QQ)
print('sum P mod e2:',G.reduce(sp.expand(e1(S)))[1],' p2:',G.reduce(sp.expand(e2(S)-p2(e1(s),e3(s))))[1],' p3:',G.reduce(sp.expand(e3(S)-p3(e1(s),e3(s))))[1])
# identity (4.3)
K,ga=sp.symbols('kappa g_')
rho2=[K**2+x**2 for x in s]
Sg=sum(rho2); E2=e2(rho2)
Pc=1
expr=(ga+sp.I*e1(s))*(K-sp.I*s0)*(K-sp.I*s1)*(K-sp.I*s2)
re=sp.expand(sp.expand(expr).subs(sp.I,sp.I)); re=sp.re(sp.expand(expr.subs({K:sp.Symbol('kap',real=True),ga:sp.Symbol('gg',real=True)})))
re=re.subs({sp.Symbol('kap',real=True):K,sp.Symbol('gg',real=True):ga})
eta2=(1-Sg)**2-4*E2+8*re
target=(ga-K)**2*((ga-K)*(ga+3*K)+4*e2(s))
d=sp.expand(eta2-target)
print('(4.3) mod g^2+e1^2=1 :',sp.simplify(sp.rem(sp.Poly(d,ga),sp.Poly(ga**2+e1(s)**2-1,ga)).as_expr()))
# Proposition 4.3, Step 4, case D /= 0: s=(m+D/m)/2, s'=(m-D/m)/2
m0,m1,m2,D=sp.symbols('m0 m1 m2 D'); m=[m0,m1,m2]
a=[(x+D/x)/2 for x in m]; b=[(x-D/x)/2 for x in m]
lhs=sp.together(e3(a)-e3(b)); rhs=(D*(e2(m)**2-2*e1(m)*e3(m))/e3(m)+D**3/e3(m))/4
print('Step 4:',sp.simplify(lhs-rhs))
