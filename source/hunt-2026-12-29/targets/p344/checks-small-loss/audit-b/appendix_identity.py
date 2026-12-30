# Appendix: check numerically (high precision) the identities for (d_s - Lap)V and (d_s - Lap)Psi on explicit positive heat solutions, n=3
from mpmath import mp, mpf, exp, diff, log, matrix
import random
mp.dps=40
random.seed(1)
n=3; a=mpf('0.45'); eps=mpf('0.03')
def heat(c,w0,sgn=1):   # sum of Gaussians, anisotropic, exact solutions of d_s = Laplacian
    def f(s,x):
        r=mpf(0)
        for (amp,y,w) in c:
            t=mpf(1)
            for i in range(n):
                q=w[i]+4*s
                t*= (w[i]/q)**mpf('0.5')*exp(-(x[i]-y[i])**2/q)
            r+=amp*t
        return r
    return f
R=lambda a,b: mpf(random.uniform(a,b))
def rc(pos,K=2): return [((R(.5,2) if pos else R(-1,1)),[R(-1,1) for _ in range(n)],[R(1,3) for _ in range(n)]) for _ in range(K)]
v=[heat(rc(True),0) for _ in range(n)]
H=[[heat(rc(False),0) for _ in range(n)] for _ in range(n)]
def V(s,x):
    p=mpf(1)
    for j in range(n): p*=v[j](s,x)**a
    return p
phi=lambda j,l:(lambda s,x:H[j][l](s,x)/v[j](s,x))
def Psi(s,x): return V(s,x)*(1-eps*sum(phi(j,l)(s,x)**2 for j in range(n) for l in range(n)))
def dx(f,s,x,i,k=1): return diff(lambda z:f(s,x[:i]+[z]+x[i+1:]),x[i],k)
def heatop(f,s,x): return diff(lambda z:f(z,x),s)-sum(dx(f,s,x,i,2) for i in range(n))
s=mpf('0.3'); x=[mpf('0.2'),mpf('-0.4'),mpf('0.5')]
X=[[dx(lambda s_,x_:log(v[l](s_,x_)),s,x,i) for i in range(n)] for l in range(n)]
Q=lambda y:a*sum(t*t for t in y)-a*a*sum(y)**2
lhs=heatop(V,s,x); rhs=V(s,x)*sum(Q([X[l][j] for l in range(n)]) for j in range(n))
print('V identity   ',mp.nstr(lhs,15),mp.nstr(rhs,15))
gradlogV=[a*sum(X[l][i] for l in range(n)) for i in range(n)]
corr=mpf(0)
for j in range(n):
    for l in range(n):
        p=phi(j,l); g=[dx(p,s,x,i) for i in range(n)]; ph=p(s,x)
        corr+=2*sum(t*t for t in g)-4*ph*sum(g[i]*X[j][i] for i in range(n))+4*ph*sum(g[i]*gradlogV[i] for i in range(n))
W=1-eps*sum(phi(j,l)(s,x)**2 for j in range(n) for l in range(n))
print('Psi identity ',mp.nstr(heatop(Psi,s,x),15),mp.nstr(W*lhs+eps*V(s,x)*corr,15))
