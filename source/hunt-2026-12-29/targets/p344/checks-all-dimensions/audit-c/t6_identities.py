import sympy as sp, numpy as np
# exact identities (d=3 symbols)
d=3
x=sp.Matrix(sp.symbols('x1:4')); t,s,N=sp.symbols('t s N',positive=True)
a=sp.Matrix(sp.symbols('a1:4')); xi=sp.Matrix(sp.symbols('xi1:4')); eta=sp.symbols('eta'); ct=sp.Matrix(sp.symbols('ct1:4'))
xt=s*(x+2*t*a); tt=s**2*t
# phase: e^{i(a.x+|a|^2t)} e^{i(xi~.x~+eta~ t~)} has frequency xi=a+s xi~, eta=|a|^2+2s a.xi~+s^2 eta~
ph=a.dot(x)+a.dot(a)*t+xi.dot(xt)+eta*tt
X=a+s*xi; E=a.dot(a)+2*s*a.dot(xi)+s**2*eta
print("2.2 phase",sp.expand(ph-(X.dot(x)+E*t))==0,"; defect",sp.expand(E-X.dot(X)-s**2*(eta-xi.dot(xi)))==0)
J=sp.Matrix(list(xt)+[tt]).jacobian(list(x)+[t]); print("det",sp.factor(J.det()))
c=a+s*ct
print("2.3(iii)",sp.simplify((x+2*t*c)-(xt+2*tt*ct)/s)==sp.zeros(3,1))
# (ii) wave: Phi^(xi,eta)=phi^(b^j xi',b^{2j}eta') with eta'=eta-|c|^2-2c.xi'
bj=sp.symbols('B',positive=True); y=sp.Matrix(sp.symbols('y1:4')); r=sp.symbols('r'); c0=sp.Matrix(sp.symbols('c1:4'))
xx=bj*y-2*bj**2*r*c0; tt2=bj**2*r; xip=xi-c0
lhs=xx.dot(xip)+tt2*(eta-c0.dot(c0)); rhs=bj*xip.dot(y)+bj**2*(eta-c0.dot(c0)-2*c0.dot(xip))*r
print("2.3(ii)",sp.expand(lhs-rhs)==0)
# Cor D torus
k=sp.Matrix(sp.symbols('k1:4')); one=sp.ones(3,1); xik=(k+N*one)/(2*N)
xp=2*N*x-4*N**2*t*one; tp=4*N**2*t; phi=-N*one.dot(x)+N**2*d*t
print("Cor D, standard torus",sp.simplify(sp.expand(k.dot(x)+k.dot(k)*t-(xik.dot(xp)+xik.dot(xik)*tp+phi)))==0)
be=sp.symbols('b1:4',positive=True); M=sp.symbols('M',positive=True)
xik=sp.Matrix([sp.sqrt(be[i]/M)*(k[i]+N)/(2*N) for i in range(3)])
xp=sp.Matrix([2*N*sp.sqrt(M/be[i])*x[i]-4*N**2*sp.sqrt(be[i]*M)*t for i in range(3)]); tp=4*N**2*M*t
diff=sum(k[i]*x[i]+be[i]*k[i]**2*t for i in range(3))-(xik.dot(xp)+xik.dot(xik)*tp)
diff=sp.simplify(sp.expand(diff)); print("Cor D, irrational: remainder free of k:",all(sp.simplify(sp.diff(diff,ki))==0 for ki in k)," remainder =",diff)
# (4.1): sup of |sigma-2c_tau.omega|/(b^{-j}|omega|) over the corners, against C_1
rng=np.random.default_rng(0)
def ratio(d,b,j,J,L,A,n=200000):
    M=b**(J-j)
    th=(rng.integers(0,M,size=(n,d))+.5)*b**-float(J); th2=(rng.integers(0,M,size=(n,d))+.5)*b**-float(J)
    if n: th[:n//2]=.5*b**-float(J); th2[:n//2]=(M-.5)*b**-float(J)   # opposite corners
    near=rng.random(n)<.5
    th2[near]=th[near]+rng.integers(-3,4,size=(near.sum(),d))*b**-float(J)
    ok=np.all((th2>0)&(th2<b**-float(j)),axis=1); th,th2=th[ok],th2[ok]; n=len(th)
    tau0=rng.integers(0,b**j,size=(n,d))*b**-float(j); ct=tau0+.5*b**-float(j)
    def pt(c):
        u=rng.normal(size=(n,d)); u/=np.linalg.norm(u,axis=1)[:,None]; u*=(rng.random(n)**.1)[:,None]*L*b**-float(J)
        xi=c+u; return xi,np.sum(xi*xi,1)+rng.choice([-1,1],size=n)*A*b**-(2.0*J)
    x1,e1=pt(tau0+th); x2,e2=pt(tau0+th2); om=x1-x2; si=e1-e2; r=np.linalg.norm(om,axis=1); ok=r>=b**-float(J)
    return (np.abs(si-2*np.sum(ct*om,1))[ok]/(b**-float(j)*r[ok])).max()
for d in (1,2,3):
    for (b,j,J) in ((2,0,1),(2,1,3),(2,3,3),(2,2,6),(3,2,4)):
        for (L,A) in ((1,1),(3,1),(1,5)):
            r=ratio(d,b,j,J,L,A); C1=2*(L+d**.5+A)
            assert r<=C1, (d,b,j,J,L,A,r,C1)
print("(4.1): all sampled ratios <= C_1; e.g. d=3,b=2,j=3,J=3,L=1,A=5:",ratio(3,2,3,3,1,5),"C_1=",2*(1+3**.5+5))
