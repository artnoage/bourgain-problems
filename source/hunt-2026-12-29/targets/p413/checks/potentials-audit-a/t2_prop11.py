# Numerical test of (26.23), (26.24) and of || Abar_T ||^2 <= C T^{-1/2} (log T)^2.
# H = Delta + lam v(th1+n1 w) + lam v(th1+1/2+k w+n2 w) + f(n1-n2), v(x+1/2) = -v(x), f(k)=u.
import numpy as np, scipy.sparse as sp, scipy.linalg as sl, sys, time
from scipy.special import jv
gold=(np.sqrt(5)-1)/2
def vfun(x,kind):
    if kind=='cos': return np.cos(2*np.pi*x)
    if kind=='cos3': return (np.cos(2*np.pi*x)+0.6*np.sin(6*np.pi*x))/1.6   # type II only (not odd up to shift in general)
def build(L,lam,th1,k,fdict,kind,sparse=True):
    n=np.arange(-L,L+1); N=len(n)
    a=lam*vfun(th1+n*gold,kind); b=lam*vfun(th1+0.5+k*gold+n*gold,kind)
    V=a[:,None]+b[None,:]
    for j,val in fdict.items():
        V=V+val*((n[:,None]-n[None,:])==j)
    hop=sp.diags([np.ones(N-1),np.ones(N-1)],[1,-1])
    H=sp.kron(hop,sp.identity(N))+sp.kron(sp.identity(N),hop)+sp.diags(V.ravel())
    return H.tocsr(),n
def measure(L,lam,th1,k,fdict,kind,x1=0):
    H,n=build(L,lam,th1,k,fdict,kind)
    e,v=sl.eigh(H.toarray(),driver='evd')
    N=len(n); idx=(x1+k+L)*N+(x1+L)
    return e,v[idx]**2
def evolve(L,lam,th1,k,fdict,kind,Tmax,dt=0.5):
    H,n=build(L,lam,th1,k,fdict,kind); N=len(n); u=fdict[k]
    R=float(abs(H).sum(axis=1).max())*1.0001
    G=H/R
    z=dt*R; K=int(z+12+4*z**(1/3)*3)
    c=np.array([(2 if j else 1)*(-1j)**j*jv(j,z) for j in range(K)])
    psi=np.zeros(N*N,complex); idx=(k+L)*N+L; psi[idx]=1
    n1=np.repeat(n,N); n2=np.tile(n,N); dist=np.maximum(abs(n1-k),abs(n2))
    diag=(n1-n2==k)
    Abar=np.zeros(N*N,complex); mom=0.0
    out=[]; steps=int(round(Tmax/dt)); nextT=4.0
    def f(psi,t): return np.exp(1j*t*u)*psi, np.dot(dist.astype(float)**2,abs(psi)**2)
    g0,m0=f(psi,0.0)
    for s in range(1,steps+1):
        T0=psi; T1=G@psi; acc=c[0]*T0+c[1]*T1
        for j in range(2,K):
            T0,T1=T1,2*(G@T1)-T0
            acc+=c[j]*T1
        psi=acc
        t=s*dt; g1,m1=f(psi,t)
        Abar+=0.5*dt*(g0+g1); mom+=0.5*dt*(m0+m1); g0,m0=g1,m1
        if abs(t-nextT)<1e-9:
            AT=Abar/t; edge=np.sum(abs(psi[dist>=L-3])**2)
            tr=np.sum(((-1.0)**n2[diag])*AT[diag])
            out.append((t,np.sum(abs(AT)**2),mom/t,edge,abs(tr)))
            nextT*=2
    return out
if __name__=="__main__":
    lam=3.0; th1=0.1234
    for kind,k,fd in (('cos',0,{0:2.9131}),('cos',0,{0:0.7372}),('cos',0,{0:0.0}),('cos',1,{1:-1.3717,0:2.0,-1:0.4}),('cos3',0,{0:1.6180})):
        t0=time.time()
        out=evolve(110,lam,th1,k,fd,kind,256.0)
        print("kind",kind,"k",k,"f",fd,"  time",round(time.time()-t0,1))
        for (t,a,m,ed,tr) in out:
            print("  T=%6.0f  |Abar|^2=%.4e  |Abar|^2*T^.5=%.3f  M_2=%.3f  M_2/T^.5=%.3f  edge=%.1e  |pairing|=%.6f"%(t,a,a*t**.5,m,m/t**.5,ed,tr))
        sys.stdout.flush()
