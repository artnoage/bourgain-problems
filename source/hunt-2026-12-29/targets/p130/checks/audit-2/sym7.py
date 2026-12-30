import sympy as sp
t=sp.symbols('t',real=True); D,g,S=sp.symbols('Delta g S',positive=True)
a1,a2,b1,b2=sp.symbols('a1 a2 b1 b2',real=True)
a=a1+sp.I*a2; b=b1+sp.I*b2
da=-sp.I*(D/2*a+g*b); db=-sp.I*(-D/2*b+g*a)
def dt(expr):
    r=0
    for v,dv in ((a1,sp.re(sp.expand(da))),(a2,sp.im(sp.expand(da))),(b1,sp.re(sp.expand(db))),(b2,sp.im(sp.expand(db)))): r+=sp.diff(expr,v)*dv
    return sp.simplify(sp.expand(r))
S0=a1**2+a2**2+b1**2+b2**2
w=sp.expand(2*a*sp.conjugate(b)); u=(a1**2+a2**2-b1**2-b2**2); p=sp.re(w); q=sp.im(w)
p=sp.expand(2*(a1*b1+a2*b2)); q=sp.expand(2*(a2*b1-a1*b2))
print('S const',dt(S0)==0,'| du+2gq',sp.expand(dt(u)+2*g*q),'| dp-Dq',sp.expand(dt(p)-D*q),'| dq-2gu+Dp',sp.expand(dt(q)-2*g*u+D*p),'| u2+p2+q2-S2',sp.expand(u**2+p**2+q**2-S0**2))
U,P,Q,nu,mu=sp.symbols('u p q nu mu',real=True)
sg=nu*U+mu*P
e=(U-nu*sg)-mu*(mu*U-nu*P); print('u-nu*sigma identity',sp.expand(e.subs(nu**2,1-mu**2)).subs(nu**2,1-mu**2).expand())
f=(mu*U-nu*P)**2+Q**2+sg**2; print('sum',sp.factor(sp.expand(f)))
