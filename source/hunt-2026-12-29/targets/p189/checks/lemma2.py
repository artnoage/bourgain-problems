# Checks for Lemma 2 of the note P189 v1 (Kunz-Souillard change of variables for arbitrary c<y in {1..n}):
# (a) V recovered from (E,xi); |det dV/d(E,xi)| = phi(c)^{-2};
# (b) Monte Carlo of both sides of the integral formula (operator form with T_0,T_1,U).
import numpy as np
rng=np.random.default_rng(7)
def eig(V):
    n=len(V); H=np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    return np.linalg.eigh(H)
def Vof(E,xi,c,n):            # xi: dict z->value, z!=c, 1-based
    inv=lambda z: 0.0 if z<1 or z>n else 1.0/xi[z]
    V=np.zeros(n)
    for z in range(1,n+1):
        if z<c: V[z-1]=E-xi[z]-inv(z-1)
        elif z==c: V[z-1]=E-inv(c-1)-inv(c+1)
        else: V[z-1]=E-xi[z]-inv(z+1)
    return V
bad=0; worst=0; worstV=0
for t in range(400):
    n=int(rng.integers(2,9)); c=int(rng.integers(1,n)); V=rng.uniform(-1,1,n); E,P=eig(V); i=int(rng.integers(n)); f=P[:,i]
    if np.min(np.abs(f))<1e-3: continue
    xi={z:(f[z]/f[z-1] if z<c else f[z-2]/f[z-1]) for z in range(1,n+1) if z!=c}
    worstV=max(worstV,np.abs(Vof(E[i],xi,c,n)-V).max())
    # exact Jacobian by formulas
    zs=[z for z in range(1,n+1) if z!=c]; J=np.zeros((n,n)); J[:,0]=1
    for a,z in enumerate(zs,1):
        J[z-1,a]=-1; nb=z+1 if z<c else z-1; J[nb-1,a]=xi[z]**-2
    # finite-difference confirmation of the matrix
    h=1e-6
    for a,z in enumerate(zs,1):
        xp=dict(xi); xm=dict(xi); s=h*max(1e-3,abs(xi[z])); xp[z]+=s; xm[z]-=s
        d=(Vof(E[i],xp,c,n)-Vof(E[i],xm,c,n))/(2*s); bad=max(bad,np.abs(d-J[:,a]).max()/(1+np.abs(J[:,a]).max()))
    worst=max(worst,abs(abs(np.linalg.det(J))*f[c-1]**2-1))
print('V recovered err %.1e; Jacobian matrix FD err %.1e; | |det|*phi(c)^2-1 | %.1e'%(worstV,bad,worst))
B=1.0; rho=lambda v:(np.abs(v)<=B)/(2*B)
def lhs(n,c,y,N):
    V=rng.uniform(-B,B,(N,n)); H=np.zeros((N,n,n)); idx=np.arange(n); H[:,idx,idx]=V
    H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
    w,P=np.linalg.eigh(H); s=np.abs(P[:,c-1,:]*P[:,y-1,:]).sum(1); return s.mean(), s.std()/np.sqrt(N)
def rhs(n,c,y,N):
    E=rng.uniform(-B-2,B+2,N); xi=E-rng.uniform(-B,B,N); wt=np.ones(N)
    if n<=y: wt/=np.abs(xi)
    for z in range(n-1,c,-1):
        xi=E-rng.uniform(-B,B,N)-1/xi
        if z<=y: wt/=np.abs(xi)
    if c==1: g=rho(E-1/xi)
    else:
        eta=E-rng.uniform(-B,B,N)
        for z in range(2,c): eta=E-rng.uniform(-B,B,N)-1/eta
        g=rho(E-1/xi-1/eta)
    s=2*(B+2)*wt*g; return s.mean(), s.std()/np.sqrt(N)
for (n,c,y) in [(2,1,2),(3,1,3),(3,2,3),(4,2,4),(5,2,4),(6,3,5),(6,1,6),(7,3,4)]:
    a=lhs(n,c,y,400000); b=rhs(n,c,y,6000000)
    print((n,c,y),'E sum|phi(c)phi(y)| = %.5f +- %.5f ; integral formula = %.5f +- %.5f'%(a+b))
