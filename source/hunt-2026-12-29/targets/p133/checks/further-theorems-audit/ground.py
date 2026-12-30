# radial ground state of -U''-(n-1)/r U' + w U = U^p in R^n: Petviashvili iteration, then Newton (Chebyshev on [0,L])
import numpy as np
from math import pi, gamma
def cheb(N):
    x=np.cos(pi*np.arange(N+1)/N); c=np.hstack([2,np.ones(N-1),2])*(-1.)**np.arange(N+1)
    X=np.tile(x,(N+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(axis=1)); return D,x
def clencurt(N):
    theta=pi*np.arange(N+1)/N; w=np.zeros(N+1); ii=np.arange(1,N); v=np.ones(N-1)
    if N%2==0:
        w[0]=1/(N**2-1); w[N]=w[0]
        for k in range(1,N//2): v-=2*np.cos(2*k*theta[ii])/(4*k**2-1)
        v-=np.cos(N*theta[ii])/(N**2-1)
    else:
        w[0]=1/N**2; w[N]=w[0]
        for k in range(1,(N-1)//2+1): v-=2*np.cos(2*k*theta[ii])/(4*k**2-1)
    w[ii]=2*v/N; return w
def sphere(n): return 2*pi**(n/2)/gamma(n/2)
def ground(n,p,w=2.0,L=None,N=160):
    if L is None: L=26/np.sqrt(w)
    D,x=cheb(N); r=L*(1+x)/2; D=D*2/L; D2=D@D
    ir=np.where(r>0,1/np.where(r>0,r,1),0)
    A=-D2-np.diag((n-1)*ir)@D+w*np.eye(N+1)
    A[0]=0; A[0,0]=1; A[N]=D[N]
    Ai=np.linalg.inv(A); wq=clencurt(N)*L/2; W=wq*r**(n-1)
    u=3*w**(1/(p-1))*np.exp(-w*r**2/4)
    for it in range(400):
        rhs=np.abs(u)**(p-1)*u; rhs[0]=0; rhs[N]=0
        # quotient <(-D+w)u,u>/<u^p,u>
        ur=D@u; M=np.sum(W*(ur**2+w*u**2))/np.sum(W*np.abs(u)**(p+1))
        un=M**(p/(p-1))*(Ai@rhs)
        d=np.max(np.abs(un-u))/np.max(np.abs(un)); u=un
        if d<1e-10: break
    for it2 in range(30):
        F=A@u; rhs=np.abs(u)**(p-1)*u; rhs[0]=0; rhs[N]=0; F=F-rhs
        q=p*np.abs(u)**(p-1); q[0]=0; q[N]=0
        du=np.linalg.solve(A-np.diag(q),F); u=u-du
        if np.max(np.abs(du))<1e-13*np.max(np.abs(u)): break
    return r,u,D@u,wq
def consts(d,w=2.0,N=160,L=None):
    n=d-2; p=1+4/d
    r,u,ur,wq=ground(n,p,w,N=N,L=L)
    S=sphere(n); I=lambda g: S*np.sum(wq*g*r**(n-1))
    b=I(u**2); a=I(r**2*u**2)/n; e=I(r**2*ur**2)/n
    G=I(ur**2); P=I(np.abs(u)**(p+1))
    return dict(d=d,n=n,p=p,U0=u[-1],b=b,a=a,e=e,G=G,P=P,
        c=8*pi**2*b, cp=pi**2/4*((d+8)*a-d*b+2*e), ratio=((d+8)*a-d*b+2*e)/32/b,
        chkG=G/(n/4*w*b), chkP=P/((d+2)/4*w*b))
if __name__=="__main__":
    for d in range(4,13):
        q=consts(d); q2=consts(d,N=200)
        print("d=%d n=%d p=%.4f U(0)=%.10f b=%.10f a=%.10f e=%.10f c=%.8f c'=%.8f c'/c=%.6f (3/32=%.5f) a/(b/2)=%.4f e/(nb/4)=%.4f | checks G %.2e P %.2e, N-dep %.1e"%(d,q['n'],q['p'],q['U0'],q['b'],q['a'],q['e'],q['c'],q['cp'],q['ratio'],3/32,q['a']/(q['b']/2),q['e']/(q['n']*q['b']/4),q['chkG']-1,q['chkP']-1,abs(q['cp']-q2['cp'])))
